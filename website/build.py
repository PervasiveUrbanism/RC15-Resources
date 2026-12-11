"""Stage the public RC15 prototype from the existing catalogue, without editing it."""
from pathlib import Path
import re, html, shutil, posixpath
from urllib.parse import unquote, quote, urlsplit
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'website' / 'staged'
BASE = 'https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/'
RAW = 'https://raw.githubusercontent.com/PervasiveUrbanism/RC15-Resources/main/'
MAPPING = 'Mapping and spatial analysis'
PILOT = {'investigating-cities-from-space', 'heatmaps', 'mapbox-basemaps'}
PREFIX = 'tutorials/mapping-and-spatial-analysis/'
if OUT.exists(): shutil.rmtree(OUT)
OUT.mkdir()
def put(path, content):
    dest = OUT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content, encoding='utf-8')
def asset(path):
    path = unquote(path)
    src = ROOT / path
    if src.is_file() and src.suffix.lower() in {'.svg','.png','.jpg','.jpeg','.webp','.gif'}:
        dest = OUT / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
        return True
    return False
def esc(x): return html.escape(x, quote=True)
def is_pilot(path):
    return any(path.startswith(PREFIX+p+'/') for p in PILOT)
catalogue = {}
section = None
for line in (ROOT/'README.md').read_text(encoding='utf-8').splitlines():
    if line.startswith('### '):
        section = line[4:]
    if not line.startswith('|') or not section: continue
    match = re.search(r'\|\s*\[([^\]]+)\]\((tutorials/[^)]+)\)\s*\|\s*(.*?)\s*\|\s*$', line)
    if not match: continue
    title,path,desc = match.groups()
    img = re.search(r'<img src="([^"]+)"', line)
    image = img.group(1) if img else None
    catalogue.setdefault(section, []).append((title,path,desc,image))
assert MAPPING in catalogue and len(catalogue)==8, catalogue.keys()
def card(item, origin):
    title,path,desc,image = item
    if is_pilot(path):
        href = posixpath.relpath(path.replace('README.md','index.html'), origin)
    else: href = BASE + quote(unquote(path), safe='/')
    thumb = ''
    if image and asset(image):
        url = posixpath.relpath(unquote(image), origin)
        thumb = f'<img loading="lazy" src="{esc(quote(url,safe="/"))}" alt="">'
    else: thumb = '<span class="placeholder" aria-hidden="true">RC</span>'
    return f'<a class="resource" href="{esc(href)}">{thumb}<div><h3>{esc(title)}</h3><p>{esc(desc)}</p></div></a>'
home = ['# Atlas of Methods', '<div class="eyebrow">RC15 / PERVASIVE URBANISM</div>', '<h1 class="atlas-title">Atlas of Methods</h1>', '<div class="intro">An open library of computational methods, tutorials and experiments in architecture and urban design.</div>', '<nav class="library-nav" aria-label="Library navigation"><a href="#explore-the-library">Library</a><a href="#browse-by-software">Software</a><button type="button" onclick="onSearchBarClick(event)" aria-haspopup="dialog" aria-controls="search-dialog">Search</button><a href="#about">About</a></nav>', '## Explore the library', '<div class="topic-grid">']
for i,(name,items) in enumerate(catalogue.items()):
    url = 'mapping.html' if name==MAPPING else BASE + quote(items[0][1].rsplit('/',2)[0]+'/README.md',safe='/')
    image = next((x[3] for x in items if x[3] and asset(x[3])), None)
    thumb = f'<img src="{esc(image)}" alt="">' if image else ''
    home.append(f'<a class="topic" href="{esc(url)}">{thumb}<div><h3>{esc(name)}</h3></div></a>')
home += ['</div>', '## Featured tutorials', '<div class="resource-grid">']
home += [card(x,'.') for x in catalogue[MAPPING] if is_pilot(x[1])]
home += ['</div>', '## Browse by software', '<div class="software-links">']
for name,slug in [('QGIS','qgis'),('Rhino and Grasshopper','rhino-grasshopper'),('vvvv','vvvv'),('Python','python'),('Arduino','arduino'),('Illustrator','illustrator')]:
    home.append(f'<a href="{BASE}software/{slug}.md">{name}</a>')
home += ['</div>', '## About', 'Atlas of Methods is the permanent teaching library of RC15 (Pervasive Urbanism), developed incrementally. [View the repository](https://github.com/PervasiveUrbanism/RC15-Resources).', '<div class="masthead-credit"><span>The Bartlett · UCL</span><span class="masthead-dot" aria-hidden="true"></span></div>']
put('index.md','\n\n'.join(home))
mapping = ['# Mapping and spatial analysis','Explore cities through spatial data, mapping and environmental analysis.','<div class="resource-grid">']
mapping += [card(x,'.') for x in catalogue[MAPPING]]
mapping += ['</div>','The three featured tutorials are available in this prototype. Other resources open in GitHub.']
put('mapping.md','\n\n'.join(mapping))
# Keep the original folder layout for relative screenshots; links to un-staged files use GitHub.
for name in sorted(PILOT):
    source = ROOT / PREFIX / name
    if not source.is_dir(): raise SystemExit(f'Missing tutorial: {source}')
    for path in source.rglob('*'):
        if path.is_file(): asset(path.relative_to(ROOT).as_posix())
    readme = source/'README.md'
    text = readme.read_text(encoding='utf-8')
    origin = readme.parent.relative_to(ROOT).as_posix()
    def link_dest(url):
        if url.startswith(('#','http:','https:','mailto:','data:','//')): return url
        parsed = urlsplit(url)
        path = posixpath.normpath(posixpath.join(origin,unquote(parsed.path)))
        if (OUT/path).is_file(): return url
        if path == origin+'/README.md': return 'index.md'+('#'+parsed.fragment if parsed.fragment else '')
        return BASE+quote(path,safe='/')+('#'+parsed.fragment if parsed.fragment else '')
    # Inline Markdown links and HTML links; preserve fenced source code verbatim.
    chunks = re.split(r'(^\s*```[^\n]*\n.*?^\s*```[^\n]*$)',text,flags=re.M|re.S)
    for i in range(0,len(chunks),2):
        chunks[i]=re.sub(r'(\]\()([^\s)]+)(\))',lambda m:m[1]+link_dest(m[2])+m[3],chunks[i])
        chunks[i]=re.sub(r'((?:href|src)=")([^"]+)(")',lambda m:m[1]+link_dest(m[2])+m[3],chunks[i])
    text=''.join(chunks)
    text += '\n\n---\n\n[View original on GitHub]('+BASE+readme.relative_to(ROOT).as_posix()+')\n'
    put(origin+'/index.md',text)
shutil.copyfile(ROOT/'website'/'style.css', OUT/'rc15-library-v5.css')
shutil.copyfile(ROOT/'website'/'theme-default.js', OUT/'theme-default.js')
print(f'Staged {sum(map(len,catalogue.values()))} catalogue entries; {len(PILOT)} tutorials.')
