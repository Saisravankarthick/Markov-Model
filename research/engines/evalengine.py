"""Check an author engine once its training is DONE.   Usage: python3 evalengine.py twain [pairs]
Run only while no training runs (one model process at a time).

Writes <author>-eval.json and <author>-blind.json beside this script:
  held-out loss   base model vs engine on the author's held-out texts (read from the training log)
  copying         share of 8-word runs, in the engine's writing, found word for word in its
                  training text; real held-out writing by the author is the yardstick
  style distance  Burrows' Delta (150 commonest words) from the engine's writing to each of the
                  six authors; the untuned base model on the same openings is the control
  blind pairs     openings from held-out texts, each with the real continuation and the engine's
"""
import os, sys, json, re, random, math, time, torch
from collections import Counter
from transformers import AutoModelForCausalLM, AutoTokenizer

torch.set_num_threads(4)
D = os.path.dirname(os.path.abspath(__file__))
C = os.path.join(D, '..', 'corpus', 'clean')
M = os.path.join(D, '..', 'model', 'pleias-350m')
AUTHORS = ['twain', 'tagore', 'wilde', 'poe', 'shakespeare', 'dickens']
author = sys.argv[1]
NPAIRS = int(sys.argv[2]) if len(sys.argv) > 2 else 20
run = os.path.join(D, f'{author}-run')
meta = lambda a: json.load(open(os.path.join(D, f'{a}.pt.json')))
read = lambda a, f: open(os.path.join(C, a, f.replace(' (slice)', '')), encoding='utf-8').read()
WORD = re.compile(r"[a-z]+(?:'[a-z]+)?")
words = lambda t: WORD.findall(t.lower())
tidy = lambda t: re.sub(r'\s+', ' ', t.replace('_', '')).strip()


def held_paragraphs():
    """The author's held-out text, never trained on, as paragraphs."""
    path = os.path.join(D, f'{author}-held.txt')
    if os.path.exists(path):
        parts = open(path, encoding='utf-8').read().split('\n\n=====\n\n')
        texts = [p.split('\n', 1)[1] if '\n' in p else '' for p in parts]
    else:
        texts = [read(author, f) for f in meta(author)['held_files']]
    return [p for t in texts for p in t.split('\n\n')]


SENT_END = re.compile(r'[.!?]["\'’”)]*$')


def take(ws, lo, hi):
    """At least lo words, then on to the end of a sentence, at most hi; None if no sentence ends."""
    for n in range(lo, min(hi, len(ws)) + 1):
        if SENT_END.search(ws[n - 1]):
            return ' '.join(ws[:n])
    return None


def pairs_from_held(n):
    """Openings of 45+ words and real continuations of 110+ words, from narrative prose."""
    paras = held_paragraphs()
    rng = random.Random(7)
    cands = []
    for i, p in enumerate(paras):
        if len(p.split()) < 40 or re.search(r'CHAPTER|\[|^\s*[A-Z\s.,]+$|\*', p):
            continue
        stream = tidy(' '.join(paras[i:i + 6])).split(' ')
        opening = take(stream, 45, 80)
        if not opening:
            continue
        rest = stream[len(opening.split(' ')):]
        real = take(rest, 110, 170)
        if real and not re.search(r'CHAPTER|\[|\*', real):
            cands.append((i, opening, real))
    rng.shuffle(cands)
    chosen, used = [], set()
    for i, o, r in cands:  # spread out: no two pairs from overlapping text
        if any(abs(i - j) < 8 for j in used):
            continue
        used.add(i)
        chosen.append({'opening': o, 'real': r})
        if len(chosen) == n:
            break
    return chosen


def generate(model_dir, openings, target_words):
    tok = AutoTokenizer.from_pretrained(M)
    model = AutoModelForCausalLM.from_pretrained(model_dir, dtype=torch.float32).eval()
    out = []
    for k, (o, tw) in enumerate(zip(openings, target_words)):
        torch.manual_seed(1000 + k)
        text = None
        for attempt in range(4):
            ids = tok(o, return_tensors='pt').input_ids
            with torch.no_grad(), torch.autocast('cpu', dtype=torch.bfloat16):
                g = model.generate(ids, max_new_tokens=int(tw * 1.9) + 40, do_sample=True, temperature=0.8, top_p=0.95, repetition_penalty=1.15, pad_token_id=tok.eos_token_id)
            cont = tidy(tok.decode(g[0, ids.shape[1]:], skip_special_tokens=True))
            text = take(cont.split(' '), max(60, tw - 15), tw + 40)
            if text:
                break
        out.append(text or cont)
        print(f'  {k + 1}/{len(openings)} {len((text or cont).split())} words', flush=True)
    del model
    return out


