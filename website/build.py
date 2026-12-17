"""Stage Atlas of Methods from the main catalogue, without editing teaching content."""
from pathlib import Path
import re, html, shutil, posixpath, json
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
def asset_url(path):
    path = unquote(path)
    return 'library-previews/'+path.rsplit('/',1)[-1] if path.startswith('.github/previews/') else path

def asset(path):
    path = unquote(path)
    src = ROOT / path
    if src.is_file() and src.suffix.lower() in {'.svg','.png','.jpg','.jpeg','.webp','.gif'}:
        dest = OUT / asset_url(path)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
        return True
    return False
def esc(x): return html.escape(x, quote=True)
def is_pilot(path):
    return any(path.startswith(PREFIX+p+'/') for p in PILOT)
def chapter_path(name):
    return 'mapping.md' if name == MAPPING else 'chapters/'+re.sub(r'[^a-z0-9]+','-',name.lower()).strip('-')+'.md'
def page_path(path):
    return posixpath.join(posixpath.dirname(unquote(path)), 'index.md')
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
if not catalogue:
    raise SystemExit('No public tutorial entries found in README.md')
published = {unquote(x[1]):page_path(x[1]) for items in catalogue.values() for x in items if (ROOT/unquote(x[1])).is_file()}
# Keep the five public lessons in Atlas, without publishing archive notes or drafts.
density = PREFIX + 'sentiment-landscapes/'
series = {
    density + 'README.md': [
        ('1. From points to landscapes', '01-introduction.md'),
        ('2. Collecting Flickr data', '02-collecting-flickr-data.md'),
        ('3. Spatial density in QGIS', '03-spatial-density-qgis.md'),
        ('4. Landscape in Grasshopper', '04-grasshopper-landscape.md'),
        ('5. From Rhino to Illustrator', '05-representing-the-landscape.md'),
    ]
}
for overview, lessons in series.items():
    if overview in published:
        for _, filename in lessons:
            source = posixpath.join(posixpath.dirname(overview), filename)
            published[source] = source

def card(item, origin):
    title,path,desc,image = item
    if unquote(path) in published:
        href = posixpath.relpath(published[unquote(path)].replace('.md','.html'), origin)
    else: href = BASE + quote(unquote(path), safe='/')
    thumb = ''
    if image and asset(image):
        url = posixpath.relpath(asset_url(image), origin)
        thumb = f'<img loading="lazy" src="{esc(quote(url,safe="/"))}" alt="">'
    else: thumb = '<span class="placeholder" aria-hidden="true">RC</span>'
    return f'<a class="resource" href="{esc(href)}">{thumb}<div><h3>{esc(title)}</h3><p>{esc(desc)}</p></div></a>'
home = ['# Atlas of Methods', '<div class="eyebrow">RC15 / PERVASIVE URBANISM</div>', '<h1 class="atlas-title">Atlas of Methods</h1>', '<div class="intro">An open library of computational methods, tutorials and experiments in architecture and urban design.</div>', '<nav class="library-nav" aria-label="Library navigation"><a href="#explore-the-library">Library</a><a href="#browse-by-software">Software</a><button type="button" onclick="onSearchBarClick(event)" aria-haspopup="dialog" aria-controls="search-dialog">Search</button><a href="#about">About</a></nav>', '## Explore the library', '<div class="topic-grid">']
for i,(name,items) in enumerate(catalogue.items()):
    url = chapter_path(name).replace('.md','.html')
    candidates = list(reversed(items)) if name == 'Physical computing and interaction' else items
    image = next((x[3] for x in candidates if x[3] and asset(x[3])), None)
    thumb = f'<img src="{esc(quote(asset_url(image),safe="/"))}" alt="">' if image else ''
    home.append(f'<a class="topic" href="{esc(url)}">{thumb}<div><h3>{esc(name)}</h3></div></a>')
