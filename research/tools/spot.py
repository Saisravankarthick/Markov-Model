"""Move spotter prototype: finds playful 'moves' in prose. stdlib only."""
import re, sys, random
from collections import Counter, defaultdict
sys.path.insert(0, __file__.rsplit('/',1)[0]); import lens
W = lens.WORD
STOP = set(lens.FUNC) | {'s','t'}
SENSES = {'sight':'see saw seen look looked glance gleam glow shone shadow light dark bright dim colour color red blue green yellow white black grey golden'.split(),
 'sound':'hear heard listen sound noise loud quiet silence silent whisper whispered roar hum rang ring echo murmur crack thunder'.split(),
 'smell':'smell smelled smelt scent odour odor fragrance perfume reek stink smoke'.split(),
 'touch':'touch touched feel felt rough smooth cold warm hot wet damp soft hard sharp'.split(),
 'taste':'taste tasted sweet bitter sour salt salty honey'.split()}
S2 = {w:k for k,v in SENSES.items() for w in v}
ABS = {'always','never','nothing','everything','every','all','no','nobody','everybody','only'}

def moves(sents):
    out = defaultdict(list); prev = None
    for i, s in enumerate(sents):
        ws = [w.lower() for w in W.findall(s)]; n = len(ws)
        if prev and len(prev) >= 3 and n >= 3 and ws[:2] == prev[:2] and ws[0] not in ('the','a','i','he','she','it'):
            out['Anaphora (same opening, again)'].append(sents[i-1][:90]+' / '+s[:90])
        if ws.count('and') >= 3 and n <= 45 and re.search(r'\band\b[^,;]{1,40}\band\b[^,;]{1,40}\band\b', s):
            out['And-and-and (polysyndeton)'].append(s)
        if re.search(r'(\b\w+\b),\s*(?:the |a )?(\b\w+\b),\s*(?:the |a )?(\b\w+\b),\s*(?:and |the |a )+(\b\w+\b)', s):
            out['List of four or more'].append(s)
        content = [w for w in ws if w not in STOP and len(w) > 2]
        for j in range(len(content)-2):
            a,b,c = content[j:j+3]
            if a[0]==b[0]==c[0] and len({a,b,c})==3 and a[0] not in 'aeiou':
                out['Alliteration'].append(s); break
        sens = {S2[w] for w in ws if w in S2}
        if len(sens) >= 3: out['Three senses in one sentence'].append(s)
        m = re.search(r'\b(\w+) (\w+)\b.{0,40}\b\2 \1\b', s.lower())
        if m and m.group(1) not in STOP and m.group(2) not in STOP:
            out['Mirror (chiasmus)'].append(s)
        if prev and len(prev) >= 30 and 1 <= n <= 4:
            out['Long breath, then a punch'].append(sents[i-1][-60:]+' / '+s)
        if 5 <= n <= 18 and '"' not in s and re.search(r'\b(is|are)\b', s) and ABS & set(ws) and not {'i','me','my','he','she','you'} & set(ws):
            out['Epigram-ish (a sweeping one-liner)'].append(s)
        if s.count('—') + s.count('--') >= 3: out['Dash cascade'].append(s)
        if re.search(r'\b(like|as if|as though)\b', s) and re.search(r'\b(like an?|as if|as though)\b', s):
            out['Simile'].append(s)
        if re.search(r'\b(dear reader|reader,|o best beloved|best beloved)\b', s, re.I):
            out['Talking to the reader'].append(s)
        prev = ws
    return out

if __name__ == '__main__':
    random.seed(4); table = {}; ex = defaultdict(list)
    for p in sys.argv[1:]:
        t = open(p, encoding='utf-8', errors='replace').read()
        a = re.search(r'^Author:\s*(.+)$', t, re.M).group(1).split()[-1]
        ss = lens.sentences(lens.body(t)); mv = moves(ss)
        table[a] = {k: round(1000*len(v)/len(ss),1) for k,v in mv.items()}
        for k,v in mv.items(): ex[k] += [(a, x) for x in random.sample(v, min(2,len(v)))]
    keys = sorted({k for r in table.values() for k in r})
    for k in keys:
        rank = sorted(((r.get(k,0),a) for a,r in table.items()), reverse=True)
        print(f'\n## {k}: per 1000 sentences ->', ', '.join(f'{a} {v}' for v,a in rank[:5]))
        for a,x in random.sample(ex[k], min(4,len(ex[k]))): print(f'   [{a}] {x[:200]}')
