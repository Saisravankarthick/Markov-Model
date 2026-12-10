# Agent 451: how it could find, check and rank sources, and know when to stop

*Your note, with my critical feedback, the maths behind it in plain words, and a proposed order of work. For discussion. Nothing here is built yet.*
*Your directive applies throughout: "What should an intellectual workspace become if we stopped assuming that everyone thinks, learns, researches and creates in the same way?"*

---

## 0. My overall view in six lines

1. **Your pipeline is the right shape.** Regular expressions → entity recognition → sequence labelling → a context model → a decision. That is how serious citation tools are built.
2. **Most of your maths has a proper name and a track record.**
   - Your Bayes idea is *record linkage* (Fellegi & Sunter, 1969).
   - Your weighted ranking is *learning to rank*.
   - Your "know when not to act" is *decision theory with a reject option* (Chow, 1970).
   - We can stand on decades of work instead of inventing.
3. **The biggest correction: don't give Agent 451 "engraved" memory the way ChatGPT has.** Facts and citations must live in an **explicit, inspectable memory** the user can see and edit. Model weights are for language skill and style only, never for facts. Language models that "remember" citations invent them.
4. **Start deterministic and offline.** A citation consistency checker needs no AI at all and is useful on day one.
5. **Probabilities must be calibrated before they drive actions.** "90% sure" has to be right 90% of the time, or the thresholds mean nothing.
6. **The human panel is the final authority,** exactly as you said. Agent 451 never changes a reference without approval.

---

## 1. Split the job into five problems

Your note mixes five different problems. Each needs a different method, so separating them is the most useful step.

| # | Problem | Question it answers | Best-fit method |
|---|---|---|---|
| 1 | **Detect** | "Is this bit of text a citation, a link, a DOI?" | Regular expressions and validators, then a sequence-labelling model |
| 2 | **Parse** | "Which words are the author, the year, the title?" | Sequence labelling (CRF or a small transformer) |
| 3 | **Resolve and verify** | "Which real-world source is this, and does it exist?" | Record linkage (Bayes / Fellegi–Sunter) against your library and open catalogues |
| 4 | **Retrieve and rank** | "What material is relevant to this paragraph?" | BM25 plus embeddings, fused, then reranked |
| 5 | **Decide** | "Recommend, show options, ask, or say nothing found?" | Expected utility with calibrated probabilities |

A sixth piece sits on top: **the panel**, where the human sees the evidence and makes the call.

---

## 2. Detecting citations and links (your §2.1)

You're right that regular expressions alone miss things and over-trigger. They are still the right **first layer**, because some patterns can be checked *exactly*:

| Pattern | Deterministic check |
|---|---|
| **DOI** | Crossref's recommended pattern `10.\d{4,9}/[-._;()/:A-Z0-9]+` (case-insensitive) |
| **ISBN** | The check digit is arithmetic: ISBN-10 uses mod 11, ISBN-13 uses mod 10. A typo is caught with certainty. |
| **URL** | The browser's built-in URL parser follows the official URL standard, so we never hand-roll URL rules |
| **arXiv ID, PubMed ID** | Fixed formats |
| **APA in-text citation** | `(Author, 2020)`, `(Author & Author, 2020, p. 4)`, `Author (2020)`, `(Author et al., 2020a)` |

Where rules break down, a **sequence-labelling model** takes over. It reads a run of words and tags each one: author, year, title, journal, page, or other.

- **CRF** (conditional random field; Lafferty et al., 2001). A classic statistical tagger, small and fast, trainable on a laptop. The open-source parsers AnyStyle and GROBID have used CRFs for exactly this job.
- **Transformer token classifier.** More accurate on messy text, but bigger.

**False positives** like "(see Table 2, 2020 data)" are what the contextual model filters out: it judges whether the span *behaves* like a citation.

**My advice, matching your note:** benchmark existing parsers (GROBID: Apache-2.0; AnyStyle: BSD) on a test set *before* writing our own. Both run on servers, not in a browser, so they serve as **measuring sticks** at first. We build our own small browser model only if the numbers show we need it.

---

## 3. APA as a data structure, not formatting (your §2.2)