home += ['</div>', '## Featured tutorials', '<div class="resource-grid">']
home += [card(x,'.') for x in catalogue.get(MAPPING, []) if is_pilot(x[1])]
home += ['</div>', '## Browse by software', '<div class="software-links">']
for name,slug in [('QGIS','qgis'),('Rhino and Grasshopper','rhino-grasshopper'),('vvvv','vvvv'),('Python','python'),('Arduino','arduino'),('Illustrator','illustrator')]:
    home.append(f'<a href="{BASE}software/{slug}.md">{name}</a>')
home += ['</div>', '## About', 'Atlas of Methods is the permanent teaching library of RC15 (Pervasive Urbanism), developed incrementally. [View the repository](https://github.com/PervasiveUrbanism/RC15-Resources).', '<div class="masthead-credit"><span>The Bartlett · UCL</span><span class="masthead-dot" aria-hidden="true"></span></div>']
put('index.md','\n\n'.join(home))
for name,items in catalogue.items():
    chapter = chapter_path(name)
    origin = posixpath.dirname(chapter) or '.'
    content = ['# '+name, '<div class="resource-grid">']
    content += [card(x,origin) for x in items]
    content += ['</div>']
    put(chapter,'\n\n'.join(content))
# Publish catalogue readmes in their original folder structure; copy referenced images.
for original, staged in published.items():
    readme = ROOT / original
    text = readme.read_text(encoding='utf-8')
    origin = readme.parent.relative_to(ROOT).as_posix()
    def link_dest(url):
        if url.startswith(('#','http:','https:','mailto:','data:','//')): return url
        parsed = urlsplit(url)
        path = posixpath.normpath(posixpath.join(origin,unquote(parsed.path)))
        if path in published: return posixpath.relpath(published[path],origin)+('#'+parsed.fragment if parsed.fragment else '')
        if asset(path): return quote(posixpath.relpath(asset_url(path),origin),safe='/')+('#'+parsed.fragment if parsed.fragment else '')
        if (OUT/path).is_file(): return url
        return BASE+quote(path,safe='/')+('#'+parsed.fragment if parsed.fragment else '')
    # Inline Markdown links and HTML links; preserve fenced source code verbatim.
    chunks = re.split(r'(^\s*```[^\n]*\n.*?^\s*```[^\n]*$)',text,flags=re.M|re.S)
    for i in range(0,len(chunks),2):
        chunks[i]=re.sub(r'(\]\()([^\s)]+)(\))',lambda m:m[1]+link_dest(m[2])+m[3],chunks[i])
        chunks[i]=re.sub(r'((?:href|src)=")([^"]+)(")',lambda m:m[1]+(link_dest(m[2]).replace('index.md','index.html') if m[1].startswith('href') and not link_dest(m[2]).startswith(('https:','http:')) else link_dest(m[2]))+m[3],chunks[i])
    text=''.join(chunks)
    text += '\n\n---\n\n[View original on GitHub]('+BASE+readme.relative_to(ROOT).as_posix()+')\n'
    put(staged,text)
# Generate navigation from the same catalogue, including new chapters and tutorials.
nav = [{'Atlas of Methods':'index.md'}]
for name, items in catalogue.items():
    children = [{'Collection': chapter_path(name)}]
    for title, path, desc, image in items:
        source = unquote(path)
        if source not in published:
            continue
        if source in series:
            pages = [{'Overview': published[source]}]
            pages.extend({label: posixpath.join(posixpath.dirname(source), filename)}
                         for label, filename in series[source])
            children.append({title: pages})
        else:
            children.append({title: published[source]})
    nav.append({name:children})
template = (ROOT/'website'/'mkdocs.yml').read_text(encoding='utf-8')
(ROOT/'website'/'mkdocs.generated.yml').write_text(template.rstrip()+'\nnav: '+json.dumps(nav, ensure_ascii=False)+'\n', encoding='utf-8')
shutil.copyfile(ROOT/'website'/'style.css', OUT/'rc15-library-v6.css')
shutil.copyfile(ROOT/'website'/'theme-default.js', OUT/'theme-default.js')
print(f'Staged {sum(map(len,catalogue.values()))} catalogue entries; {len(published)} tutorials.')
