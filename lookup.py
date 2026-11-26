#!/usr/bin/env python3
"""Look up Antigravity UI labels in the bundled English–Chinese glossary."""
import argparse
import json
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path


def normalize(label):
    return ' '.join(unicodedata.normalize('NFKC', label).casefold().split())


def lookup(labels):
    exact = {}
    normalized = defaultdict(list)
    glossary = Path(__file__).resolve().with_name('glossary.tsv')
    for line in glossary.read_text(encoding='utf-8').splitlines():
        source, translation = line.split('\t', 1)
        exact[source] = translation
        candidates = normalized[normalize(source)]
        if translation not in candidates:
            candidates.append(translation)
    for label in labels:
        translations = [exact[label]] if label in exact else normalized.get(normalize(label), [])
        yield {'label': label, 'translations': translations}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='查询本地 Antigravity 界面词典；每项返回一个 JSON 对象。')
    parser.add_argument('labels', nargs='*', help='要查询的英文标签；也可通过标准输入逐行提供')
    args = parser.parse_args()
    if not args.labels and sys.stdin.isatty():
        parser.error('请提供标签，或通过标准输入逐行传入')
    labels = args.labels or [s.rstrip('\r\n') for s in sys.stdin if s.strip()]
    for entry in lookup(labels):
        print(json.dumps(entry, ensure_ascii=False))
