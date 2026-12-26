"""Import a Unity export into the static site. Run from any directory."""
import base64
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
game = Path(sys.argv[1] if len(sys.argv)>1 else root.parent/'InfiniteSky')
build = game/'Builds'
sky = game/'Assets/InfiniteSky'
maps = game/'Assets/StreamingAssets/InfiniteSky'
catalog = json.loads((maps/'catalog.json').read_text())
revision = 1
groups = {k: [] for k in ('assets','maps','artworks','gallery')}

def save(name, data):
    (root/'manifests'/name).write_text(json.dumps(data, indent=2, ensure_ascii=False)+'\n')

def info(path):
    return dict(path=path.relative_to(root).as_posix(), bytes=path.stat().st_size,
                sha256=hashlib.sha256(path.read_bytes()).hexdigest())

def add(group, name, source, deps=(), **extra):
    dest = root/'content'/f'v{revision}'/group/name
    dest.parent.mkdir(parents=True,exist_ok=True)
    data = source if isinstance(source,bytes) else source.read_bytes()
    if dest.exists() and dest.read_bytes()!=data:
        raise ValueError(f'Bump revision before changing {dest}')
    dest.write_bytes(data)
    key = group+'/'+str(name)
    groups[group].append(dict(id=key,version=revision,dependencies=list(deps),**info(dest),**extra))
    return key

packs = sorted((sky/'Resources/ArtPacks').glob('*.skypack'))
sources = {p['source'] for f in packs for p in json.loads(f.read_text())['pictures']}
for name in sorted(sources):
    add('artworks',name,sky/name)
for f in packs:
    deps = sorted({'artworks/'+p['source'] for p in json.loads(f.read_text())['pictures']})
    add('artworks',f.relative_to(sky),f,deps)
for f in sorted((sky/'Resources/Journey').glob('*.png')) + [
        sky/'Resources/Sky/Collection.png',sky/'Presentation/UI/Boot/Art/StellarWhale.png',
        sky/'Presentation/UI/Shared/Art/Dawn.png',sky/'Presentation/UI/Onboarding/CelestialButterfly.png']:
    add('assets',f.name,f)
deps = [add('maps',n+'.json',maps/(n+'.json')) for n in catalog['files']]
add('maps','catalog.json',maps/'catalog.json',deps)
for f in sorted((sky/'Resources').glob('Practice*.json')):
    add('maps',f.name,f)

# The Unity reports may use a different language from the website.
gallery = json.loads((root/'manifests/gallery.json').read_text())
english_titles = {item['id']: item['alt'] for item in gallery['items']}
for tag in ['60','UI']:
    page = (build/f'Stars-Connect-{tag}.html').read_text()
    pics = re.findall(r'data:image/jpeg;base64,([\w+/=]+)',page)
    captions = re.findall(r'<footer>([^<]+)' if tag=='60' else r'<figcaption>([^<]+)',page)
    assert len(pics)==len(captions)>0
    if tag=='60':
        assert len(pics)==len(catalog['levels'])
    for i,pic in enumerate(pics,1):
        name = f'{tag}-{i:02}.jpg'
        title = english_titles.get('gallery/'+name, f'{tag} · {i:02}')
        add('gallery',name,base64.b64decode(pic,validate=True),alt=title)

shutil.copyfile(game/'Docs/StarsConnect.svg',root/'website/icon.svg')
for key,items in groups.items():
    bundle = root/'content'/f'v{revision}'/(key+'.zip')
    with ZipFile(bundle,'w') as archive:
        for item in items:
            file = root/item['path']
            archive.writestr(ZipInfo(file.relative_to(bundle.parent/key).as_posix()),
                             file.read_bytes(), compress_type=ZIP_DEFLATED)
    save(key+'.json',dict(schemaVersion=1,revision=revision,bundle=info(bundle),items=items))
levels = [dict(path=i['path'],alt=i['alt']) for i in groups['gallery'] if '/60-' in i['path']]
(root/'website/gallery.js').write_text('const levels = '+json.dumps(levels,ensure_ascii=False,indent=2)+';\n')
downloads = {}
(root/'downloads').mkdir(exist_ok=True)
for key,filename in [('android','Android.apk'),('windows','Windows-x64.zip'),('macos','macOS.zip')]:
    dest = root/'downloads'/('Stars-Connect-'+filename)
    shutil.copyfile(build/dest.name,dest)
    downloads[key]=info(dest)
urls = {k:v['path'] for k,v in downloads.items()}
urls['ios'] = None  # Workspace archive is distributed via Releases, outside Git.
save('version.json',dict(schemaVersion=1,release='0.1.0',downloads=urls,files=downloads))
