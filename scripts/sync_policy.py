"""Validate the editable v2 config and project safe settings onto v1. Run --check in CI."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
V2 = ROOT / "game/v2/app.json"
V1 = ROOT / "game/v1/app.json"
PLATFORMS = ("android", "ios", "windows", "macos")
ZERO = "0.0.0"


def require(ok, label):
    if not ok:
        raise ValueError(label)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "Duplicate key " + key)
        result[key] = value
    return result


def version(value):
    require(type(value) is str and re.fullmatch(r"(0|[1-9][0-9]{0,9})(\.(0|[1-9][0-9]{0,9})){2}", value), "Invalid version " + str(value))
    parts = tuple(map(int, value.split(".")))
    require(max(parts) <= 2147483647, "Version overflow")
    return parts


def check_url(link, platform):
    u = urlsplit(link)
    require(u.scheme == "https" and u.netloc == u.hostname and "\\" not in link, "Invalid download URL")
    if platform == "ios":
        require(u.hostname == "apps.apple.com" and "/id" in u.path, "App Store URL")
    elif platform == "android" and u.hostname == "play.google.com":
        require(u.path == "/store/apps/details" and u.query == "id=com.danik.gstars", "Play URL")
    else:
        require(u.hostname == "danikcn.github.io" and u.path.startswith("/stars-connect-assets/downloads/"), "Download host")


def project(data):
    require(data.get("schemaVersion", 2) == 2, "Expected schema 2")
    require(not set(data) - {"schemaVersion","features","limits","update","disabledLevels","background","icon","publicMaps"}, "Unknown settings")
    features = data.get("features", {})
    for key, rule in features.items():
        require(isinstance(rule, dict) and not set(rule) - {"enabled","minVersion","excludeVersions"}, key)
        require(type(rule.get("enabled", False)) is bool, key)
        version(rule.get("minVersion", ZERO))
        require(type(rule.get("excludeVersions", [])) is list, key)
        for v in rule.get("excludeVersions", []):
            version(v)
    for values in data.get("limits", {}).values():
        for key, value in values.items():
            if key != "default":
                version(key)
            require(type(value) is int and 0 <= value <= 2147483647, "Invalid limit")
    levels = data.get("disabledLevels", [])
    require(type(levels) is list and all(type(n) is int and n > 0 for n in levels), "Invalid disabledLevels")
    # Old clients cannot filter a feed by version or pack. Only allow the original free chain.
    maps = features.get("mapDownload", {})
    allow = maps.get("enabled", False) and maps.get("minVersion", ZERO) == ZERO and not maps.get("excludeVersions")
    out = dict(schemaVersion=1, mapDownloadsEnabled=bool(allow), disabledLevels=levels,
               background=data.get("background", "dawn"), icon=data.get("icon", "default"))
    updates = data.get("update", {})
    require(not set(updates) - set(PLATFORMS), "Unknown platform")
    for platform in PLATFORMS:
        rule = updates.get(platform, {})
        require(not set(rule) - {"minimum","recommended","latest","url"}, platform)
        low = rule.get("minimum", ZERO)
        prompt = rule.get("recommended", low)
        latest = rule.get("latest", prompt)
        require(version(low) <= version(prompt) <= version(latest), platform + " thresholds")
        url = rule.get("url", "")
        if latest != ZERO or url:
            check_url(url, platform)
        # v1 prompts for every release below its latest, even for a silent v2 release.
        out[platform] = dict(minimum=low, latest=prompt, url=url if prompt != ZERO else "")
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = json.loads(V2.read_text(), object_pairs_hook=unique)
    old = project(data)
    index = json.loads((V1.parent/"index.json").read_text())["packs"]
    public = data.get("publicMaps", [])
    require(type(public) is list, "Invalid publicMaps")
    direct = {}
    seen = set()
    for r in public:
        require(r["access"] == "public" and r["first"] not in seen, "Duplicate or non-public pack")
        seen.add(r["first"])
        version(r["minimumAppVersion"])
        require(re.fullmatch("[0-9a-f]{64}",r["sha256"]) and r["sizeBytes"]>64 and r["version"]>0 and "en" in r["languages"], "Map metadata")
        if r.get("direct"):
            direct[r["first"]] = (r["sha256"],r["sizeBytes"])
    inventory = {r["first"]:(r["sha256"],r["bytes"]) for r in index}
    require(all(inventory.get(k)==v for k,v in direct.items()), "Map mismatch")
    if data.get("features",{}).get("mapDownload",{}).get("enabled"):
        require(public, "Missing public map inventory")
    if old["mapDownloadsEnabled"]:
        old["mapDownloadsEnabled"] = (direct == inventory and set(inventory)=={61,71,86}
            and all(r["minimumAppVersion"]==ZERO for r in public if r.get("direct")))
    text = json.dumps(old, indent=2, ensure_ascii=False)+"\n"
    require(max(V2.stat().st_size,len(text.encode()))<=16384, "Config exceeds 16 KiB")
    if args.check:
        require(json.loads(V1.read_text(),object_pairs_hook=unique)==old,"Run python3 scripts/sync_policy.py")
    else:
        V1.write_text(text)
    print("OK v2 + v1 / legacy maps",old["mapDownloadsEnabled"])


if __name__ == "__main__":
    main()
