"""Verify static packages, manifests and downloads without network access."""
import subprocess
import sys
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
subprocess.run([sys.executable, str(root / "scripts/sync_policy.py"), "--check"], check=True)

def check(item):
    path = root/item['path']
    assert path.stat().st_size == item['bytes'], path
    assert hashlib.sha256(path.read_bytes()).hexdigest() == item['sha256'], path
    return path

index = {}
levels = json.loads((root/'website/gallery.js').read_text().removeprefix('const levels = ').strip().removesuffix(';'))
ids = set()
for group in ('assets','maps','artworks','gallery'):
    manifest = json.loads((root/'manifests'/f'{group}.json').read_text())
    entries = index[group] = manifest['items']
    if group == 'gallery':
        assert levels == [dict(path=i['path'],alt=i['alt']) for i in entries if '/60-' in i['path']]
    with ZipFile(check(manifest['bundle'])) as bundle:
        assert len(bundle.namelist()) == len(entries)
        for item in entries:
            assert item['id'] not in ids
            ids.add(item['id'])
            path = check(item)
            assert bundle.read(item['id'].split('/',1)[1]) == path.read_bytes()
for entries in index.values():
    for item in entries:
        assert set(item['dependencies']) <= ids
version = json.loads((root/'manifests/version.json').read_text())
for platform,item in version['files'].items():
    assert version['downloads'][platform] == item['path']
    with ZipFile(check(item)) as archive:
        assert archive.testzip() is None
ios = root/'downloads/Stars-Connect-iOS-Xcode.zip'
if ios.exists():
    with ZipFile(ios) as archive:
        assert archive.testzip() is None
        assert not any('/xcuserdata/' in name for name in archive.namelist())
        for file in ['Unity-iPhone.xcworkspace/contents.xcworkspacedata','Unity-iPhone.xcodeproj/project.pbxproj']:
            assert archive.getinfo('iOS-Journey20/'+file).file_size
print(f'OK: {len(ids)} items, {len(index)} bundles, {len(version["files"])} builds, local iOS = {ios.exists()}')
