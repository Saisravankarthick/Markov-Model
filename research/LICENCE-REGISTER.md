# Book: licence and provenance register

> **Project standard (adopted 10 Dec 2026):** No third-party model, dataset, library or reference-style collection enters the production dependency stack without a documented licence, provenance assessment and redistribution assessment. This applies to the whole application, not just Agent 451.

**Outcomes:**
- **Approved**: provenance is sufficient and the permissions are compatible.
- **Conditional**: possibly usable, but documentation or legal review is still outstanding.
- **Rejected**: the terms are incompatible, or the evidence is insufficient for our needs.

Missing training-data information is treated as an *unresolved provenance risk*, not as proof of infringement.

**Book's own licence:** MIT. The repository is public. This matters: copyleft components (GPL, AGPL, CPAL) would force Book's combined code onto their terms.

*Re-checked 10 Dec 2026 against primary sources (project repositories, model cards, licence files).*

---

## A. Models and datasets

| Item | Version | Licence | Training data / provenance | Outcome | Evidence |
|---|---|---|---|---|---|
| Pleias-350m (base model for the author engines) | Preview, revision `f175e52d0411f2c5273b5de549ddc98ce7f3f5d6` (pinned) | Apache-2.0 | Common Corpus: public domain or permissively licensed. The model card says it excludes CommonCrawl and claims EU AI Act compliance. | **Approved**, with conditions: ship the Apache-2.0 text, state our modifications, don't use the Pleias name to endorse Book | Hugging Face API and model card, re-read 10 Dec |
| Common Corpus (Pleias's training data) | Card updated 6 May 2026 | **No single licence tag.** Licences are recorded per document: public domain, CC0, various Creative Commons, MIT, Licence Ouverte. | Card says "All data… either uncopyrighted or freely licensed and may be used for both commercial and non-commercial purposes" | **Conditional**: some documents carry CC BY or BY-SA terms; whether those terms reach model weights is legally unsettled | Dataset card, re-read 10 Dec |
| Six-author corpus (our own) | Downloaded 10 Dec from gutenberg.pglaf.org | Public domain in the US; authors died 1616–1941. Gutenberg header and footer stripped. | `research/engines/manifest.json` lists every source by Gutenberg ID | **Approved** for India and the US. Other countries: check before use there. | Gutenberg licence and permissions pages |
| Embedding model for retrieval | not chosen | — | — | **Not started**: needs the full check, including its training data | — |
| Entity-recognition model | not chosen | — | Watch out for models trained on CoNLL-2003, which comes from Reuters news under restricted terms | **Not started** | — |

## B. Citation tools and data

| Item | Licence | Outcome for Book (MIT) | Evidence |
|---|---|---|---|
| CSL-JSON schema (the record format) | **MIT** | **Approved**. Using the format is fine. | [citation-style-language/schema](https://github.com/citation-style-language/schema) |
| CSL styles (APA and others) | CC BY-SA 3.0 Unported | **Conditional**: unmodified style files may be shipped with credit. Anything we modify must be shared under BY-SA. | [styles](https://github.com/citation-style-language/styles) |
| CSL locale files | CC BY-SA 3.0 Unported | **Conditional**, as above | [locales](https://github.com/citation-style-language/locales) |
| CSL specification text | CC BY-SA 4.0 | Reference only: we read it, we don't ship it | [documentation](https://github.com/citation-style-language/documentation) |
| citeproc-js (style engine) | CPAL-1.0 **or** AGPLv3 (or later) | **Rejected for bundling** while Book stays MIT. Both options are copyleft or attribution-heavy. | [LICENSE](https://github.com/zotero/citeproc-js/blob/master/LICENSE) |
| citation-js | MIT | **Conditional**: its CSL plugin appears to depend on the npm package "citeproc", which is citeproc-js. Not yet confirmed. | [package.json](https://github.com/larsgw/citation.js/blob/main/package.json) |
| **Our own APA 7 formatter** | ours (MIT) | **Built** (Agent 451 phase 1, `src/agent451/apa.ts`): journal articles, books, chapters, reports, web pages. No CSL style files or citeproc code are shipped. | — |
| Zotero (app) | AGPLv3; "Zotero" is a registered trademark | Study only, don't bundle. Importing and exporting its *formats* is fine. | [COPYING](https://github.com/zotero/zotero/blob/main/COPYING) |
| Pandoc (converter) | GPL-2.0-or-later, with some BSD/MIT parts | Study only, don't bundle. Reading and writing Markdown ourselves is fine. | [COPYRIGHT](https://github.com/jgm/pandoc/blob/main/COPYRIGHT) |
| Mendeley | Proprietary (Elsevier). **Not verified**: the site isn't reachable from this environment. | Study only | — |

## C. Verification and search services (online, opt-in)

| Service | Terms | Outcome | Evidence |
|---|---|---|---|
| OpenAlex | Data CC0. Since 13 Feb 2026 every API request needs a key (free, with a daily allowance), sent as the `api_key` parameter | **Approved, in use (opt-in)**: Book asks OpenAlex only with the writer's *own* key, which stays in their browser and never enters a backup. Only title, first author, year and DOI are sent. | [licences](https://help.openalex.org/data/licenses/), [pricing](https://help.openalex.org/access/pricing/), [authentication](https://help.openalex.org/api/authentication/), [rate limits](https://docs.openalex.org/how-to-use-the-api/rate-limits-and-authentication), [key announcement](https://groups.google.com/g/openalex-users/c/rI1GIAySpVQ) |
| Crossref | Free REST API. Public pool without a key: 5 requests/s for single works, 1/s for searches (Dec 2025 change) | **In use (opt-in), still Conditional on the full terms**: Book sends no key and no email (the "polite pool" mailto is not used, to keep the writer's address private), paces itself at 4/s and under 1/s, and stops on HTTP 429. It keeps only each reference's check result, not Crossref records in bulk. **Outstanding:** the metadata terms page could not be read from this environment (host not reachable); read it before any change to what is stored. | [rate-limit announcement](https://crossref.org/blog/announcing-changes-to-rest-api-rate-limits/), [access and authentication](https://crossref.org/documentation/retrieve-metadata/rest-api/access-and-authentication/), [forum](https://community.crossref.org/t/refining-rest-api-limits-for-improved-stability-and-reliability/16137) |
| CORE (open-access full text) | Free API with rate limits; commercial use needs an application | **Conditional**: usable for free, non-commercial checks | [CORE API](https://core.ac.uk/services/api) |
| Semantic Scholar | Its own API licence agreement: attribution required, public uses must link back, commercial use needs a further licence | **Conditional**: the terms are restrictive | [API licence](https://api.semanticscholar.org/license) |

## D. Book's current dependencies (audited from package-lock.json, 10 Dec)

| Group | Licences found | Outcome |
|---|---|---|
| **Shipped to users** (React, ProseMirror, sql.js…) | 18 × MIT | **Approved** |
| Build-tool code copied into the app: Workbox (5 modules, service worker), vite-plugin-pwa, Vite's loading helpers | 7 × MIT | **Approved**: credited like shipped packages |
| Shipped fonts (@fontsource: Inter, Lora, EB Garamond…) | 10 × SIL OFL-1.1 | **Approved**: keep the OFL notices; never sell the fonts on their own |
| Build tools only (not shipped) | MIT, Apache-2.0, ISC, BSD, BlueOak; **MPL-2.0** (lightningcss, file-level copyleft, unmodified); **CC-BY-4.0** (caniuse-lite browser data) | **Approved** for build use. Nothing copyleft reaches users. |
| GPL / AGPL / CPAL / NC anywhere | **None found** | — |
| SQLite engine (inside sql.js) | Public domain | **Approved** |
| Emscripten runtime and C library code (inside sql.js's files) | MIT / University of Illinois NCSA (permissive) | **Approved**. sql.js ships only its own MIT licence; Book's licences.txt adds a note naming SQLite and Emscripten with a link to Emscripten's licence |

**How this stays true (built 10 Dec 2026):** the app's MENU → About and credits lists all 35 shipped packages with version, licence and copyright line, and `public/licences.txt` carries every licence text in full (MIT and the OFL require the notices to travel with each copy). Both are generated from `package-lock.json` by `scripts/credits.mjs`. Every `npm run build` then runs `credits.mjs --check`, which fails if a file is out of date, a licence is not on the approved list (MIT, ISC, BSD-2/3-Clause, Apache-2.0, OFL-1.1, 0BSD, CC0-1.0, Zlib), or the built app contains a Workbox module that is not credited. A unit test checks every production package in the lockfile is credited at its installed version. Adding a new licence to the approved list is a deliberate edit to that script, recorded here first.

## E. Research tooling (not shipped)

| Item | Licence | Outcome |
|---|---|---|
| PyTorch | BSD-3-Clause (project documentation; pip metadata blank) | **Approved** |
| transformers, huggingface_hub, safetensors | Apache-2.0 | **Approved** |

## F. Content already in Book

| Item | Licence | Outcome |
|---|---|---|
| Cover pictures (Art Institute of Chicago, NASA) | Public domain; credit stored with each picture | **Approved** |