Agreed completely. One addition: **don't invent our own record format.** Use **CSL-JSON**, the open standard that Zotero, Mendeley and Pandoc already exchange. It has fields for author, issued date, title, container, publisher, DOI, URL and type. We add Book-only fields alongside:

| Field | Example | Notes |
|---|---|---|
| author | North, D. C. | Stored as family and given names, so any style can be rendered |
| issued | 1990 | |
| title | *Institutions, Institutional Change and Economic Performance* | |
| type | book | |
| publisher | Cambridge University Press | |
| DOI / URL | if available | Validated as in §2 |
| style | APA 7 | One record renders in **any** style: APA, MLA, Chicago, Harvard |
| **verification** | Unverified / Partially verified / Verified / **Conflict** | Your scale, plus "Conflict" for when two sources disagree |
| **evidence** | which fields matched, which catalogue, when checked | So the panel can show *why* |
| **used at** | the pages and paragraphs that cite it | Feeds the index and the "where is this source used" view |

**APA 7 rules a deterministic checker can enforce:**
- "et al." from the first citation for three or more authors;
- "&" inside parentheses but "and" in running text;
- up to 20 authors listed in the reference entry;
- "n.d." when there's no date;
- 2020a / 2020b for the same author and year.

**Legal flags for your check:**
- The ready-made citation style files (the CSL styles repository) are licensed **CC BY-SA 3.0**: free, but they require credit and share-alike.
- The common style engine, **citeproc-js**, is under copyleft licences (CPAL / AGPL, to verify).
- For APA alone, writing our own formatter for the common source types may be cleaner than taking on copyleft. Your call after the legal check.

---

## 4. Resolving and verifying: your Bayes idea, made concrete

Your formula is right:

$$P(S\mid E)=\frac{P(E\mid S)\,P(S)}{P(E)}$$

In practice it works best in **odds form**, where each piece of evidence multiplies the odds by its *likelihood ratio* (how much more often you'd see this clue if the candidate is right than if it's wrong). This is the Fellegi–Sunter record-linkage model, used for decades to match census and medical records.

$$\text{posterior odds} = \text{prior odds} \times \prod_i \frac{P(e_i \mid \text{right source})}{P(e_i \mid \text{wrong source})}$$

### A worked example

The text says *(North, 1990)*. The book's reference list has 30 entries.

| Evidence | If it's the right entry | If it's a wrong entry | Ratio |
|---|---|---|---|
| Prior: 1 of 30 entries | — | — | odds 1 : 29 |
| Surname matches "North" | 0.95 | 0.01 | × 95 |
| Year matches 1990 | 0.90 | 0.05 | × 18 |

Posterior odds = 1/29 × 95 × 18 ≈ **59 : 1**, so the probability is about **0.98**.

If there are two "North 1990" entries, each gets about half. That's the "P(E)" in your formula doing its job: **it spreads belief across competing candidates**, and the result is "ambiguous: ask the human", not a guess.

### Two cautions

- **Clues aren't independent.** If the title matches, the author almost certainly does too, so multiplying both counts the same evidence twice and makes Agent 451 overconfident. The fix is to **learn the weights from labelled examples** with *logistic regression*, which is the same log-odds sum with corrected weights. We start with the hand-built Bayes version, then calibrate it.
- **Your evidence list is good. I'd add three items:**
  - *name-form similarity* (Jaro–Winkler distance copes with "D. C. North" vs "Douglass North");
  - *container match* (same journal);
  - *the user's own past decisions* (an accepted match raises the prior for that source).

That last item is how Agent 451 **learns from you without retraining**. Each accept or reject updates a simple count (a Beta–Bernoulli model), so its priors become yours.

### Where verification data comes from

| Source | What it holds | Licence | Needs internet? |
|---|---|---|---|
| **Your book's own reference list** | What you cited | Yours | No |
| **Your Book library** (across books) | Every source you've ever used | Yours | No |
| **Crossref** | 150M+ DOIs with metadata | Metadata essentially free to reuse (CC0) | Yes, opt-in |
| **OpenAlex** | Works, authors, citations between works | CC0 | Yes, opt-in |

