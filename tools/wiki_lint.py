# -*- coding: utf-8 -*-
"""Lint the LLM wiki: index consistency, internal links, raw links, orphan pages, raw existence."""
import os, re, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = os.path.join(BASE, "wiki")

articles = {}
for dp, dn, fn in os.walk(WIKI):
    for f in fn:
        if f.endswith(".md") and f not in ("index.md", "log.md"):
            p = os.path.join(dp, f)
            articles[os.path.relpath(p, WIKI)] = p

print("wiki articles:", len(articles))

# 1. index consistency
idx = open(os.path.join(WIKI, "index.md"), encoding="utf-8").read()
idx_links = set(re.findall(r"\]\(([^)]+\.md)\)", idx))
indexed = set()
for l in idx_links:
    full = os.path.normpath(os.path.join(WIKI, l))
    if os.path.exists(full):
        r = os.path.relpath(full, WIKI)
        if r in articles:
            indexed.add(r)
    else:
        missing_files.add(l) if 'missing_files' in dir() else None
missing_files = sorted(l for l in idx_links if not os.path.exists(os.path.normpath(os.path.join(WIKI, l))))
missing_from_index = sorted(set(articles) - indexed)
print("not in index:", missing_from_index)
print("index → missing file:", missing_files)

# 2. links inside articles
bad_links = []
raw_links = 0
raw_missing = []
for rel, p in articles.items():
    txt = open(p, encoding="utf-8").read()
    d = os.path.dirname(p)
    for m in re.finditer(r"\]\(([^)#\s]+\.md)\)", txt):
        tgt = m.group(1)
        if tgt.startswith("http"):
            continue
        full = os.path.normpath(os.path.join(d, tgt))
        if "raw/" in tgt or full.startswith(os.path.join(BASE, "raw")):
            raw_links += 1
            if not os.path.exists(full):
                raw_missing.append((rel, tgt))
        else:
            if not os.path.exists(full):
                bad_links.append((rel, tgt))
print("wiki-internal broken links:", len(bad_links))
for b in bad_links[:40]:
    print("   ", b)
print("raw links:", raw_links, "missing:", len(raw_missing))
for b in raw_missing[:40]:
    print("   RAW MISSING", b)

# 3. orphan pages (no inbound links besides index)
inbound = {k: 0 for k in articles}
for rel, p in articles.items():
    txt = open(p, encoding="utf-8").read()
    d = os.path.dirname(p)
    for m in re.finditer(r"\]\(([^)#\s]+\.md)\)", txt):
        tgt = m.group(1)
        if tgt.startswith("http"):
            continue
        full = os.path.normpath(os.path.join(d, tgt))
        for k, v in articles.items():
            if os.path.normpath(v) == full and k != rel:
                inbound[k] += 1
for k in sorted(articles):
    if inbound[k] == 0:
        print("orphan:", k)

# 4. raw coverage: which raw files are linked from at least one article?
raw_files = []
for dp, dn, fn in os.walk(os.path.join(BASE, "raw")):
    for f in fn:
        if f.endswith(".md"):
            raw_files.append(os.path.join(dp, f))
linked_raw = set()
for rel, p in articles.items():
    txt = open(p, encoding="utf-8").read()
    d = os.path.dirname(p)
    for m in re.finditer(r"\]\(([^)#\s]+\.md)\)", txt):
        full = os.path.normpath(os.path.join(d, m.group(1)))
        if full.startswith(os.path.join(BASE, "raw")):
            linked_raw.add(full)
unlinked = [r for r in raw_files if r not in linked_raw]
print("raw files:", len(raw_files), "linked from wiki:", len(linked_raw), "unlinked:", len(unlinked))
for u in sorted(unlinked)[:60]:
    print("   unlinked raw:", os.path.relpath(u, BASE))