def shingles(ws, n=8):
    return [hash(' '.join(ws[i:i + n])) for i in range(len(ws) - n + 1)]


def copying(texts, train_set):
    hits = total = longest = 0
    examples = []
    for t in texts:
        ws = words(t)
        sh = shingles(ws)
        total += len(sh)
        flags = [h in train_set for h in sh]
        hits += sum(flags)
        i = 0
        while i < len(flags):  # merge runs of hits into copied stretches
            if flags[i]:
                j = i
                while j + 1 < len(flags) and flags[j + 1]:
                    j += 1
                span = j - i + 8
                longest = max(longest, span)
                if len(examples) < 5:
                    examples.append(' '.join(ws[i:j + 8]))
                i = j + 1
            else:
                i += 1
    return {'rate': round(hits / max(1, total), 4), 'runs_checked': total, 'longest_copied_words': longest, 'examples': examples}


def delta_table(tests):
    """Burrows' Delta from each test text to each author (lower = closer in style)."""
    chunks = {}
    for a in AUTHORS:
        ws = [w for f in meta(a)['train_files'] for w in words(read(a, f))]
        chunks[a] = [ws[i:i + 2000] for i in range(0, len(ws) - 1999, 2000)]
    allc = Counter(w for a in AUTHORS for c in chunks[a] for w in c)
    mfw = [w for w, _ in allc.most_common(150)]
    freq = lambda ws: (lambda c, n: [c[w] / n for w in mfw])(Counter(ws), max(1, len(ws)))
    rows = [freq(c) for a in AUTHORS for c in chunks[a]]
    mean = [sum(r[k] for r in rows) / len(rows) for k in range(len(mfw))]
    sd = [math.sqrt(sum((r[k] - mean[k]) ** 2 for r in rows) / len(rows)) or 1e-9 for k in range(len(mfw))]
    z = lambda f: [(f[k] - mean[k]) / sd[k] for k in range(len(mfw))]
    centroid = {}
    for a in AUTHORS:
        zs = [z(freq(c)) for c in chunks[a]]
        centroid[a] = [sum(v[k] for v in zs) / len(zs) for k in range(len(mfw))]
    out = {}
    for name, text in tests.items():
        zt = z(freq(words(text)))
        d = {a: round(sum(abs(zt[k] - centroid[a][k]) for k in range(len(mfw))) / len(mfw), 3) for a in AUTHORS}
        out[name] = {'words': len(words(text)), 'nearest': min(d, key=d.get), 'delta': dict(sorted(d.items(), key=lambda kv: kv[1]))}
    return out


def held_loss_from_log():
    log = open(os.path.join(run, 'log.txt')).read()
    base = float(re.search(r'start total_steps=\d+ held_loss=([\d.]+)', log).group(1))
    engine = float(re.findall(r'held_loss ([\d.]+)', log)[-1])
    return {'base': base, 'engine': engine, 'base_perplexity': round(math.exp(base), 1), 'engine_perplexity': round(math.exp(engine), 1),
            'perplexity_drop_pct': round(100 * (1 - math.exp(engine - base)), 1)}


def main():
    assert os.path.exists(os.path.join(run, 'DONE')), 'training is not finished'
    t0 = time.time()
    pairs = pairs_from_held(NPAIRS)
    print(f'{len(pairs)} pairs from held-out text', flush=True)
    openings = [p['opening'] for p in pairs]
    target = [len(p['real'].split()) for p in pairs]
    print('engine:', flush=True)
    eng = generate(os.path.join(run, 'ckpt'), openings, target)
    print('base model (control):', flush=True)
    base = generate(M, openings, target)
    for p, e in zip(pairs, eng):
        p['engine'] = e

    train_set = set()
    for f in meta(author)['train_files']:
        train_set.update(shingles(words(read(author, f))))
    result = {
        'author': author,
        'held_loss': held_loss_from_log(),
        'copying': {'engine': copying(eng, train_set), 'base_model': copying(base, train_set), 'real_held_out': copying([p['real'] for p in pairs], train_set)},
        'style_delta': delta_table({'engine': ' '.join(eng), 'base_model': ' '.join(base), 'real_held_out': ' '.join(p['real'] for p in pairs)}),
        'pairs': len(pairs),
        'minutes': round((time.time() - t0) / 60, 1),
    }
    json.dump(result, open(os.path.join(D, f'{author}-eval.json'), 'w'), indent=1)
    json.dump(pairs, open(os.path.join(D, f'{author}-blind.json'), 'w'), indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in result.items() if k != 'copying'}, indent=1))
    print('copying rates:', {k: (v['rate'], v['longest_copied_words']) for k, v in result['copying'].items()})


if __name__ == '__main__':
    main()