Online checks would send only the citation text (author, year, title), never the user's writing or identity. They'd be off until the user switches them on (rule R2: invited, not uninvited).

---

## 5. Retrieval and ranking: "find material relevant to this paragraph"

Your ranking function:

$$R(d,q)=w_1L+w_2S+w_3C+w_4A$$

The shape is right, but **hand-picked weights are the weak spot.** Two reasons:

1. **The scores are on different scales.** BM25 scores can be 0 to 30; embedding similarity is −1 to 1. Adding them with fixed weights lets one swamp the others.
2. **Weights chosen by feel can't be defended.** They should be fitted to examples where we know the right answer.

### What I'd use instead

| Step | Method | What it adds |
|---|---|---|
| Lexical | **BM25** (Robertson et al.) | Exact terms: "capital deepening" finds "capital deepening" |
| Semantic | **Sentence embeddings** | Meaning: "technological innovation and labour productivity" finds "automation", "productivity growth", "human capital" |
| Fuse | **Reciprocal Rank Fusion** (Cormack et al., 2009): score = Σ 1/(60 + rank) | Combines the two lists by *rank*, so there's no scale problem and no weights to guess. Simple and robust. |
| Context | Boost passages from the current chapter or its sources (your **C**) | A tie-breaker, not a dominant term |
| Diversity | **MMR**, Maximal Marginal Relevance (Carbonell & Goldstein, 1998) | Stops the top 10 being ten copies of the same idea. Gives breadth: automation *and* displacement *and* human capital. |
| Rerank (later) | A small cross-encoder, or learned weights (learning to rank) | Once we have labelled examples |

Your example is exactly why embeddings matter: a keyword search misses most of those six topics.

**It works offline:**
- BM25 is plain arithmetic.
- A small embedding model runs in the browser: about 25 MB, the size of a few cover pictures, downloaded on demand like them.
- The vectors are stored in the book's own database.

**Your "stochastic" (random) idea, sharpened.** The ranking itself should be **repeatable**: the same question gives the same order, which builds trust. The randomness belongs in two other places:
- in **training**: stochastic gradient descent, plus deliberately "noised" training data (typos, missing fields, odd orders) so the model copes with messy real citations;
- in the **author engines'** creative sampling (temperature, top-p).

---

## 6. Decision theory: knowing when not to act (your "essential safeguard")

You marked this as beyond your study so far. Here it is from the ground up, because it is the most important part.

### The idea

For each possible action, ask: **"If I do this and I'm right, how good is it? If I'm wrong, how bad?"** Then weigh by how likely right or wrong is. Pick the action with the best average. That is exactly your formula:

$$a^*=\arg\max_a \; \mathbb{E}[U(a,\theta)\mid E]$$

### Turning it into a threshold

Suppose acting gives a benefit **G** when right and a loss **L** when wrong, and asking the user costs a little effort **c**. Act only if

$$p\,G-(1-p)\,L > -c \quad\Longleftrightarrow\quad p > \frac{L-c}{G+L}$$

| Action | Right (G) | Wrong (L) | Ask cost (c) | **Act only if p >** |
|---|---|---|---|---|
| Show as a *suggestion* (user clicks to accept) | 1 | 1 | 0.2 | **0.40** |
| Mark as *recommended* | 1 | 5 | 0.2 | **0.80** |
| Insert a citation automatically | 1 | 20 | 0.2 | **0.94** |
| Change an existing reference | 1 | 50 | 0.2 | **0.98**, and **always ask anyway** |

This gives your rule a number: **the costlier the mistake, the surer Agent 451 must be.** A wrong citation in someone's academic work is far costlier than asking. (In 2023 US lawyers were sanctioned for filing a brief with citations ChatGPT had invented: *Mata v. Avianca*.)

### The four outcomes you listed

| Calibrated situation | What Agent 451 does |
|---|---|
| One candidate, p ≥ 0.95, verified identifier (DOI/ISBN) | **"Recommended"**, still one click to accept |
| Best candidate 0.6–0.95, or two close candidates | **"Possible matches"**: 2–5 options with evidence |
| Everything below 0.6 | **"Unclear, please check"**, showing what's missing |
| Nothing credible | **"No credible source found."** It says so plainly and never invents one |

