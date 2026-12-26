"""Validate game/v1/app.json without rewriting files."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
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


def optional_text(value, fallback=""):
    if value is None:
        return fallback
    require(isinstance(value,str), "Expected string or null")
    return value.strip() or fallback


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


def check_prompt(prompt):
    languages={"en","ja","zh-Hans","es","pt-BR","vi"}
    limits={"title":32,"message":100,"primary":22,"secondary":22,"retry":22}
    require(isinstance(prompt,dict) and not set(prompt)-languages-{"style","repeat"}, "Unknown prompt field")
    require(optional_text(prompt.get("style"),"standard") in ("standard","compact"), "Invalid prompt style")
    require(optional_text(prompt.get("repeat"),"always") in ("always","daily","once"), "Invalid prompt repeat")
    for locale in languages.intersection(prompt):
        copy=prompt[locale]
        require(isinstance(copy,dict) and not set(copy)-set(limits), "Invalid prompt language fields")
        for key,text in copy.items():
            text=optional_text(text)
            require(len(text.encode("utf-16-le"))<=2*limits[key]
                    and not re.search(r"[<>\x00-\x1f\x7f-\x9f]",text), "Invalid prompt "+locale+" "+key)


def validate(data):
    require(data.get("schemaVersion", 1) == 1, "Expected schema 1")
    require(not set(data) - {"schemaVersion","features","limits","update","disabledLevels","background","icon","publicMaps"}, "Unknown settings")
    require(optional_text(data.get("background"),"dawn") in ("dawn","sky0","sky1","sky2","sky3"), "Invalid background")
    require(optional_text(data.get("icon"),"default") in ("default","orbit"), "Invalid icon")
    features = data.get("features", {})
    for key, rule in features.items():
        require(isinstance(rule, dict) and not set(rule) - {"enabled","minVersion","excludeVersions"}, key)
        require(type(rule.get("enabled", False)) is bool, key)
        version(optional_text(rule.get("minVersion"), ZERO))
        require(type(rule.get("excludeVersions", [])) is list, key)
        for v in rule.get("excludeVersions", []):
            excluded = optional_text(v)
            if excluded:
                version(excluded)
    for values in data.get("limits", {}).values():
        for key, value in values.items():
            if key != "default":
                version(key)
            require(type(value) is int and 0 <= value <= 2147483647, "Invalid limit")
    levels = data.get("disabledLevels", [])
    require(type(levels) is list and all(type(n) is int and n > 0 for n in levels), "Invalid disabledLevels")
    inactive = []
    updates = data.get("update", {})
    require(not set(updates) - set(PLATFORMS), "Unknown platform")
    for platform in PLATFORMS:
        rule = updates.get(platform, {})
        require(not set(rule) - {"minimum","recommended","latest","url","prompt"}, platform)
        check_prompt(rule.get("prompt",{}))
        low = optional_text(rule.get("minimum"), ZERO)
        prompt = optional_text(rule.get("recommended"), low)
        latest = optional_text(rule.get("latest"), prompt)
        require(version(low) <= version(prompt) <= version(latest), platform + " thresholds")
        url = optional_text(rule.get("url"))
        if url:
            check_url(url, platform)
        elif latest != ZERO:
            inactive.append(platform)
    return inactive


def main():
    data = json.loads(V1.read_text(), object_pairs_hook=unique)
    for platform in validate(data):
        print("WARNING: no URL, app updates disabled for",platform)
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
    require(V1.stat().st_size<=16384, "Config exceeds 16 KiB")
    print("OK game/v1/app.json")


if __name__ == "__main__":
    main()
