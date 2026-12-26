"""Check static content, map inventory, channel configuration and image metadata."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def review_images(unity):
    # Scan disposable copies. Changing the published originals would invalidate ZIPs and hashes.
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        for name in ('Assets', 'Content', 'Scripts'):
            (base / name).mkdir()
        for script in ('remove_c2pa.sh', 'image_tags.config'):
            shutil.copyfile(unity / 'Scripts' / script, base / 'Scripts' / script)
        # Previous immutable URLs stay archived. Verify all files used by the current manifests.
        paths = set((ROOT / 'website').rglob('*'))
        for manifest in (ROOT / 'manifests').glob('*.json'):
            for item in json.loads(manifest.read_text()).get('items', []):
                paths.add(ROOT / item['path'])
        for path in sorted(paths):
            if path.suffix.lower() in {'.png','.jpg','.jpeg','.tga','.svg','.tiff','.tif','.webp'}:
                target = base / 'Content' / path.resolve().relative_to(ROOT)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, target)
        subprocess.run(['bash','Scripts/remove_c2pa.sh','--app'], cwd=base, check=True)
        changed = list((base / '.local-backup').glob('*/originals/Content/**/*'))
        if changed:
            raise SystemExit('Review flagged images in Unity and rebuild affected bundles before publication.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('channel', choices=['develop','main'])
    parser.add_argument('--unity', type=Path, default=ROOT.parent/'InfiniteSky')
    args = parser.parse_args()
    branch = subprocess.check_output(['git','branch','--show-current'], cwd=ROOT, text=True).strip()
    if branch != args.channel:
        raise SystemExit(f'Expected {args.channel}, got {branch}')
    config = json.loads((ROOT/'game/v1/app.json').read_text())
    if config.get('schemaVersion') != 1 or type(config.get('mapDownloadsEnabled')) is not bool:
        raise SystemExit('Invalid config or missing mapDownloadsEnabled')
    if any(type(n) is not int or n < 1 for n in config['disabledLevels']):
        raise SystemExit('Invalid disabled level')
    for platform in ('android','ios','windows','macos'):
        release = config[platform]
        if args.channel == 'develop' and release != dict(minimum='0.0.0', latest='0.0.0', url=''):
            raise SystemExit(f'Disable live update links in develop for {platform}')
        if args.channel == 'main' and ('/develop/' in release['url'] or 'gstars.test' in release['url']):
            raise SystemExit(f'Test URL on main for {platform}')
    for command in (['check.py'], ['sync_maps.py','--check']):
        subprocess.run([sys.executable, 'scripts/'+command[0], *command[1:]], cwd=ROOT, check=True)
    review_images(args.unity.resolve())


if __name__ == '__main__':
    main()