The band edges above are starting guesses. The real ones come from calibration data.

### Calibration: the step most projects skip

Models are often **overconfident**; modern neural networks especially so (Guo et al., 2017). Before any threshold is used we measure it on a labelled test set:

- **Reliability check:** of all the times Agent 451 said "90%", was it right about 90% of the time?
- If not, correct it with **temperature scaling** or **isotonic regression** (simple remappings of the scores).
- We report the gap as **ECE** (expected calibration error). The thresholds are only trustworthy once ECE is small.

### Deterministic or probabilistic?

You wrote "ultimately a deterministic system". I'd aim for **reproducible and auditable**: the same inputs and the same model version always give the same outputs, with fixed settings and pinned models, and every decision is logged with its evidence. The world is uncertain (two authors called Smith published in 2020), so the honest output is a **probability plus a reason**, followed by a fixed rule about what to do with it.

---

## 7. Memory: the one place I disagree

You wrote of "an overall engraved memory just like trained LLMs such as ChatGPT and you (Claude)". I'd steer away from that for facts and citations.

- **Memory stored in a model's weights can't be inspected or corrected,** and it can't be updated without retraining.
- **It produces confident inventions:** plausible but nonexistent references are a well-documented failure of language models.
- Assistants like me also **look things up** when accuracy matters. Retrieval is what keeps facts honest.

### Proposed memory layers for Agent 451

| Layer | What it holds | Where | Can the user see and edit it? |
|---|---|---|---|
| **Working** | The selected text, current chapter, recent actions | In memory | Yes, shown in the panel |
| **Book** | Text chunks with BM25 and embedding indexes, citation records, people, concepts, the concept graph, a log of accepted and rejected decisions | The book's own database (local) | **Yes** |
| **Library** | All sources across all your books, your past decisions | Local database | **Yes** |
| **Learned (weights)** | Language skill (the embedding model, the parsers) and **style** (the author engines). **Never facts.** | Model files | No: fixed, versioned, credited |

This keeps the parts that must be *true* inspectable, and leaves the parts that only need to be *skilful* to learned weights.

---

## 8. The "grapevine", compartments and visual maps

Your economist instinct fits a classic design: **division of labour, plus a shared case file.**

- **Specialists (compartments):** detector, parser, resolver, retriever, link inspector, decider. Each does one job with a clear contract, so each can be tested and swapped on its own.
- **The grapevine is a "blackboard".** Each citation gets one *case file*. Every specialist posts its evidence there ("parser: author = North; resolver: matches entry 12, p = 0.98, DOI verified"). The decider reads the file. **The panel shows the same file to you.** That is the transparency.
- **Not many chattering agents.** Systems where AI agents converse freely are hard to test and drift. A pipeline with a shared file is predictable.

### Visuals for the user (and for Agent 451's own organisation)

| View | What it shows |
|---|---|
| **Concept map** | Ideas as nodes, linked when they appear together or one supports another (your "conceptual relationship diagram") |
| **Source family tree** | Who cites whom, from OpenAlex's citation data: the lineage of an idea |
| **Timeline** | Sources in chronological order (your "chronological order" request), useful for literature reviews |
| **Where-used heat strip** | A thin bar beside the book showing which pages lean on which source |

These come from the same book memory (§7). The graph helps both you and the ranking: a source central to your concept map is a better candidate.

---

## 9. The link and source inspector, and the preview panel

| Your goal | What's possible | Honest limit |
|---|---|---|
| Categorise links | Yes: by type (DOI, journal, preprint, government, university, encyclopedia, news, blog), date and identifiers | Domain type is a *signal* of quality, not proof |
| Chronological order | Yes: from publication dates in the metadata | Many web pages carry no reliable date |
| Relevance | Yes: embedding similarity between the link's metadata and your paragraph | Needs the page's title and abstract, ideally via Crossref/OpenAlex |
| **Plagiarism** | **Local** check: compare your text with sources *you've added* (fingerprints using "winnowing", Schleimer et al., 2003) and flag long overlaps without quotation marks or a citation | **Not** a web-wide check: that needs a huge index, which is a paid service like Turnitin |
| **Preview inside Book** (like opening a link from Claude) | A side panel that shows the page, with a refresh button and an address box | **Many sites refuse to be shown inside other apps** (a security header). Book also has no server, so it can't read arbitrary sites. For those, the panel shows the metadata plus "open in new tab". DOI and OpenAlex lookups do work directly. |

