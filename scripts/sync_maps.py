"""Publish signed map files locally without rebuilding website assets."""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHANNEL = ROOT / "game/v1"
MAPS = CHANNEL / "maps"
INDEX = CHANNEL / "index.json"


def entry(path):
    if not re.fullmatch(r"[1-9][0-9]*\.map", path.name) or path.is_symlink():
        raise ValueError(f"Invalid map filename: {path}")
    size = path.stat().st_size
    if not 64 < size <= 48 * 1024 * 1024:
        raise ValueError(f"Invalid map size: {path}")
    data = path.read_bytes()
    if data[68:72] != b"SC02":
        raise ValueError(f"Expected SC02 records: {path}")
    return dict(first=int(path.stem), path="maps/" + path.name, bytes=size,
                sha256=hashlib.sha256(data).hexdigest())


def inventory():
    items = sorted((entry(p) for p in MAPS.glob("*.map")), key=lambda i: i["first"])
    if not items or items[0]["first"] != 61:
        raise ValueError("Missing 61.map")
    return dict(schemaVersion=1, baseLevels=60, packs=items)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Only verify the published files")
    parser.add_argument("source", nargs="?", type=Path, default=ROOT.parent / "InfiniteSky/Builds/Maps")
    args = parser.parse_args()
    if INDEX.exists() or args.check:
        if inventory() != json.loads(INDEX.read_text(encoding="utf-8")):
            raise ValueError("Published maps differ from game/v1/index.json")
    if not args.check:
        sources = list(args.source.glob("*.map"))
        if not sources:
            raise ValueError(f"No .map files in {args.source}")
        pending = []
        for path in sources:
            item = entry(path)
            dest = MAPS / path.name
            if dest.exists():
                if entry(dest) != item:
                    raise ValueError(f"Refusing to replace published file {dest}")
            else:
                pending.append((path, dest))
        MAPS.mkdir(parents=True, exist_ok=True)
        for path, dest in pending:
            with dest.open("xb") as out:
                out.write(path.read_bytes())
        INDEX.write_text(json.dumps(inventory(), indent=2) + "\n", encoding="utf-8")
    print(f"Verified {len(inventory()['packs'])} map pack(s) in game/v1")


if __name__ == "__main__":
    main()
