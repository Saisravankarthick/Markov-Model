"""Markov mimic test: generate per author, then ask the Delta attributor who wrote it."""
import re, sys, random, glob
from collections import defaultdict, Counter
sys.path.insert(0, __file__.rsplit('/',1)[0]); import lens
TOK = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?|[.,;:!?]")
def train(text, k):
    t = TOK.findall(lens.body(text)); m = defaultdict(list)
    for i in range(len(t)-k): m[tuple(t[i:i+k])].append(t[i+k])
    return t, m
def gen(t, m, k, n, rnd):
    starts = [i for i in range(len(t)-k) if t[i-1] == '.' and t[i][0].isupper()]
    s = rnd.choice(starts); out = t[s:s+k]
    while len(out) < n:
        nxt = m.get(tuple(out[-k:]))
        if not nxt: i = rnd.choice(starts); out += t[i:i+k]; continue
        out.append(rnd.choice(nxt))
    return out
def detok(ws): return re.sub(r' ([.,;:!?])', r'\1', ' '.join(ws))
def copied(out, src, L=8):
    grams = {tuple(src[i:i+L]) for i in range(len(src)-L)}
    hit = [tuple(out[i:i+L]) in grams for i in range(len(out)-L)]
    return round(100*sum(hit)/len(hit))
if __name__ == '__main__':
    rnd = random.Random(7); books = {}; texts = {}
    for p in glob.glob(sys.argv[1]+'/*.txt'):
        t = open(p, encoding='utf-8', errors='replace').read()
        a = re.search(r'^Author:\s*(.+)$', t, re.M).group(1).split()[-1]; texts[a] = t
        books[a] = [w.lower() for w in lens.WORD.findall(lens.body(t))]
    feats = lens.FUNC[:100]
    def prof(ws):
        c = Counter(ws); return [c[f]/len(ws) for f in feats]
    rows = {a: [prof(ws[i:i+3000]) for i in range(0, len(ws)-2999, 3000)] for a, ws in books.items()}
    allr = [r for v in rows.values() for r in v]
    mu = [sum(c)/len(c) for c in zip(*allr)]; sd = [max(1e-9,(sum((x-m)**2 for x in c)/len(c))**.5) for c,m in zip(zip(*allr),mu)]
    cent = {a: [sum(c)/len(c) for c in zip(*v)] for a, v in rows.items()}
    def who(ws):
        p = prof(ws); z = [(x-m)/s for x,m,s in zip(p,mu,sd)]
        return min(cent, key=lambda a: sum(abs(x-(c-m)/s) for x,c,m,s in zip(z,cent[a],mu,sd)))
    for k in (1, 2, 3):
        ok = 0; cp = []
        for a, t in texts.items():
            src, m = train(t, k); out = gen(src, m, k, 3000, rnd)
            ok += who([w.lower() for w in out if w[0].isalpha()]) == a; cp.append(copied(out, src))
        print(f'order {k}: attributed to the right author {ok}/{len(texts)}; copied 8-word runs avg {sum(cp)//len(cp)}%')
    for a in ('Twain', 'Shakespeare'):
        for k in (2, 3):
            src, m = train(texts[a], k); print(f'\n[{a}, order {k}]', detok(gen(src, m, k, 70, rnd)))
