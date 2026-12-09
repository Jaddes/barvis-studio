"""Jednokratno generiši prevode novih growth/AI sadržaja i sačuvaj ih kao JSON.

Koristi javni Google Translate endpoint samo pri eksplicitnom pokretanju. Build sajta
nikada ne poziva mrežu: objavljuje već sačuvane i pregledive JSON prevode.
"""
import argparse
import copy
import html
import importlib.util
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTENT = Path(__file__).parent / 'content'
OUT = CONTENT / 'growth_i18n'
LANGS = {'en': 'en', 'de': 'de', 'fr': 'fr', 'es': 'es', 'it': 'it', 'ru': 'ru',
         'zh': 'zh-CN', 'ja': 'ja', 'ko': 'ko', 'hu': 'hu'}
WRITTEN_BY = {'en': 'Written by', 'de': 'Verfasst von', 'fr': 'Écrit par', 'es': 'Escrito por',
              'it': 'Scritto da', 'ru': 'Автор', 'zh': '作者', 'ja': '著者', 'ko': '작성자', 'hu': 'Írta'}
AI_INTRO = {
    'en': 'This page is a concise, public source of facts about the studio.',
    'de': 'Diese Seite ist eine kurze, öffentliche Quelle mit Fakten über das Studio.',
    'fr': 'Cette page est une source publique concise d’informations sur le studio.',
    'es': 'Esta página es una fuente pública y concisa de información sobre el estudio.',
    'it': 'Questa pagina è una fonte pubblica e concisa di informazioni sullo studio.',
    'ru': 'Эта страница — краткий открытый источник фактов о студии.',
    'zh': '本页面简要公开介绍该工作室的基本信息。',
    'ja': 'このページは、スタジオに関する事実を簡潔にまとめた公開情報です。',
    'ko': '이 페이지는 스튜디오에 관한 사실을 간결하게 정리한 공개 정보입니다.',
    'hu': 'Ez az oldal a stúdióval kapcsolatos tények rövid, nyilvános forrása.',
}
SKIP_KEYS = {'slug', 'related', 'url', 'website', 'email', 'phone'}
PROTECTED = sorted({
    'BARVIS Studio', 'BARVIS', 'Fizio Alfa', 'BARVIS Focus', 'Boris Lahos', 'Novi Sad',
    'Python/Django', 'Python', 'Django', 'JavaScript', 'PostgreSQL', 'Docker', 'Web Push',
    'Excel', 'CSV/PDF', 'CSV', 'PDF', 'Google', 'IndexNow', 'LinkedIn', 'GitHub', 'WhatsApp',
    'FTN', 'schema.org', 'llms.txt', '/ai/', 'Markdown', 'HTTP', 'URL',
}, key=len, reverse=True)


