#!/usr/bin/env python3
"""Validate the knowledge files: references, paths, and story quotations."""
import json
import os
import re
import sys

TRANS = str.maketrans({
    '’': "'", '‘': "'", '“': '"', '”': '"',
    '–': '-', '—': '-', '…': '...', ' ': ' ',
})


def norm(s):
    return s.lower().translate(TRANS).replace('\\', '')


def main():
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data = os.path.join(here, 'data')
    archive = os.path.join(os.path.expanduser('~/.buffett'), 'archive')
    if not os.path.isdir(archive):
        archive = os.path.join(here, 'archive')

    concepts = json.load(open(os.path.join(data, 'concepts.json')))['concepts']
    stories = json.load(open(os.path.join(data, 'stories.json')))['stories']
    entities = json.load(open(os.path.join(data, 'entities.json')))['entities']
    docs = json.load(open(os.path.join(data, 'docs.json')))
    paths = {d['path'] for d in docs}

    cids = {c['id'] for c in concepts}
    sids = {s['id'] for s in stories}
    errors, warnings = [], []

    for c in concepts:
        for s in c.get('stories', []):
            if s not in sids:
                errors.append(f"concept {c['id']} references missing story {s}")
        for r in c.get('related', []):
            if r not in cids:
                warnings.append(f"concept {c['id']} related -> unknown {r}")
        for p in c.get('key_docs', []):
            if p not in paths:
                errors.append(f"concept {c['id']} key_doc missing: {p}")

    for s in stories:
        if s.get('source') and s['source'] not in paths:
            errors.append(f"story {s['id']} source missing: {s['source']}")

    for e in entities:
        for p in e.get('key_docs', []):
            if p not in paths:
                errors.append(f"entity {e['id']} key_doc missing: {p}")

    verified, failed = 0, []
    for s in stories:
        q = s.get('quote')
        if not q:
            continue
        needle = re.sub(r'\s+', ' ', norm(q)).strip()
        found = False
        for d in docs:
            p = os.path.join(archive, d['path'])
            try:
                text = norm(open(p, encoding='utf-8', errors='replace').read())
            except OSError:
                continue
            text = re.sub(r'\s+', ' ', text)
            if needle in text:
                found = True
                break
        if found:
            verified += 1
        else:
            failed.append(s['id'])

    print(f"concepts={len(concepts)} stories={len(stories)} entities={len(entities)}")
    print(f"quotes verified={verified} failed={len(failed)}")
    for e in errors:
        print('ERROR:', e)
    for w in warnings:
        print('WARN:', w)
    if failed:
        print('QUOTE FAILED:', ', '.join(failed))
    if errors or failed:
        sys.exit(1)
    print('OK')


if __name__ == '__main__':
    main()
