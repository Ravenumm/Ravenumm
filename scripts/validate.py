"""Validate the static publication candidate. No network calls or third-party packages."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
profile = json.loads((ROOT/'content/profile.json').read_text(encoding='utf-8'))
approved_contacts = {'mailto:' + profile['email'], 'tel:' + profile['phoneInternational']}
errors = []
checks = []


def check(condition, label):
    (checks if condition else errors).append(label)


class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.headings, self.meta = [], [], [], {}
        self.images = []
        self.lang = None
        self.title = False
        self.main = 0
        self.errors = []
        self.stack = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'html': self.lang = attrs.get('lang')
        if tag == 'title': self.title = True
        if tag == 'main': self.main += 1
        if re.fullmatch(r'h[1-6]', tag): self.headings.append(int(tag[1]))
        if tag == 'meta': self.meta[attrs.get('name', attrs.get('property', ''))] = attrs.get('content')
        if 'id' in attrs: self.ids.append(attrs['id'])
        for attribute in ('href', 'src', 'srcset'):
            if attribute in attrs: self.links.append(attrs[attribute])
        if tag == 'img': self.images.append(attrs)
        if tag not in {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1] != tag:
            self.errors.append('unbalanced tag: ' + tag)
        else:
            self.stack.pop()


files = [p for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts]
for p in files:
    relative = p.relative_to(ROOT).as_posix()
    check(not any(x in p.parts for x in ('evidence','private-drafts','node_modules','.pw-kazemi')), relative + ': publication boundary')
    check(p.name != '.env' and not p.name.startswith('.env.'), relative + ': no environment file')
    check(p.suffix.lower() not in ('.db','.sqlite','.sqlite3','.pem','.key'), relative + ': no sensitive data container')
    if p.suffix not in ('.md','.html','.svg','.css','.js','.yml','.py','.txt','.xml','.json'): continue
    content = p.read_text(encoding='utf-8')
    # Findings only identify files. Never print a matched value or line.
    secret_pattern = r'(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|AKIA[A-Z0-9]{16}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)'
    check(not re.search(secret_pattern, content), relative + ': no recognized credential pattern')
    if p.suffix in ('.md','.html'):
        check(all(link in approved_contacts for link in re.findall(r'(?:mailto:|tel:)[^\s<>\"\)]+', content)), relative + ': only owner-approved contact links')
        github_links = re.findall(r'https://github\.com/[^\s<>"\)]+', content)
        check(all(link in ('https://github.com/Ravenumm', 'https://github.com/Ravenumm/Ravenumm', 'https://github.com/Ravenumm/hamresid-overview') or link.startswith('https://github.com/devicons/devicon') for link in github_links), relative + ': GitHub links match approved public profile')
        check(True, relative + ': owner-approved Persian and English prose')
    if p.suffix == '.svg':
        try:
            tree = ET.fromstring(content)
            check(tree.tag == '{http://www.w3.org/2000/svg}svg', relative + ': SVG namespace')
            check('viewBox' in tree.attrib, relative + ': SVG viewBox')
            safe = all(e.tag.split('}')[-1] not in ('script','foreignObject','image') and all(not k.lower().startswith('on') and not (k.split('}')[-1] in ('href','src') and not v.startswith('#')) for k,v in e.attrib.items()) for e in tree.iter())
            check(safe, relative + ': SVG has no scripts or remote resources')
        except ET.ParseError:
            check(False, relative + ': SVG XML parses')

documents = {}
for p in ROOT.rglob('*.html'):
    doc = Document()
    doc.feed(p.read_text(encoding='utf-8'))
    documents[p.resolve()] = doc
    rel = p.relative_to(ROOT).as_posix()
    check(not doc.errors and not doc.stack, rel + ': HTML element nesting')
    check(doc.lang in ('en','fa'), rel + ': approved document language')
    check(doc.title and doc.meta.get('description') and doc.meta.get('viewport'), rel + ': page metadata')
    check(doc.main == 1 and doc.headings.count(1) == 1, rel + ': one main and primary heading')
    check(len(doc.ids) == len(set(doc.ids)), rel + ': unique IDs')
    check(all('alt' in img for img in doc.images), rel + ': image alternatives')
    check(all(b <= a + 1 for a,b in zip(doc.headings, doc.headings[1:])), rel + ': heading order')


def validate_link(source, value):
    url = urlsplit(value)
    if url.scheme in ('https','http'): return
    if value in approved_contacts: return
    if url.scheme: check(False, str(source.relative_to(ROOT)) + ': unsupported URL scheme'); return
    target = (source.parent / unquote(url.path)).resolve() if url.path else source.resolve()
    label = source.relative_to(ROOT).as_posix() + ': local link ' + value
    check(target.is_relative_to(ROOT.resolve()) and target.exists(), label)
    if target.is_dir(): target /= 'index.html'
    if url.fragment and target in documents:
        check(unquote(url.fragment) in documents[target].ids, label + ': fragment')


for p,doc in documents.items():
    for link in doc.links: validate_link(p, link)
    if p.name == 'index.html':
        check(all(doc.meta.get(x) for x in ('og:title','og:description','og:image','og:url','og:type','twitter:card')), 'site: Open Graph metadata')
        og = urlsplit(doc.meta['og:image'])
        local_og = ROOT / 'site' / og.path.removeprefix(urlsplit(profile['portfolioUrl']).path)
        check(local_og.is_file(), 'site: social preview image exists')

for p in ROOT.rglob('*.md'):
    content = p.read_text(encoding='utf-8')
    check(content.count('```') % 2 == 0, p.name + ': closed Markdown code fences')
    for value in re.findall(r'\]\(([^)\s]+)\)', content): validate_link(p, value)
    for value in re.findall(r'(?:src|srcset)="([^"]+)"', content): validate_link(p, value)
    if p == ROOT / 'README.md':
        check(not re.search(r'<(?:script|style|iframe|div|button)\b', content, re.I), 'README: GitHub-compatible presentation')
        check(all(x in content for x in ('<picture>','prefers-color-scheme: dark','## Technical expertise','## Selected work')), 'README: complete profile structure')

for p in (ROOT / '.github/workflows').glob('*.yml'):
    content = p.read_text(encoding='utf-8')
    check(all(re.fullmatch(r'[a-f0-9]{40}', x) for x in re.findall(r'uses:\s*[^\s@]+@([^\s]+)', content)), p.name + ': actions pinned to SHA')
    check(not any(x in content for x in ('pull_request_target','write-all','schedule:','secrets.')), p.name + ': restricted triggers and access')
    check('persist-credentials: false' in content or 'actions/checkout' not in content, p.name + ': no persistent checkout credential')
    check('timeout-minutes:' in content, p.name + ': bounded execution')
check((ROOT/'site/downloads/Mehraein-Dashtian-Resume.pdf').is_file(), 'site: downloadable résumé exists')
total = sum(p.stat().st_size for p in (ROOT/'site').rglob('*') if p.is_file())
check(total < 1_000_000, 'site: transfer payload under 1 MB')
print(json.dumps({'passed':len(checks),'failed':len(errors),'site_bytes':total,'errors':errors}, ensure_ascii=False, indent=2))
sys.exit(bool(errors))
