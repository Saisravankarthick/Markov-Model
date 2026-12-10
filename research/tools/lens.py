"""Offline style metrics prototype (stdlib only). Usage: python -I lens.py files..."""
import re, sys, math, json, statistics as st
from collections import Counter

def body(t):
    t = t.replace('\r', '')
    s = re.search(r'\*\*\* ?START OF.*?\*\*\*', t); e = re.search(r'\*\*\* ?END OF', t)
    return t[s.end() if s else 0: e.start() if e else len(t)]

WORD = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")
ABBR = re.compile(r'\b(Mr|Mrs|Dr|St|Mme|Messrs|M)\.')
def sentences(t):
    t = ABBR.sub(r'\1', re.sub(r'\s+', ' ', t))
    parts = re.split(r'(?<=[.!?])["”’\']?\s+(?=["“‘\']?[A-Z])', t)
    return [p for p in parts if len(WORD.findall(p)) >= 2]

SENSE = set('''see saw seen look looked watch watched glance glimpse gleam glow glowed shine shone shadow shadows light dark bright dim
hear heard listen listened sound sounds noise loud quiet silence silent whisper whispered roar hum rang ring echo murmur
smell smelled smelt scent odour odor fragrance perfume reek stink
touch touched feel felt rough smooth cold warm hot wet damp soft hard sharp
taste tasted sweet bitter sour salt salty'''.split())
COLOUR = set('red blue green yellow white black grey gray brown pink purple golden gold silver crimson scarlet orange'.split())
FIRST = {'i','me','my','mine','myself','we','us','our'}
FUNC = ('the and of to a in that it was he i his you with as for had is her not but at on she be have by which '
        'him they this from all so were or are an my me one there would their we what been no if when out them '
        'up said who will could into more do then very now some about than only any its upon little can did must '
        'should may our such after before how like over these well much even down too where again your am shall '
        'never most own through those every while yet both though till until against whom why each because').split()

def metrics(text):
    b = body(text); ss = sentences(b)
    lens = [len(WORD.findall(s)) for s in ss]
    words = [w.lower() for w in WORD.findall(b)]; n = len(words); k = 1000 / n
    c = Counter(words)
    quoted = sum(len(m) for m in re.findall(r'["“][^"”]{1,2000}["”]', b))
    win = 500; ttr = st.mean(len(set(words[i:i+win]))/win for i in range(0, min(n, 40000)-win, 250))
    sim = len(re.findall(r'\b(like a|like an|like the|as if|as though)\b', b, re.I))
    m = st.mean(lens); sd = st.pstdev(lens)
    return dict(words=n, sentences=len(lens), sent_mean=round(m,1), sent_sd=round(sd,1), rhythm_cv=round(sd/m,2),
        short_pct=round(100*sum(l<8 for l in lens)/len(lens)), long_pct=round(100*sum(l>30 for l in lens)/len(lens)),
        dialogue_pct=round(100*quoted/max(1,len(b))), sense_k=round(k*sum(c[w] for w in SENSE),1),
        colour_k=round(k*sum(c[w] for w in COLOUR),1), ly_k=round(k*sum(v for w,v in c.items() if w.endswith('ly') and len(w)>4),1),
        simile_k=round(k*sim,2), and_k=round(k*c['and'],1), first_k=round(k*sum(c[w] for w in FIRST),1),
        semi_k=round(k*b.count(';'),1), dash_k=round(k*(b.count('--')+b.count('—')),1), excl_k=round(k*b.count('!'),1),
        mattr=round(ttr,3)), words

def delta_test(books, size=3000):
    """Burrows' Delta: chunk each book, z-score function words, nearest-other-chunk author accuracy."""
    chunks = []
    for name, ws in books.items():
        for i in range(0, len(ws)-size+1, size): chunks.append((name, Counter(ws[i:i+size])))
    feats = FUNC[:100]
    rows = [[c[f]/size for f in feats] for _, c in chunks]
    mu = [st.mean(col) for col in zip(*rows)]; sd = [st.pstdev(col) or 1 for col in zip(*rows)]
    z = [[(v-m)/s for v,m,s in zip(r,mu,sd)] for r in rows]
    hit = 0; conf = Counter()
    for i,(a,_) in enumerate(chunks):
        best = min((sum(abs(x-y) for x,y in zip(z[i],z[j]))/len(feats), chunks[j][0]) for j in range(len(chunks)) if j!=i)
        hit += best[1]==a; conf[(a,best[1])] += 1
    return len(chunks), round(hit/len(chunks),3), {f'{a}->{b}':v for (a,b),v in conf.items() if a!=b}

if __name__ == '__main__':
    out = {}; books = {}
    for p in sys.argv[1:]:
        t = open(p, encoding='utf-8', errors='replace').read()
        a = re.search(r'^Author:\s*(.+)$', t, re.M).group(1).strip().split()[-1]
        m, ws = metrics(t); out[a] = m; books[a] = ws
    keys = list(next(iter(out.values())))
    print('author'.ljust(12) + ' '.join(k[:9].rjust(9) for k in keys))
    for a, m in out.items(): print(a[:12].ljust(12) + ' '.join(str(m[k]).rjust(9) for k in keys))
    print('delta', delta_test(books))
    json.dump(out, open(sys.argv[0].replace('lens.py','../metrics.json'), 'w'), indent=1)
