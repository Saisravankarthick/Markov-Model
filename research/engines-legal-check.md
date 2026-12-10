# Writing engines: model choice, source check, and credits

*For your legal review. Nothing has been downloaded or trained yet. I've only read licences and terms.*
*Checked 10 Dec 2026. Licences and terms can change, so re-check on the day we download.*

---

## 1. The model I propose: Pleias-350m

**Pleias-350m** (published as "Pleias-pico-350m-Preview") by Pleias, a French company. Model page: <https://huggingface.co/PleIAs/Pleias-350m-Preview>

| Check | What the model page says (read directly) |
|---|---|
| **Licence** | **Apache-2.0** |
| **Training data** | Common Corpus only. "has only been trained on open data out of copyright (public domain) or under a permissible license" |
| **EU law** | "in compliance with the European AI Act" (their own claim, not a certification) |
| **Web scraping** | "we exclusively use vetted sources, deliberately excluding CommonCrawl" (CommonCrawl is a huge scrape of the open web) |
| **English** | Yes, among 8 European languages |
| **Size** | 353 million parameters; "can run on CPU without any compression loss" |
| **Creative writing** | "able to support a range of creative writing tasks". Its own example continues *"To be, or not to be"* in 1600s spelling. |
| **Fine-tuning** | Supports full fine-tuning; for a model this small it does *not* recommend LoRA (a cheaper partial method) |
| **Status** | "early preview"; last updated Feb 2025 |

