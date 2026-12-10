"""Build the blind-test page for an author engine.
Usage: python3 blindpage.py <author>-blind.json out.html "Mark Twain"
Each trial: an opening from a held-out book, then the real continuation and the engine's, in an
order fixed by a seeded coin toss. Nothing on the page says which is which until the end."""
import json, random, sys

src, out, name = sys.argv[1], sys.argv[2], sys.argv[3]
pairs = json.load(open(src, encoding='utf-8'))
rng = random.Random(451)
trials = []
for p in pairs:
    real_first = rng.random() < 0.5
    trials.append({'opening': p['opening'], 'a': p['real'] if real_first else p['engine'], 'b': p['engine'] if real_first else p['real'], 'real': 'A' if real_first else 'B'})
data = json.dumps(trials, ensure_ascii=False).replace('</', '<\\/')
short = name.split()[-1]
key = f'blind-{short.lower()}-v1'

html = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__SHORT__ blind test</title>
<meta name="claude:search" content="A blind reading test in __N__ trials. Each trial shows the opening of a passage from a __NAME__ book and two continuations: one is the author's own, the other was written by a small language model trained on the author's public-domain books. The reader picks the one they think the author wrote and sees the score and the answers at the end. Set like a printed page, with a sounding line for progress.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&family=Libre+Franklin:wght@400;500;600&display=swap" rel="stylesheet">
<style>
/* VOICE: quiet and fair: a reading test, not a game.
   IDEA: a page of a nineteenth-century American book; progress is a leadsman's sounding line.
   PICTURE: the trial itself: the opening, then two printed columns, A and B.
   COLOUR and TYPE: white paper, black ink, river blue for choosing; Libre Caslon Text, Libre Franklin.
   LAYOUT: modest title, sounding line, trial; the columns stack under 720px. */
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#121417);--ink:light-dark(#151515,#ebeae6);--muted:light-dark(#5d6168,#a5a9af);--rule:light-dark(#dcdde0,#2d3137);--river:light-dark(#1d4f7a,#8fc2ec);--riverbg:light-dark(#edf3f9,#17273a);--good:light-dark(#1d6a39,#86d6a0);--bad:light-dark(#9a2b1e,#f2a092)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Libre Franklin",system-ui,sans-serif;overflow-x:clip}
.wrap{max-width:1080px;margin:0 auto;padding:clamp(20px,4vw,48px) max(4vw,16px) 64px}
h1{font:700 clamp(30px,4.4vw,42px)/1.05 "Libre Caslon Text",Georgia,serif;margin:0 0 10px;text-wrap:balance}
.lead{color:var(--muted);max-width:68ch;margin:0 0 22px}
.sound{display:flex;align-items:center;gap:0;margin:0 0 6px;height:30px;position:relative}
.sound::before{content:"";position:absolute;left:0;right:0;top:50%;border-top:1px solid var(--rule)}
.mark{flex:1;display:flex;justify-content:center;position:relative}
.mark i{display:block;width:11px;height:11px;border-radius:50%;border:1.5px solid var(--muted);background:var(--bg);transition:transform .2s}
.mark.done i{background:var(--river);border-color:var(--river)}
.mark.here i{transform:scale(1.45);border-color:var(--river)}
.meta{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;color:var(--muted);font-size:14px;margin-bottom:22px}
.opening{font:italic 19px/1.6 "Libre Caslon Text",Georgia,serif;margin:0 0 6px;max-width:72ch}
.cue{font-size:13px;color:var(--muted);margin:0 0 18px}
.cols{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(16px,3vw,36px)}
.col{border-top:2px solid var(--ink);padding-top:12px;display:flex;flex-direction:column}
.col h2{font:600 14px/1.2 "Libre Franklin",sans-serif;margin:0 0 8px;color:var(--muted)}
.col p{font:19px/1.62 "Libre Caslon Text",Georgia,serif;margin:0 0 18px;flex:1;hyphens:auto}
button{font:500 16px "Libre Franklin",sans-serif;min-height:44px;padding:10px 18px;border-radius:6px;border:1.5px solid var(--river);background:var(--bg);color:var(--river);cursor:pointer}
button:hover{background:var(--riverbg)}
button:focus-visible,textarea:focus-visible{outline:3px solid var(--river);outline-offset:2px}
button.pick.on{background:var(--river);color:var(--bg)}
button.quiet{border-color:var(--rule);color:var(--ink)}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-top:22px}
.small{font-size:13px;color:var(--muted)}
.score{font:700 clamp(44px,8vw,72px)/1 "Libre Caslon Text",Georgia,serif;margin:6px 0 8px}
.verdict{max-width:68ch;font-size:17px}
.res{list-style:none;padding:0;margin:22px 0;border-top:1px solid var(--rule)}
.res li{border-bottom:1px solid var(--rule);padding:10px 0}
.res summary{cursor:pointer;display:flex;gap:12px;align-items:baseline;flex-wrap:wrap}
.ok{color:var(--good);font-weight:600}.no{color:var(--bad);font-weight:600}
.res .cols{margin:12px 0 6px}.res .col p{font-size:16.5px}
.tag{font:600 12.5px "Libre Franklin",sans-serif;color:var(--muted)}
textarea{width:100%;min-height:84px;font:16px/1.5 "Libre Franklin",sans-serif;padding:10px;border:1px solid var(--rule);border-radius:6px;background:var(--bg);color:var(--ink)}
[hidden]{display:none!important}
@media(max-width:720px){.cols{grid-template-columns:minmax(0,1fr)}.mark i{width:8px;height:8px}.opening,.col p{font-size:17.5px}}
@media(prefers-reduced-motion:reduce){.mark i{transition:none}}
</style>
</head>
<body>
<div class="wrap">
  <h1>Is this __NAME__?</h1>
  <p class="lead">Each trial opens with a passage from a __SHORT__ book the engine never saw, then gives two ways it could go on. One is __SHORT__&rsquo;s own words; the other was written by the engine. Choose the one you think __SHORT__ wrote. You see your score and every answer at the end.</p>
  <div class="sound" id="sound" aria-hidden="true"></div>
  <div class="meta"><span id="num"></span><span>Keys: A or B to choose, &larr; to go back</span></div>

  <section id="trial">
    <p class="opening" id="opening"></p>
    <p class="cue">&hellip; and then:</p>
    <div class="cols">
      <div class="col"><h2>A</h2><p id="ta"></p><button class="pick" id="pa">__SHORT__ wrote A</button></div>
      <div class="col"><h2>B</h2><p id="tb"></p><button class="pick" id="pb">__SHORT__ wrote B</button></div>
    </div>
    <div class="row"><button class="quiet" id="back">&larr; Previous trial</button><span class="small">Both endings stop at the end of a sentence, at about the same length. Line breaks and italics marks are removed from both.</span></div>
  </section>

  <section id="done" hidden>
    <p class="small">Your score</p>
    <p class="score" id="score"></p>
    <p class="verdict" id="verdict"></p>
    <ul class="res" id="res"></ul>
    <p><label for="note"><b>What gave it away?</b> <span class="small">(optional, goes into the copied results)</span></label></p>
    <textarea id="note" placeholder="For example: the engine&rsquo;s dialogue sounded flat, or it drifted from the scene."></textarea>
    <div class="row"><button id="copy">Copy results</button><span class="small" id="copied" role="status"></span><button class="quiet" id="again">Start again</button></div>
    <pre id="out" class="small" hidden style="white-space:pre-wrap;border:1px solid var(--rule);border-radius:6px;padding:10px"></pre>
  </section>
