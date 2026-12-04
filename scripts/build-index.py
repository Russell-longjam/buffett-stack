#!/usr/bin/env python3
"""Build docs.json and qa-index.json from the Warren Buffett archive."""
import argparse
import json
import os
import re
from collections import Counter

FM_RE = re.compile(r'^---\s*$')
SECTION_RE = re.compile(r'^(#{2,3})\s+(.*)$')
NUM_RE = re.compile(r'^(\d+)[\.\)]\s*(.*)$')


def parse_frontmatter(lines):
    if not lines or not FM_RE.match(lines[0]):
        return {}, 0
    meta = {}
    end = None
    for i in range(1, len(lines)):
        if FM_RE.match(lines[i]):
            end = i
            break
        line = lines[i].rstrip('\n')
        if ':' in line:
            k, v = line.split(':', 1)
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in '"\'':
                v = v[1:-1]
            meta[k.strip()] = v
    if end is None:
        return {}, 0
    return meta, end + 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--archive', default=os.path.expanduser('~/.buffett/archive'))
    ap.add_argument('--out', default=os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data'))
    args = ap.parse_args()

    docs, entries = [], []
    eid = 0
    for root, dirs, files in os.walk(args.archive):
        dirs[:] = sorted(d for d in dirs if not d.startswith('.'))
        for fn in sorted(files):
            if not fn.endswith('.md'):
                continue
            path = os.path.join(root, fn)
            rel = os.path.relpath(path, args.archive)
            if rel in ('README.md', 'CATALOG.md'):
                continue
            with open(path, encoding='utf-8', errors='replace') as f:
                lines = f.readlines()
            meta, start = parse_frontmatter(lines)
            if not meta.get('title'):
                continue
            sections = []
            for i in range(start, len(lines)):
                m = SECTION_RE.match(lines[i])
                if not m:
                    continue
                level = len(m.group(1))
                raw = m.group(2).strip()
                num = NUM_RE.match(raw)
                title, order = (num.group(2), int(num.group(1))) if num else (raw, None)
                sections.append((title, raw, i + 1, level, order))
            year = int(meta['year']) if str(meta.get('year', '')).isdigit() else None
            wc = int(meta['word_count']) if str(meta.get('word_count', '')).isdigit() else None
            doc = {
                'title': meta.get('title', ''),
                'date': meta.get('date', ''),
                'year': year,
                'category': meta.get('category', ''),
                'source': meta.get('source', ''),
                'source_url': meta.get('source_url', ''),
                'word_count': wc,
                'path': rel,
                'sections': len(sections),
            }
            docs.append(doc)
            for title, raw, line, level, order in sections:
                eid += 1
                entries.append({
                    'id': eid,
                    'title': title,
                    'raw': raw,
                    'line': line,
                    'level': level,
                    'order': order,
                    'doc': doc['title'],
                    'path': rel,
                    'year': year,
                    'category': doc['category'],
                    'kind': 'qa' if doc['category'] == 'annual-meeting' and level == 3 else 'section',
                })

    docs.sort(key=lambda d: (d['category'], d['date'] or '', d['path']))
    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, 'docs.json'), 'w', encoding='utf-8') as f:
        json.dump(docs, f, indent=1, ensure_ascii=False)
    with open(os.path.join(args.out, 'qa-index.json'), 'w', encoding='utf-8') as f:
        json.dump(entries, f, indent=1, ensure_ascii=False)

    print(f"docs={len(docs)} entries={len(entries)} qa={sum(1 for e in entries if e['kind'] == 'qa')}")
    print("by category:", dict(Counter(d['category'] for d in docs)))
    print("words:", sum(d['word_count'] or 0 for d in docs))


if __name__ == '__main__':
    main()
