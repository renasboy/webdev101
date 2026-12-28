"""Build the static site with Python 3 and Pandoc 3."""
import re
import shutil
import subprocess
from pathlib import Path
from html.parser import HTMLParser

root = Path(__file__).resolve().parents[1]
site = root / 'site'
site.mkdir(exist_ok=True)
for path in [*(root/'diagrams').glob('*.svg'), root/'examples/catalogue/public/products.json', root/'examples/catalogue/public/products.js']:
    destination = site / path.relative_to(root)
    destination.parent.mkdir(exist_ok=True, parents=True)
    shutil.copy(path, destination)
shutil.copy(root/'LICENSE', site)
src = (root/'README.md').read_text()
body = subprocess.check_output(['pandoc','-f','gfm','-t','html5','--wrap=none',
                                '--no-highlight'], input=src, text=True)
# Combine the stable GitHub anchors with the visible headings.
body = re.sub(r'<p><a id="([^"]+)"></a></p>\n<h([23]) id="[^"]+">',
              r'<h\2 id="\1">',body)
chapters = re.findall(r'<h2 id="([^"]+)">(\d+)\. (.*?)</h2>',body)
assert [int(n) for _,n,_ in chapters] == list(range(1,20))
nav = []
for i,(key,n,title) in enumerate(chapters):
    name = title.split(' [')[0]
    nav.append(f'<a href="#{key}"><b>{int(n):02}</b> {name}</a>')
    heading = f'<h2 id="{key}">{n}. {title}</h2>'
    links = []
    for j,direction in [(i-1,'← Previous'),(i+1,'Next →')]:
        if 0 <= j < len(chapters):
            links.append(f'<a href="#{chapters[j][0]}">{direction}</a>')
    body = body.replace(heading,heading+'<div class="turn">'+' '.join(links)+'</div>')
body = re.sub(r'\[((F2B|B2F|PL) - \d)\]',r'<small class="\2">\1</small>',body)
body = re.sub(r'<img src="([^"]+)" alt="([^"]*)" />',r'<a href="\1"><img src="\1" alt="\2"></a>',body)
question, story, rest = body.split('</p>', 2)
body = ('<section class="cover"><div><div class="kicker">GNU/Linux · 19 lessons</div>'
        + question + '</p>' + story + '</p><a class="start" href="#intro">Begin lesson 1 →</a></div>'
        '<img src="penguins.png" alt="An adult king penguin bends toward a brown, downy chick on the shore."></section>'
        + rest)
page = (root/'web/layout.html').read_text().replace('NAV_LINKS',''.join(nav)).replace('COURSE_BODY',body)
for name in ['style.css','reader.js','penguins.png']:
    shutil.copy(root/'web'/name,site)
class Check(HTMLParser):
    def handle_starttag(self,tag,attrs):
        a = dict(attrs)
        if 'id' in a:
            assert a['id'] not in ids, a['id']
            ids.add(a['id'])
        for key in ['href','src']:
            if key in a:
                links.add(a[key])

ids,links=set(),set()
Check().feed(page)
for url in links:
    if url.startswith('#'):
        assert url[1:] in ids,url
    elif '://' not in url:
        assert (site/url).is_file(),url
(site/'index.html').write_text(page)
print(f'Built 19 chapters. Checked {len(links)} distinct link targets and assets for local references.')