The training dataset, **Common Corpus** (<https://huggingface.co/datasets/PleIAs/common_corpus>), says:
- "All data in Common Corpus are either uncopyrighted or freely licensed and may be used for both commercial and non-commercial purposes."
- Each document is tagged with its licence.
- Its largest part is "public domain books, newspapers… Wikisource and Gutenberg".

### Why this one

Your question is a legal one, so the deciding factor is **what the model learned from before we touch it**.
- Most free models learned from scraped web pages, which can include copyrighted books and articles.
- Pleias was built only from public-domain and openly licensed text. Training it further on our six public-domain authors keeps the whole chain clean from start to finish.
- It is also small enough to train on this machine's 4 cores and 15 GB of memory, and to run inside a browser.

### What Apache-2.0 asks of us

Apache-2.0 is a *permissive* open-source licence:
- We may use, change and give away the model, including commercially.
- We do **not** have to publish our own code.

If we ship the model, or our Twain version of it, inside Book we must:
1. include a copy of the Apache-2.0 licence;
2. keep any copyright or NOTICE text that comes with it;
3. state that we changed it ("fine-tuned from Pleias-350m on works of Mark Twain");
4. not use Pleias's name to endorse Book.

### The alternatives, and why they come second

| Model | Licence | Training data | Verdict |
|---|---|---|---|
| **Pleias-350m** | Apache-2.0 | Public domain and openly licensed only | **Recommended** |
| Pleias-1.2b | Apache-2.0 | Same | Same legal footing; better writing, but about 3× heavier. Too big for phones. |
| SmolLM2-135M / 360M (Hugging Face) | Apache-2.0 | FineWeb-Edu, DCLM, The Stack: filtered web pages and code | Lighter and very popular, but trained on web pages. **Fallback only.** |
| Comma v0.1 (Common Pile) | Apache-2.0 | Openly licensed text only | Clean, but 7 billion parameters: far too big for a browser. Its own page also warns that "license laundering and inaccurate metadata" mean clean data "cannot" be guaranteed. |
| Llama 3.2, Gemma | Custom licences with use restrictions | Undisclosed web data | **Not considered.** Not open source by the usual definition. |
| Pythia and others trained on "The Pile" | Apache-2.0 | Included *Books3*, a collection of pirated books | **Avoid** |

### Risks for your legal check

- **"Preview" status.** It could be updated or replaced. We'd pin the exact version we download.
- **Openly licensed ≠ no conditions.** Some of Common Corpus is under Creative Commons licences, some of which require credit or share-alike (passing the same licence on). Pleias says the corpus may be used commercially; whether those conditions carry through to a model trained on it is legally unsettled worldwide.
- **"Unable to output copyrighted content"** is Pleias's claim. It is plausible, since it never saw copyrighted text, but it hasn't been independently tested.

---

## 2. Background and legal check on the sources

### Project Gutenberg

Read directly from its policy pages:
[robot access](https://www.gutenberg.org/policy/robot_access.html), [terms of use](https://www.gutenberg.org/policy/terms_of_use.html), [licence](https://www.gutenberg.org/policy/license.html), [permissions](https://www.gutenberg.org/policy/permission.html), [mirroring](https://www.gutenberg.org/help/mirroring.html).

| Question | Answer, from the pages |
|---|---|
| **Is AI training mentioned?** | **No.** None of the pages mention AI, machine learning or training. The licence says public-domain eBooks may be used "for nearly any purpose such as creation of derivative works, reports, performances and research", and "you may do practically ANYTHING in the United States with eBooks not restricted by U.S. copyright law." |
| **Stripping the header and footer** | "If you strip the Project Gutenberg license and all references to Project Gutenberg from the text, you are left with a text unrestricted by U.S. intellectual property law." |
| **Can we credit them?** | **Yes.** "No permission is needed to credit Project Gutenberg as the source of something you use. This applies even for commercial use." Also: "It is always OK to cite Project Gutenberg as the publication source." Mentions "in acknowledgements sections, reference sections or colophons" are *not* trademark use. ("Colophon" is the publishing note at the back of a book.) |
| **What *is* trademark use?** | Using "Project Gutenberg" "in the title of a book, in promotional materials, on the cover or descriptions". Charging money for books that still carry their name requires royalties (20% of gross profits). |
| **Outside the US** | "Non-US persons are advised to check copyright laws of their country" and "The Foundation makes no representations concerning the copyright status of any work in any country outside the United States." |
| **How to download** | The website is "intended for human users only". For many books they say "download them from one of our mirrors, not from the main site" ("many" is defined as about 100 a day or more). Recommended methods: an rsync mirror, or their harvest address with a 2-second wait. |

**Correction on my side.** Earlier this week I fetched 12 books directly from www.gutenberg.org with a script: one every 5 seconds, honestly labelled, well under 100 in a day. That is below their "many books" line, but their robot page asks for automated downloads to come from a mirror. For the real training set I'll follow their instructions exactly: an official mirror, slowly. That needs one mirror address added to this environment, and I'll ask before doing it.

### Hugging Face (where the model is hosted)

Model files are covered by their own licence (Apache-2.0 here). Downloading a public model is normal use of the site.

---

## 3. Your notes, checked

| Your note | My check |
|---|---|
| Strip Gutenberg headers and footers | ✔ Agreed. For training we strip them anyway, so the engine learns the author, not the boilerplate. |
| Can't use the "Project Gutenberg" brand commercially | ✔ Right for titles, covers and promotion. A factual credit line ("texts from Project Gutenberg") **is** allowed, even commercially (quote above). |
| Tagore: free in India; use pre-1931 works for the US | ✔ Tagore died in 1941, and India's 60 years ran out in 2001. In the US, works published before 1931 are free. |
| Tagore: only "translated by the author" | ✔ Good rule for the engine, because we want *his* English. Note that **The Home and the World (1919) was translated by his nephew Surendranath Tagore**, not by Rabindranath. It is probably still public domain (published before 1931; translator died 1940), but by your rule it stays out. His own English works include *Gitanjali* (1912), *The Gardener* (1913), *The Crescent Moon* (1913), *Sadhana* (1913), *Fruit-Gathering* (1916), *Stray Birds* (1916), *Nationalism* (1917) and *Personality* (1917). |
| Twain: only works published in his lifetime | ✔ The safe rule. His posthumous *Autobiography* (2010 edition) and unpublished papers are excluded. ***Mark Twain's Speeches* (1910)** is fine and gives us his speaking voice. |
| Remove later editors' introductions and notes | ✔ Agreed. Some Gutenberg Shakespeare editions also carry editors' notes and old licence wording, so I'll check each file by hand. |
| Say "public domain", not "open source", for the texts | ✔ Right for the books. For the **model**, "open source" is the right term. One correction: open-source licences don't all force you to share your code. Only "copyleft" licences like the GPL do; Apache-2.0 and MIT don't. |

**One more item for your check: author names.** Calling an engine "Twain" or "Shakespeare" is descriptive use of a historical name. Some estates do hold trademarks; there are registrations involving the name "Mark Twain". A label such as **"in the manner of Mark Twain"** with "not affiliated with or endorsed by the author's estate" is the cautious form.

---

## 4. Giving credit: how Word does it

Word credits in four different places:

| Where in Word | What it does |
|---|---|
| **Insert → Online Pictures** | Inserts the picture with a small text box under it containing two links: one to the picture, one to its licence. Microsoft says Bing "doesn't verify" licences, so checking is the user's job ([Microsoft](https://support.microsoft.com/en-us/bing/filter-images-by-license-type)). |
| **References → Citations & Bibliography** | You record sources and Word formats citations and a bibliography (APA, MLA, Chicago…). |
| **Copilot** | Shows clickable citations to the sources it used, inside its answer. Full citations are added only on request, and as plain text rather than footnotes ([Office-Watch](https://office-watch.com/2026/copilot-word-citations-image-editing/), [Windows Central](https://www.windowscentral.com/artificial-intelligence/microsoft-copilot/microsoft-gave-copilot-in-word-something-ai-desperately-needs-sources)). |
| **File → Account → About Word** | A "third-party notices" page lists the open-source parts Word uses and their licences. |

### Proposed credits in Book (four places, like Word)

1. **About → Credits page** (like Word's third-party notices):
   - the Pleias-350m name, a link, the Apache-2.0 text, and "modified by fine-tuning";
   - Common Corpus;
   - the books each engine learned from, with year;
   - "Public-domain texts obtained from Project Gutenberg", with a link (allowed, per the quote above).
2. **The engine's own info card** (tap ⓘ next to "Write with: Twain"):
   - "Trained on: *The Adventures of Tom Sawyer* (1876), *Life on the Mississippi* (1883), … *Mark Twain's Speeches* (1910). All public domain.";
   - "In the manner of Mark Twain. Not affiliated with his estate."
3. **Inside the writing** (like Word's picture credit and Copilot's citations): engine-written words carry a faint tint until you edit them. Hovering shows "Written with the Twain engine". Your words and the engine's stay distinguishable.
4. **On export** (optional, your choice per book): a colophon line, e.g. "Some passages were drafted with Book's Twain engine (based on Pleias-350m)."

Book already does this for cover pictures: each picture's credit is stored with it. The engines would follow the same pattern.

---

## 5. What I need from you

1. **Confirm the model:** Pleias-350m, or tell me what your legal check finds.
2. **Confirm the six authors:** Shakespeare, Twain, Poe, Wilde, Dickens, Tagore.
3. **When we're ready to download:** I'll ask to add one official Gutenberg mirror to this environment.

Then the plan is:
- Twain first, as an offline experiment;
- the blind test with you;
- only then any change to the app.