def module(name):
    spec = importlib.util.spec_from_file_location(name, CONTENT / f'{name}.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def source_data():
    growth, ai = module('growth_sr'), module('ai_sr')
    return {
        'UPDATED_ISO': growth.UPDATED_ISO,
        'UPDATED_HUMAN': growth.UPDATED_HUMAN,
        'UI': copy.deepcopy(growth.UI),
        'COMMERCIAL': copy.deepcopy(growth.COMMERCIAL),
        'GUIDES': copy.deepcopy(growth.GUIDES),
        'AUTHOR': copy.deepcopy(growth.AUTHOR),
        'HUB': copy.deepcopy(growth.HUB),
        'AI_FACTS': copy.deepcopy(ai.FACTS),
        'AI_SERVICES': copy.deepcopy(ai.SERVICES),
        'AI_PROOF': copy.deepcopy(ai.PROOF),
    }


def should_translate(value, key):
    return (isinstance(value, str) and key not in SKIP_KEYS and
            not value.startswith(('http://', 'https://', 'mailto:', 'tel:')) and
            value != '2026-12-07')


def collect(node, key=None, out=None):
    out = out if out is not None else []
    if should_translate(node, key) and node not in out:
        out.append(node)
    elif isinstance(node, dict):
        for k, value in node.items():
            collect(value, k, out)
    elif isinstance(node, (list, tuple)) and key != 'related':
        for value in node:
            collect(value, key, out)
    return out


def protect(text, serial):
    replacements = {}
    counter = 0
    def token(value, kind):
        nonlocal counter
        # Samo brojevi: prevodioci menjaju reči unutar markera (npr. BARVIS -> БАРВИС).
        mark = f'[==9{serial:04d}{counter:03d}==]'
        counter += 1
        replacements[mark] = value
        return mark
    text = re.sub(r'<[^>]+>', lambda m: token(m.group(0), 'HTML'), text)
    for term in PROTECTED:
        text = text.replace(term, token(term, 'TERM'))
    return text, replacements


def restore(text, replacements):
    for mark, value in replacements.items():
        text = text.replace(mark, value)
    return html.unescape(text).strip()


def request_translation(text, target, attempts=4):
    query = urllib.parse.urlencode({'client': 'gtx', 'sl': 'sr', 'tl': target, 'dt': 't', 'q': text})
    url = 'https://translate.googleapis.com/translate_a/single?' + query
    for attempt in range(attempts):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'BARVIS-translation-builder/1.0'})
            with urllib.request.urlopen(req, timeout=45) as response:
                data = json.load(response)
            return ''.join(part[0] for part in data[0] if part and part[0])
        except Exception:
            if attempt == attempts - 1:
                raise
            time.sleep(1.5 * (attempt + 1))


def translate_strings(strings, target):
    result = {}
    prepared = []
    for serial, original in enumerate(strings):
        text, replacements = protect(original, serial)
        prepared.append((original, text, replacements))
    batches, current = [], []
    for item in prepared:
        projected = sum(len(x[1]) for x in current) + len(item[1]) + 80 * len(current)
        if current and (projected > 3500 or len(current) >= 18):
            batches.append(current)
            current = []
        current.append(item)
    if current:
        batches.append(current)
    for batch_no, batch in enumerate(batches, 1):
        separators = [f'[==8{batch_no:03d}{i:03d}==]' for i in range(len(batch) - 1)]
        combined = ''
        for i, (_, text, _) in enumerate(batch):
            combined += text
            if i < len(separators):
                combined += '\n' + separators[i] + '\n'
        translated = request_translation(combined, target)
        pieces = [translated]
        for separator in separators:
            next_pieces = []
            for piece in pieces:
                next_pieces.extend(piece.split(separator))
            pieces = next_pieces
        if len(pieces) != len(batch):
            raise RuntimeError(f'{target}: batch {batch_no} split mismatch {len(pieces)} != {len(batch)}')
        for (original, _, replacements), piece in zip(batch, pieces):
            result[original] = restore(piece, replacements)
        print(f'{target}: batch {batch_no}/{len(batches)} ({len(batch)} strings)')
        time.sleep(.15)
    return result


def replace(node, translations, key=None):
    if should_translate(node, key):
        return translations[node]
    if isinstance(node, dict):
        return {k: replace(value, translations, k) for k, value in node.items()}
    if isinstance(node, list):
        return [replace(value, translations, key) for value in node]
    if isinstance(node, tuple):
        return [replace(value, translations, key) for value in node]
    return node


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('languages', nargs='*', choices=sorted(LANGS), default=list(LANGS))
    args = parser.parse_args()
    data = source_data()
    strings = collect(data)
    OUT.mkdir(parents=True, exist_ok=True)
    for lang in (args.languages or list(LANGS)):
        translations = translate_strings(strings, LANGS[lang])
        localized = replace(data, translations)
        # Kratko srpsko „Piše” bez konteksta mašinski prevodilac često tumači kao celu rečenicu.
        localized['UI']['written_by'] = WRITTEN_BY[lang]
        # „Studiju” u srpskom znači studio, ali bez konteksta prevodilac ga čita kao akademsku studiju.
        localized['UI']['ai_intro'] = AI_INTRO[lang]
        path = OUT / f'{lang}.json'
        path.write_text(json.dumps(localized, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(f'{lang}: wrote {path} ({len(strings)} translated strings)')


if __name__ == '__main__':
    main()

