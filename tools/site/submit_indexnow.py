"""Pošalji URL-ove iz generisanog sitemap-a IndexNow servisu.

Bez --submit radi samo proveru payload-a. Ključ nije tajna; javni dokaz ključa
generiše build.py na korenu sajta, prema IndexNow protokolu.
"""
import argparse
import hashlib
import json
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

SITE = 'https://barvis-studio.dev'
ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / 'dist'
KEY = hashlib.sha256(f'{SITE}:indexnow'.encode()).hexdigest()[:32]
ENDPOINT = 'https://api.indexnow.org/indexnow'


def sitemap_urls():
    root = ET.parse(DIST / 'sitemap.xml').getroot()
    ns = {'sm': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
    urls = [node.text for node in root.findall('sm:url/sm:loc', ns) if node.text]
    if not urls or len(urls) != len(set(urls)):
        raise SystemExit('Sitemap je prazan ili sadrži duplikate.')
    if any(not url.startswith(SITE + '/') for url in urls):
        raise SystemExit('Sitemap sadrži URL van BARVIS domena.')
    return urls


def payload():
    return {
        'host': 'barvis-studio.dev',
        'key': KEY,
        'keyLocation': f'{SITE}/{KEY}.txt',
        'urlList': sitemap_urls(),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--submit', action='store_true', help='Pošalji payload; bez ovoga samo proveri.')
    args = parser.parse_args()
    data = payload()
    if not args.submit:
        print(f'IndexNow dry-run: {len(data["urlList"])} URL-ova; keyLocation={data["keyLocation"]}')
        return
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(data).encode('utf-8'),
        headers={'Content-Type': 'application/json; charset=utf-8', 'User-Agent': 'BARVIS-Studio-IndexNow/1.0'},
        method='POST',
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            if response.status not in (200, 202):
                raise SystemExit(f'IndexNow neočekivan status: {response.status}')
            print(f'IndexNow prihvatio {len(data["urlList"])} URL-ova (HTTP {response.status}).')
    except urllib.error.HTTPError as exc:
        body = exc.read().decode('utf-8', errors='replace')[:500]
        raise SystemExit(f'IndexNow HTTP {exc.code}: {body}') from exc


if __name__ == '__main__':
    main()

