#!/usr/bin/env python3
"""Build-time helper: link candidate concepts/stories/entities to top archive docs."""
import argparse
import json
import os
import sys


TRANS = str.maketrans({
    '’': "'", '‘': "'", '“': '"', '”': '"',
    '–': '-', '—': '-', '…': '...', ' ': ' ',
})


def norm(s):
    return s.lower().translate(TRANS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--archive', default=os.path.expanduser('~/.buffett/archive'))
    ap.add_argument('--candidates', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'candidates.json'))
    ap.add_argument('--docs', default=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'docs.json'))
    ap.add_argument('--out', default='/tmp/wb-links.json')
    ap.add_argument('--top', type=int, default=5)
    args = ap.parse_args()

    with open(args.candidates, encoding='utf-8') as f:
        candidates = json.load(f)
    with open(args.docs, encoding='utf-8') as f:
        docs = json.load(f)
    meta = {d['path']: d for d in docs}

    texts = {}
    for d in docs:
        p = os.path.join(args.archive, d['path'])
        try:
            with open(p, encoding='utf-8', errors='replace') as f:
                texts[d['path']] = norm(f.read())
        except OSError:
            pass

    result = {}
    for section, items in candidates.items():
        result[section] = {}
        for cid, aliases in items.items():
            per_doc = []
            for path, text in texts.items():
                hits = 0
                sample = ''
                for a in aliases:
                    a_l = norm(a)
                    c = text.count(a_l)
                    if c:
                        hits += c
                        if not sample:
                            i = text.find(a_l)
                            sample = text[max(0, i - 80):i + len(a_l) + 120].replace('\n', ' ')
                if hits:
                    d = meta[path]
                    per_doc.append({
                        'path': path,
                        'year': d.get('year'),
                        'title': d.get('title', ''),
                        'category': d.get('category'),
                        'hits': hits,
                        'sample': sample.strip(),
                    })
            per_doc.sort(key=lambda x: (-x['hits'], -(x['year'] or 0)))
            result[section][cid] = per_doc[:args.top]

    with open(args.out, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=1, ensure_ascii=False)

    for section, items in result.items():
        print(f"\n## {section}")
        for cid, links in items.items():
            top = '; '.join(f"{l['year']} {os.path.basename(l['path'])[:42]} ({l['hits']})" for l in links[:3])
            print(f"{cid}: {top}")


if __name__ == '__main__':
    main()
