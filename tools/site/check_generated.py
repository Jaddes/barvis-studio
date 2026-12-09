"""Statička QA provera generisanog sajta: metapodaci, JSON-LD, sitemap i interni linkovi."""
import json
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / 'dist'
SITE = 'https://barvis-studio.dev'


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title_count = 0
        self.h1_count = 0
        self.description = None
        self.canonical = None
        self.links = []
        self.json_ld = []
        self._in_head = False
        self._in_title = False
        self._json = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'head':
            self._in_head = True
        elif tag == 'title' and self._in_head:
            self._in_title = True
        elif tag == 'h1':
            self.h1_count += 1
        elif tag == 'meta' and attrs.get('name') == 'description':
            self.description = attrs.get('content')
        elif tag == 'link' and attrs.get('rel') == 'canonical':
            self.canonical = attrs.get('href')
        elif tag == 'a' and attrs.get('href'):
            self.links.append(attrs['href'])
        elif tag == 'script' and attrs.get('type') == 'application/ld+json':
            self._json = []

    def handle_data(self, data):
        if self._in_title and data.strip():
            self.title_count += 1
        if self._json is not None:
            self._json.append(data)

    def handle_endtag(self, tag):
        if tag == 'head':
            self._in_head = False
        elif tag == 'title' and self._in_title:
            self._in_title = False
        elif tag == 'script' and self._json is not None:
            self.json_ld.append(''.join(self._json))
            self._json = None


def public_path(file):
    rel = file.relative_to(DIST).as_posix()
    if rel == 'index.html':
        return '/'
    if rel.endswith('/index.html'):
        return '/' + rel[:-10]
    return '/' + rel


def local_target(current_path, href):
    parsed = urlsplit(href)
    if parsed.scheme in ('mailto', 'tel', 'viber', 'javascript'):
        return None
    if parsed.netloc and parsed.netloc != 'barvis-studio.dev':
        return None
    path = unquote(parsed.path)
    if parsed.scheme or parsed.netloc:
        resolved = path or '/'
    else:
        resolved = urljoin(current_path, path or current_path)
    if resolved.endswith('/'):
        resolved += 'index.html'
    target = DIST / resolved.lstrip('/')
    return target


def main():
    errors = []
    pages = sorted(DIST.rglob('*.html'))
    canonicals = {}
    for file in pages:
        parser = PageParser()
        parser.feed(file.read_text(encoding='utf-8'))
        path = public_path(file)
        if parser.title_count != 1:
            errors.append(f'{path}: očekivan jedan title, nađeno {parser.title_count}')
        if parser.h1_count != 1:
            errors.append(f'{path}: očekivan jedan h1, nađeno {parser.h1_count}')
        if not parser.description or len(parser.description) < 20:
            errors.append(f'{path}: meta description nedostaje ili je prekratak')
        if not parser.canonical:
            errors.append(f'{path}: canonical nedostaje')
        elif file.name != '404.html':
            if parser.canonical in canonicals:
                errors.append(f'{path}: canonical duplikat sa {canonicals[parser.canonical]}')
            canonicals[parser.canonical] = path
        for block in parser.json_ld:
            try:
                json.loads(block)
            except json.JSONDecodeError as exc:
                errors.append(f'{path}: neispravan JSON-LD ({exc})')
        for href in parser.links:
            target = local_target(path, href)
            if target is not None and not target.exists():
                errors.append(f'{path}: nepostojeći interni link {href} -> {target.relative_to(DIST)}')

    ns = {'sm': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
    root = ET.parse(DIST / 'sitemap.xml').getroot()
    sitemap_urls = [node.text for node in root.findall('sm:url/sm:loc', ns) if node.text]
    if len(sitemap_urls) != len(set(sitemap_urls)):
        errors.append('sitemap.xml: duplirani URL-ovi')
    sitemap_set = set(sitemap_urls)
    canonical_set = {url for url in canonicals if url != f'{SITE}/404.html'}
    if sitemap_set != canonical_set:
        missing = sorted(canonical_set - sitemap_set)
        extra = sorted(sitemap_set - canonical_set)
        errors.append(f'sitemap/canonical razlika; nedostaje={missing[:5]}, višak={extra[:5]}')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'generated QA: {len(pages)} HTML stranica, {len(sitemap_urls)} indeksabilnih URL-ova, svi interni linkovi ispravni')


if __name__ == '__main__':
    main()