</div>
<script type="application/json" id="data">__DATA__</script>
<script>
{
const T = JSON.parse(document.getElementById('data').textContent);
const KEY = '__KEY__';
const $ = (id) => document.getElementById(id);
let st = { answers: T.map(() => null), at: 0, note: '' };
try { const s = JSON.parse(localStorage.getItem(KEY) || 'null'); if (s && Array.isArray(s.answers) && s.answers.length === T.length) st = s; } catch (e) {}
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} };
const marks = T.map((_, i) => { const m = document.createElement('span'); m.className = 'mark'; m.append(document.createElement('i')); $('sound').append(m); return m; });
const correct = () => T.reduce((n, t, i) => n + (st.answers[i] === t.real ? 1 : 0), 0);
function tail(k, n) { let p = 0, c = 1; for (let i = 0; i <= n; i++) { if (i >= k) p += c; c = c * (n - i) / (i + 1); } return p / 2 ** n; }
const pct = (x) => (x < 0.001 ? '<0.1' : x < 0.1 ? (100 * x).toFixed(1) : Math.round(100 * x)) + '%';
function render() {
  marks.forEach((m, i) => { m.classList.toggle('done', st.answers[i] !== null); m.classList.toggle('here', i === st.at && st.at < T.length); });
  const finished = st.at >= T.length;
  $('trial').hidden = finished; $('done').hidden = !finished;
  if (!finished) {
    const t = T[st.at];
    $('num').textContent = 'Trial ' + (st.at + 1) + ' of ' + T.length;
    $('opening').textContent = t.opening; $('ta').textContent = t.a; $('tb').textContent = t.b;
    $('pa').classList.toggle('on', st.answers[st.at] === 'A'); $('pb').classList.toggle('on', st.answers[st.at] === 'B');
    $('back').disabled = st.at === 0;
    return;
  }
  const k = correct(), n = T.length, up = tail(k, n), down = 1 - tail(k + 1, n);
  $('num').textContent = 'All ' + n + ' trials answered';
  $('score').textContent = k + ' of ' + n;
  $('verdict').textContent = up < 0.05
    ? 'You can tell them apart. Guessing gets ' + k + ' or more right only ' + pct(up) + ' of the time.'
    : down < 0.05
      ? 'You chose the engine as __SHORT__ more often than guessing would (' + k + ' or fewer right happens ' + pct(down) + ' of the time by chance).'
      : 'That is within what guessing gives: ' + k + ' or more right happens ' + pct(up) + ' of the time by chance. In these passages the engine passed for __SHORT__.';
  const res = $('res'); res.replaceChildren();
  T.forEach((t, i) => {
    const li = document.createElement('li'), d = document.createElement('details'), s = document.createElement('summary');
    const ok = st.answers[i] === t.real, mark = document.createElement('span'), lbl = document.createElement('span');
    mark.className = ok ? 'ok' : 'no'; mark.textContent = ok ? 'Right' : 'Wrong';
    lbl.textContent = (i + 1) + '. ' + t.opening.split(' ').slice(0, 9).join(' ') + ' …  __SHORT__ wrote ' + t.real + '; you chose ' + st.answers[i] + '.';
    s.append(mark, lbl); d.append(s);
    const cols = document.createElement('div'); cols.className = 'cols';
    for (const side of ['A', 'B']) {
      const c = document.createElement('div'), h = document.createElement('p'), p = document.createElement('p');
      c.className = 'col'; h.className = 'tag'; h.textContent = side + ': ' + (side === t.real ? '__SHORT__' : 'the engine');
      p.textContent = side === 'A' ? t.a : t.b; c.append(h, p); cols.append(c);
    }
    d.append(cols); li.append(d); res.append(li);
  });
  $('note').value = st.note || '';
}
function choose(side) {
  if (st.at >= T.length) return;
  st.answers[st.at] = side;
  st.at = st.answers.findIndex((a, i) => a === null && i > st.at);
  if (st.at < 0) st.at = st.answers.indexOf(null);
  if (st.at < 0) st.at = T.length;
  save(); render();
}
$('pa').addEventListener('click', () => choose('A'));
$('pb').addEventListener('click', () => choose('B'));
$('back').addEventListener('click', () => { if (st.at > 0) { st.at--; save(); render(); } });
$('note').addEventListener('input', (e) => { st.note = e.target.value; save(); });
$('copy').addEventListener('click', async () => {
  const k = correct(), n = T.length;
  const text = '__SHORT__ blind test: ' + k + '/' + n + ' right (guessing gets ' + k + ' or more ' + pct(tail(k, n)) + ' of the time).\n'
    + 'Picks: ' + T.map((t, i) => (i + 1) + st.answers[i] + (st.answers[i] === t.real ? '+' : '-')).join(' ') + '\n'
    + (st.note.trim() ? 'Note: ' + st.note.trim() : '');
  try { await navigator.clipboard.writeText(text); $('copied').textContent = 'Copied. Paste it into the chat.'; }
  catch (e) { $('out').hidden = false; $('out').textContent = text; getSelection().selectAllChildren($('out')); $('copied').textContent = 'Copying is blocked here: the results are selected below; copy them with Ctrl+C (Mac: \u2318C).'; }
});
let armed = false;
$('again').addEventListener('click', () => {
  if (!armed) { armed = true; $('again').textContent = 'Click again to clear every answer'; return; }
  st = { answers: T.map(() => null), at: 0, note: '' }; armed = false; $('again').textContent = 'Start again'; save(); render();
});
document.addEventListener('keydown', (e) => {
  if (e.target.closest && e.target.closest('textarea, input')) return;
  const k = e.key.toLowerCase();
  if (k === 'a' || k === '1') choose('A');
  else if (k === 'b' || k === '2') choose('B');
  else if (k === 'arrowleft' && st.at > 0) { st.at--; save(); render(); }
});
render();
}
</script>
</body>
</html>
'''
html = (html.replace('__DATA__', data).replace('__KEY__', key).replace('__NAME__', name).replace('__SHORT__', short)
        .replace('__N__', str(len(trials))))
open(out, 'w', encoding='utf-8').write(html)
print(f'{len(trials)} trials -> {out}; real is A in {sum(t["real"] == "A" for t in trials)}')
