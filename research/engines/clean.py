"""Clean Gutenberg plain texts for training: strip PG header/footer and all PG references,
illustration/transcriber notes, tables of contents; dedupe paragraphs across files."""
import re, sys, os, hashlib, json
DROP_LINE = re.compile(r'^\s*(\[Illustration[^\]]*\]?|\[Transcriber|Transcriber.s Note|Produced by|E-text prepared|Etext prepared|.*Project Gutenberg.*|.*gutenberg\.org.*|.*Distributed Proofread.*|\[Footnote)', re.I)
FRONT = re.compile(r'Copyright|All Rights Reserved|HARPER & BROTHERS|Printed in|Transcribed|PUBLISHERS|^\[Picture|^\[From an|PREFATORY NOTE|Illustrations taken|First published in|^Note: \(|\bETEXT\b|@|8vo|\bnet\.$')
def body(t):
    t = t.replace('\r', '').replace('﻿', '')
    s = re.search(r'\*\*\* ?START OF.*?\*\*\*', t); e = re.search(r'\*\*\* ?END OF', t)
    return t[s.end() if s else 0: e.start() if e else len(t)]
def paragraphs(t):
    out = []
    for p in re.split(r'\n\s*\n', t):
        lines = [l for l in p.split('\n') if not DROP_LINE.match(l)]
        p = ' '.join(l.strip() for l in lines).strip()
        p = re.sub(r'_([^_]+)_', r'\1', p); p = re.sub(r'\s+', ' ', p)
        if not p: continue
        words = p.split()
        if len(words) < 4 and not re.search(r'[.!?"”]$', p): continue   # headings, TOC lines
        if re.fullmatch(r'[A-Z0-9 .,;:\'\-—]+', p) and len(words) < 15: continue  # ALL CAPS headings
        if FRONT.search(p) or p.count('CHAPTER') + p.count('Chapter') >= 2 or re.match(r'(CHAPTER|Chapter|CHAP\.|BOOK|VOLUME|PART)\b', p): continue
        letters = [c for c in p if c.isalpha()]
        if letters and sum(c.isupper() for c in letters)/len(letters) > 0.6 and len(letters) > 12: continue
        if re.fullmatch(r'[*\s.]+', p) or len(re.findall(r'\b(?:\d+|[IVXL]+)\. [A-Z]', p)) >= 3: continue
        p = re.sub(r'\[\d+\]|\[\*\]', '', p)
        out.append(p)
    return out
if __name__ == '__main__':
    src, dst, skip_json = sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None
    skip = json.load(open(skip_json)) if skip_json else {}   # {file: [start_para, end_para) ranges to drop}
    seen = set(); os.makedirs(dst, exist_ok=True); tot = 0
    for f in sorted(os.listdir(src)):
        ps = paragraphs(body(open(os.path.join(src, f), encoding='utf-8', errors='replace').read()))
        for a, b in skip.get(f, []):   # drop from paragraph containing a up to (not incl.) paragraph containing b
            i = next(k for k, p in enumerate(ps) if p and a in p)
            j = next((k for k, p in enumerate(ps) if k > i and p and b and b in p), len(ps))
            ps[i:j] = [None]*(j-i)
        keep = []
        for p in ps:
            if p is None: continue
            h = hashlib.md5(p.lower().encode()).hexdigest()
            if len(p) > 60 and h in seen: continue
            seen.add(h); keep.append(p)
        n = sum(len(p.split()) for p in keep); tot += n
        open(os.path.join(dst, f), 'w', encoding='utf-8').write('\n\n'.join(keep) + '\n')
        print(f, len(keep), 'paras', n, 'words')
    print('TOTAL words', tot)