---

## 10. The human panel: "Source Desk" (working name)

Your plan is exactly right: this is not a substitute for human checking.

- A **list of every citation** with a status chip: ✔ Verified · ◐ Partial · ○ Unverified · ⚠ Conflict · ✖ Missing reference.
- **Tap one** to see its case file: the evidence, the alternatives, the preview, and buttons for *Accept · Choose another · Edit · Ignore*.
- **Filters:** "show only problems", "this chapter", "unverified".
- **Nothing changes in your text** until you accept (rule R3: every change is visible, selectable and reversible).
- **Undo** for every Agent action, even after accepting.

---

## 11. Training Agent 451: data first

Models are only as good as their examples, so the first build is a **test set**, not a model.

1. **Synthetic, perfectly labelled examples.** Take real metadata records (Crossref/OpenAlex, CC0) and render them through APA, MLA and Chicago. Every token's label is then known. Add deliberate noise: typos, missing years, swapped order, broken DOIs.
2. **Real examples.** Reference lists from openly licensed papers (PubMed Central's open-access set and arXiv; both sites are already on this project's allowed list). Use only CC-licensed papers, with credit.
3. **Hard negatives.** Things that look like citations but aren't: "(Figure 3, 2020)" or "(n = 2020)".
4. **The Book-lab agents** write test books full of good, broken and missing citations, which gives an end-to-end test of the whole pipeline.
5. **Your corrections in the panel** become new examples. They stay local and are used only with your permission.

**How we'll measure each stage:**

| Stage | Measure |
|---|---|
| Detection, parsing | precision, recall, F1 per field |
| Resolution | accuracy, plus **calibration error** |
| Retrieval | nDCG@10, Recall@20, MRR (standard ranking scores) |
| Decisions | the utility table in §6: total benefit minus harm on the test set |

---

## 12. The mathematical models: one list

### For Agent 451

| Area | Models |
|---|---|
| Pattern detection | Regular expressions and finite automata; checksum validation (ISBN) |
| Tagging | Conditional random fields; transformer token classification |
| Matching | Fellegi–Sunter / Bayesian record linkage; Jaro–Winkler and edit-distance similarity; logistic regression |
| Retrieval | BM25; vector embeddings with cosine similarity; reciprocal rank fusion; MMR; learning to rank (later) |
| Graphs | Concept and citation graphs; centrality measures (with care: popular ≠ correct) |
| Plagiarism (local) | Shingling and winnowing fingerprints; Jaccard similarity |
| Uncertainty | Calibration (temperature scaling, isotonic); Beta–Bernoulli updating from your feedback |
| Decisions | Expected utility; Chow's reject option; cost-sensitive thresholds |
| Training | Stochastic gradient descent / AdamW; data augmentation |

### For the author engines (Twain is training now)

| Area | Models |
|---|---|
| Learning a style | Causal language modelling (next-word prediction, cross-entropy loss), full fine-tuning with AdamW and a cosine learning-rate schedule |
| Writing | Sampling with temperature, top-p and a repetition penalty: the controlled randomness that makes writing fresh |
| Checking | Perplexity on held-out works; stylometric distance (Burrows' Delta, rhythm, sense words); an 8-word copy-rate check against the training books; **your blind test** |
| Blind-test statistics | A binomial test. In 20 trials, telling real from engine 15 or more times would be convincing (p ≈ 0.02); about 10 of 20 means you can't tell. Ten trials are too few to decide either way. |
| What to avoid | Training an engine on its own output, which degrades it ("model collapse") |

---

## 13. Your interface points: my view

| Your idea | My view |
|---|---|
| **"Shaders" for distorted vision** | Strongly agree, and it fits the directive exactly. I'd call it **Reading comfort** ("shaders" is a graphics-programming word). Contents: page tint overlays (warm, sepia, grey, custom), **high contrast**, **dark pages with light ink** (pictures not inverted), glare reduction, letter and line spacing, a reduced-motion option, and **readable fonts**: *Atkinson Hyperlegible* (made for low vision) and *OpenDyslexic*, both free under the SIL Open Font License. Honest note: studies haven't shown dyslexia fonts speed up reading, but comfort is personal, which is your directive's point, so we offer them as choices. |
| **Space between pages** | Yes: a "page gap" slider, 0 to about 32 px, remembered per device. |
| **Templates** | Yes. Like Word: **"Start from a template"** gallery on the left of the start page, **"Search templates"** on the right. Templates grouped by kind of book (below). Book's New-book samples become the first templates. |
| **Paper colours** | Default **white**; add **black** (with light ink and lines), **papyrus**, ivory, sepia and grey in Design. Ruled lines and margins recolour automatically so they stay visible. |
| **Recent / Starred / Shared with me** | Recent and Starred: yes. **"Shared with me" needs accounts and a server, and Book has neither** (everything is private and on your device). Until sharing exists I'd show **"Imported"** instead: books opened from a backup file someone sent you. |
| **Columns** | *Kind* (Journal, Logbook, Academic, Research, Scrapbook, **Blurtbook**), *Created* (DD/MM/YYYY by default, changeable), *Owner* (you, until sharing exists). I'd add *Last opened* and *Words*. All sortable and filterable, with a list/grid toggle, because people sort differently. **What do you mean by "Executions"?** |
| **Kinds of book doing more than labelling** | Each kind could switch on suitable tools by default: the Source Desk on for Academic and Research, the timeline for Logbooks, a timer and "check against notes" for Blurtbooks, free placement for Scrapbooks. Different thinkers, different defaults. |

---

## 14. Proposed order of work

| Phase | What | AI needed? | Works offline? |
|---|---|---|---|
| **1** | Citation record (CSL-JSON plus verification fields); APA 7 formatter; **offline consistency checker** (every in-text citation has a reference entry and vice versa, years agree, APA rules); the **Source Desk** panel | None: deterministic | Yes |
| **2** | Detection and parsing: rules and validators first; benchmark GROBID/AnyStyle; train a small browser model only if needed | Small | Yes |
| **3** | In-book retrieval, "find related material": BM25 + embeddings + fusion + MMR | Small model (~25 MB) | Yes |
| **4** | Online verification (opt-in): Crossref/OpenAlex, Bayes matching, calibration, decision thresholds | Statistics | Online |
| **5** | Concept map, source family tree, timeline | Graphs | Mostly |
| **6** | Link inspector and local plagiarism check | Statistics | Mostly |
| Alongside | The author engines (Twain is training); Reading comfort, templates and the history view | — | — |

**Status, 10 Dec 2026:** phase 1 is built in the app (`src/agent451/`, the Source Desk, the References tab), together with the rule-based half of phase 2 (DOI, ISBN and URL validators, the in-text citation detector, the reference parser) and the core of phase 4 (opt-in Crossref and OpenAlex checks, Fellegi–Sunter matching, the decision thresholds above). Still open: **calibration** (the confidence numbers are reasoned starting values; they need a few hundred labelled real citations, which the Source Desk's yes/no answers can supply), GROBID/AnyStyle benchmarking, and phases 3, 5 and 6. It is committed but **not deployed**: deploying waits for your go-ahead.

After that comes the study you queued: Scrivener, Ulysses, Obsidian, Zotero, Overleaf, Linear, Affinity Publisher and Figma. It covers their AI and retrieval features, interface organisation, Markdown handling, user complaints, and comfort and time-saving.

## 15. Questions for you

1. **"Executions" column:** what should it show?
2. **Online checks:** are opt-in Crossref/OpenAlex lookups acceptable? They send only the citation text (author, year, title), nothing personal.
3. **Phase 1 first?** The deterministic checker and the Source Desk before any machine learning?
4. **"Shared with me":** defer until we decide on accounts, and show "Imported" for now?
5. **Licences to check on your side:** CSL styles (CC BY-SA), citeproc-js (CPAL/AGPL), and the licence of any embedding or entity-recognition model's *training data*, as we did for Pleias.
