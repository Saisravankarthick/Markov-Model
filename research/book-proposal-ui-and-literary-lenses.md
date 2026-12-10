# Book: what apps get wrong, and a desk shared with the masters

*Research and proposal for our discussion. Nothing here is built or deployed yet.*

---

## The story in one paragraph

Most writing apps now answer the same question: *"How can a machine write this for you?"* Their users keep asking a different one: *"Help me write better myself, and stay out of my way while I do."* Book can take the second question seriously.

- The first half of this paper collects what users of Word, ChatGPT, Gemini, Siri, Alexa, Obsidian and Cursor say has gone wrong. It turns that into rules Book should keep.
- The second half proposes the **Masters' Desk**: a way to learn writing technique from the great writers of the past five centuries. You learn by seeing their moves, practising them, and noticing them in your own pages.
- No machine ever writes for you, and no score tells you what is good.

It works offline, costs nothing, and keeps every word yours.

---

# Part A: interface problems and feedback that went unheard

## What users report

I looked for public evidence: vendors' own forums, tech press, and usability studies. These are user reports, so they show patterns, not percentages.

| App | What users report | Evidence |
|---|---|---|
| **Gemini replacing Google Assistant** | Shipped before it matched Assistant. Users lost reminders, timers, podcasts and radio, and found it unreliable in the car. Product lead acknowledged "preachy guardrails". A reader poll of 1,300+ called it a downgrade. | [9to5Google](https://9to5google.com/2024/02/11/google-gemini-fixes/), [Android Authority](https://www.androidauthority.com/gemini-vs-google-assistant-complaints-poll-results-3726537/), [BGR](https://www.bgr.com/2253678/android-auto-gemini-switch-reactions/), [Android Central](https://www.androidcentral.com/apps-software/ai/google-pixel-owners-say-geminification-has-ruined-their-phones-what-do-you-think) |
| **Word with Copilot** | The old Rewrite worked. The Copilot version is "clunky, slow… I have not used one of the suggestions". The icon now sits mid-paragraph ("ALWAYS in the way and NEVER asked for"). The switch to turn it off is missing on some builds. | [Office-Watch](https://office-watch.com/2025/word-web-copilot-worse/), [Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5395780/rewrite-suggestion-doesnt-work), [Q&A: disable](https://learn.microsoft.com/en-us/answers/questions/5723296/how-to-disable-copilot), [Q&A: checkbox missing](https://learn.microsoft.com/en-us/answers/questions/4456060/copilot-enable-disable-checkbox-missing-%28word-insi%29 |
| **ChatGPT** | Long chats slow down or freeze. Chats hit a size limit with no warning. Users can't find their place in a long thread. Canvas opens when not asked for, stalls mid-edit, and lost persistent documents. | [Long-chat limits](https://community.openai.com/t/conversation-limit-clarity-would-improve-the-chatgpt-experience/1390786), [lag](https://community.openai.com/t/long-chat-limits-and-browser-lag-are-pushing-users-toward-metered-work/1395552), [disable auto-Canvas](https://community.openai.com/t/please-add-an-option-to-disable-automatic-canvas-or-writing-blocks/1384039), [workflow](https://community.openai.com/t/chatgpt-workflow-feedback-canvas-projects-library-and-app-consistency/1383298) |
| **Siri / Alexa** | People don't know what they can ask: 9 of 15 users in one study only ever used the basics. Voice relies on *recall*, while screens offer *recognition*. Siri's settings are scattered across several screens. | [NN/g](https://www.nngroup.com/articles/intelligent-assistant-usability/), [smart-speaker study](https://arxiv.org/pdf/2306.05741), [privacy/usability audit](https://arxiv.org/pdf/2601.04403) |
| **Obsidian** | Thousands of feature requests, voted with likes. The team admits a "fuzzy approach", and users say votes feel "useless" when they don't match the roadmap. Top asks: open any .md file; pen/drawing support. | [Feature voting](https://forum.obsidian.md/t/feature-voting/2409?page=2), [Feature requests](https://forum.obsidian.md/c/feature-requests/8) |
| **Cursor** | AI edits applied without a visible diff. Per-change accept/reject was replaced by a session-level review. Checkpoints that don't revert. Rejecting one line deleted a whole file. | [Per-change apply](https://forum.cursor.com/t/bring-back-per-change-apply-inline-diff-review-you-re-throwing-away-your-best-ux-advantage/160856), [auto-apply](https://forum.cursor.com/t/regression-ai-edits-applying-automatically-without-diff-approval-ui/154887), [checkpoints](https://forum.cursor.com/t/chat-checkpoints-dont-revert-code-properly/152855), [file deleted](https://forum.cursor.com/t/rejecting-suggested-changes-can-delete-the-entire-file/150500) |
| **Grammarly / Hemingway app** | Both "flatten" voice. A Grammarly test edit of Fitzgerald "watered down his narrative voice". Hemingway's app "doesn't make allowances for artistic license". | [Reedsy](https://reedsy.com/studio/resources/grammarly-vs-hemingway/), [SmartBlogger](https://smartblogger.com/hemingway-editor/), [Smashing: tools, not targets](https://www.smashingmagazine.com/2020/05/readability-algorithms-tools-targets/) |

## Eight patterns behind the complaints

1. **Replacing before matching.** Something that worked is removed for something newer that doesn't yet do the same jobs (Gemini; Word's Rewrite).
2. **Uninvited help.** The assistant shows up on the page without being asked (Copilot mid-paragraph; auto-Canvas).
3. **Changes you can't review.** The machine edits and you can't see, pick, or undo exactly what changed (Cursor).
4. **Invisible limits.** You find the wall by hitting it (ChatGPT chat size).
5. **Recall instead of recognition.** You must already know what to ask (Siri, Alexa).
6. **Feedback black holes.** Requests disappear and nobody says yes, no, or why (Obsidian votes; volunteer-run Q&A).
7. **Voice flattening.** Suggestions pull every writer toward the same plain average (Grammarly, Hemingway app, LLM rewrites).
8. **Off isn't really off.** The switch is missing, hidden, or doesn't stick (Copilot).

## Rules for Book (proposed)

| # | Rule | Where Book stands | Proposal |
|---|---|---|---|
| R1 | **Nothing that works is ever taken away to make room.** New features are added beside it. | Kept so far: the toolbar, keys and menu all still work. | Write it into the Manual as a promise. |
| R2 | **The page belongs to the writer.** Nothing appears on the page unless the writer asks for it. | Pop-ups never cover writing (group B fixes). | Every Desk feature (Part B) opens only on request, in the side panel. |
| R3 | **Every suggestion can be seen, picked and undone.** | Undo exists; backups exist. | Any future suggestion appears as a *highlight with a note*, never a silent edit. Add **page snapshots** ("go back to this entry as it was on Tuesday"). |
| R4 | **Limits are shown before you reach them.** | Storage is local, but there is no visible indicator. | A small storage gauge in Info, plus a warning at 80% of the browser's quota. |
| R5 | **Show what's possible.** | The Ctrl+K palette and help search exist. | "Try:" chips in empty states and in the help box. |
| R6 | **Feedback gets an answer.** | Book-lab tracks issues privately (C1–C41). | An **"Asked & answered"** page in the Manual: what was asked, done or declined, and why. |
| R7 | **Voice is protected.** | No AI in Book. | The Desk describes and teaches; it never rewrites (see Part B). |
| R8 | **Off means off.** | Not applicable yet. | One Settings switch hides the whole Desk; it stays off. |

---

# Part B: the Masters' Desk

## The idea

Your idea is that close study of how great writers build sentences, scenes and voice can make a new writer's work more interesting to read. History is on its side:

- **Renaissance *imitatio*.** Grammar schools taught boys, Shakespeare among them, by copying, varying and translating the classical authors.
- **Benjamin Franklin** taught himself to write from *The Spectator*. He jotted the gist of each sentence, put the essay away, rewrote it from his notes, then compared his version with the original to find his faults ([Time](https://time.com/4243924/writing-benjamin-franklin/), [Franklin's *Autobiography*](https://library.cscc.edu/franklin)).
- **Bradbury** made long lists of nouns as prompts and wrote a story a week ([The Marginalian](https://www.themarginalian.org/2013/10/18/ray-bradbury-on-lists/), [Lit Hub](https://lithub.com/ray-bradburys-greatest-writing-advice)).

**The debate I want to have with you: imitation teaches, but only when the learner does the work.**

- Doshi & Hauser (*Science Advances*, 2024) gave writers AI story ideas. Each story got better, the weakest writers gained most, but the stories as a group became more alike ([NPR](https://www.npr.org/2024/07/12/nx-s1-5033988/research-ai-chatbots-creativity-writing), [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11244532)).
- A 2026 follow-up found that writers who leaned on AI drafts wrote less varied stories. Writers who revised and pushed back kept their variety ([arXiv](https://arxiv.org/pdf/2610.37916)).

So a "rewrite this like Bradbury" button would make everyone sound like the same imitation Bradbury. A desk that makes *you* do the moving would not.

## What the evidence says about readers

- **Narrative transportation** (Green & Brock) is the state of being lost in a story. Readers who are transported argue less with the text and remember more.
- Vivid mental imagery is central to it ([Green & Appel 2024](https://mcm.uni-wuerzburg.de/fileadmin/06110300/2024/Pdfs/Green___Appel__2024__Advances_Preprint.pdf), [overview](https://en.wikipedia.org/wiki/Transportation_theory_%28psychology%29)).
- That supports teaching *imagery moves*: concrete nouns, the senses, the specific detail. It does not support "more is better": imagery is one dial among many.

## A small experiment: can style be measured, and should it be scored?

I wrote a small offline analyser, `research/tools/lens.py`, about 100 lines of plain Python with no internet and no AI. I ran it on 12 public-domain books from Project Gutenberg, fetched slowly, one at a time. Results are in `research/style-metrics.json`.

Columns:
- **Sent** = mean words per sentence.
- **CV** = how much sentence length varies (rhythm).
- **Dial%** = share of text inside quotation marks.
- The remaining columns are per 1,000 words: sense words, -ly adverbs, similes ("like a", "as if"), "and", semicolons.
- **Var** = vocabulary variety.

| Author (book) | Sent | CV | Short% | Long% | Dial% | Sense | -ly | Simile | "and" | ; | Var |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Austen (*Pride and Prejudice*) | 22.8 | 0.87 | 17 | 24 | 38 | 8.1 | 16.8 | 0.2 | 29 | 13.3 | .504 |
| Shakespeare (*Macbeth*) | 12.5 | 1.07 | 51 | 9 | — | 9.0 | 4.2 | 1.3 | 30 | 15.2 | .527 |
| Poe (*Works*, vol. 2) | 26.0 | 0.85 | 11 | 28 | 13 | 9.2 | 18.6 | 1.1 | 31 | 8.3 | .518 |
| Dickens (*A Tale of Two Cities*) | 19.6 | 0.87 | 26 | 20 | 31 | 12.6 | 11.5 | 1.6 | 36 | 8.0 | .495 |
| Twain (*Tom Sawyer*) | 16.0 | 0.94 | 32 | 12 | 30 | 11.3 | 11.3 | 0.7 | 42 | 8.6 | .505 |
| Kipling (*The Jungle Book*) | 18.3 | 0.84 | 26 | 17 | 33 | 13.1 | 6.9 | 1.2 | 43 | 3.0 | .483 |
| Wilde (*Dorian Gray*) | 12.9 | 0.98 | 35 | 6 | 42 | 11.4 | 12.0 | 1.4 | 28 | 1.9 | .501 |
| Crane (*The Red Badge of Courage*) | 13.3 | **0.61** | 25 | 4 | 13 | **16.3** | 15.2 | **3.1** | 26 | 1.3 | .525 |
| Joyce (*Dubliners*) | 15.6 | 0.68 | 23 | 9 | 21 | 13.1 | 13.7 | 1.2 | 32 | 2.5 | .493 |
| Fitzgerald (*The Great Gatsby*) | 15.6 | 0.77 | 31 | 12 | 25 | 15.4 | 15.7 | 2.0 | 31 | 1.5 | .529 |
| Hemingway (*in our time*)\* | 14.6 | 0.80 | 28 | 8 | 1 | 12.1 | 11.1 | 0.5 | **47** | **0.3** | **.456** |
| Woolf (*Mrs Dalloway in Bond Street*)\* | 14.2 | 0.93 | 37 | 9 | 7 | 8.0 | 16.4 | **3.5** | 23 | **17.0** | .527 |

\*Short texts (about 3,000 words), so their figures are less certain. *Macbeth* is verse drama, so its sentence and dialogue figures don't compare directly with the novels.

### What it shows

1. **Style is real and measurable.** Using only the 100 most common little words ("the, of, and, but, which…"), Burrows' Delta named the right author for **94% of 3,000-word passages** among these 12 writers. These function words carry how a writer joins thoughts ([method](https://mimno.infosci.cornell.edu/info3350/readings/delta.pdf)).
2. **The figures match what critics say about each writer.**
   - Hemingway has the most "and" chains, almost no semicolons and the least varied vocabulary, which fits his repetition and plainness.
   - Crane has the most sense words and similes, and the steadiest rhythm, which fits "impressionist".
   - Austen has long balanced sentences, many semicolons and few sense words: she writes judgement, not imagery.
   - Wilde runs to dialogue and epigram.
   - Woolf has semicolons and similes.
3. **There is no "better" direction.** Austen uses half of Crane's sense words. Hemingway's vocabulary is the narrowest of the twelve. All of them are masters. **Any single score would mark down at least one of them.** This is the strongest argument against grading writing.
4. **A journal entry is too short to fingerprint.** Attribution falls as passages shorten:
   - 2,000 words: 87%
   - 1,000 words: 77%
   - 500 words: 61%
   - 250 words: 44%

   So "this entry sounds like Bradbury" would be mostly noise. What works on a single entry is pointing out **moves** ("three sentences in a row of the same length", "no sound or smell on this page"). What works across a whole book is a **profile**.

## The writers: technique cards

Each card names a **move**, why it works on a reader, a short public-domain example (or a described one, where the author is under copyright), and a five-minute exercise.

**Under copyright: described, never quoted.** Bradbury (d. 2012), Narayan (d. 2001) and Ruskin Bond (living) stay in copyright. Their cards describe the technique in our own words, with no passages copied and no "write as Bond" feature. Bond being alive is a further reason not to imitate his voice.

| Writer | Signature moves (cards) |
|---|---|
| **Ray Bradbury** | Noun lists as story seeds. Metaphor piled on metaphor. All five senses, especially smell. The past seen through a child's wonder. Write fast and hot, then cut. *([Marginalian](https://www.themarginalian.org/2013/10/18/ray-bradbury-on-lists/); [Zen in the Art of Writing](https://en.wikipedia.org/wiki/Zen_in_the_Art_of_Writing))* |
| **R. K. Narayan** | One invented town returned to for a lifetime (Malgudi). Ordinary people and small ambitions. Comedy from old ways meeting new. Gentle irony that never sneers. A "perfected simplicity", "limpid" plain English. *([Britannica](https://www.britannica.com/biography/R-K-Narayan); [Gale](https://gale.com/intl/databases-explored/literature/r-k-narayan); [Caravan](https://caravanmagazine.in/literature/rk-narayan-second-opinions))* |
| **Ruskin Bond** | The quiet first person. Nature as a presence that changes the narrator, not scenery. The small moment is the whole story. "Deceptively simple" on top of careful structure. His remark that writing simplified his thoughts. *([The Criterion](https://www.the-criterion.com/V16/n5/2025165046.pdf); [Business Standard](https://www.business-standard.com/article/beyond-business/in-the-nature-of-things-115032001205_1.html))* |
| **Shakespeare** | Turning nouns into verbs. Coined words. Antithesis ("fair is foul"). Anaphora. A high register beside a low one. Soliloquy: a mind arguing with itself aloud. Short, sharp exchanges: 51% of his sentences are under 8 words in *Macbeth*. |
| **Austen** | Free indirect speech: the narrator slides into a character's head. Irony in the first line. Balanced clauses joined by semicolons. |
| **Dickens** | Anaphora on a grand scale (*"It was the best of times, it was the worst of times…"*). Names that are portraits. Chapter-end hooks, because he wrote serials. |
| **Hemingway** | Leaving out the important thing (the iceberg). "And… and… and" chains. Plain nouns, repeated on purpose. |
| **Crane** | Colour and the senses doing the emotional work (*the red badge*). Fresh similes. |
| **Poe** | Every sentence serves one effect. The narrator who can't be trusted. The dash as a held breath. |
| **Kipling** | Storyteller's voice addressing the listener. Refrains. "Just So" logic. |
| **Wilde** | The epigram. Paradox. Characters revealed through talk. |
| **Woolf / Joyce** | Stream of consciousness. Time bending inside one day. The epiphany. |
| **To add (public domain)** | Tagore (lyric prose, the epigram). Premchand in English translation. Toru Dutt, Sarojini Naidu. Chekhov in translation. The King James Bible's rhythm. Montaigne's essay voice. *Each needs a source text found and checked before use.* |

## Options considered

| Option | What it is | Verdict |
|---|---|---|
| **A. "Rewrite like X"** | AI turns your text into an author's style. | **No.** Pastiche; makes everyone sound alike (Doshi & Hauser); copyright and living-author problems; takes the writing away from you; needs a paid service. |
| **B. Scores and grades** | A readability or "style score". | **No, as a default.** Goodhart's law: once the score becomes the goal, writing bends to it. It would mark down Austen or Hemingway (finding 3). |
| **C. Technique cards** | A browsable library: move, why, example, exercise. | **Yes, first.** Offline, needs no AI, teaches. Needs hand-picked content. |
| **D. Lenses** | Look at *your own* page "through" a technique. Highlights only, no fixes, no scores. | **Yes.** Simple heuristics are enough (finding 2). |
| **E. Practice room** | Franklin's method built in, plus Bradbury noun lists, a Narayan-style "home town" notebook and Hemingway-style "leave it out" drills. | **Yes, first.** This is what makes Book a *practice* journal, not just a notebook. |
| **F. Mirror** | Your style profile across the whole book, beside the masters' ("your rhythm is close to Crane's; your semicolons are Austen's"). | **Yes, later.** Only above about 2,000 words (finding 4). Framed as curiosity, never a ranking. |
| **G. AI that explains** | A model that explains why a passage works, never writing for you. | **Later, maybe.** Only if it is free, can run locally, and is optional. Not needed for A–F. |
| **H. Sharing and community** | Share exercises, read others'. | **Not now.** Book is private and free; it would need servers and moderation. |

## Recommendation: the Masters' Desk, in three parts

One panel, opened from **MENU → Masters' Desk** or a small button. It never opens on its own (rule R2).

1. **Learn: cards.** Pick a writer or a move. Each card has: the move in one line; why it works on a reader; a short public-domain example (or a description, for writers under copyright); one exercise. Start with about 36 cards: 12 writers × 3 moves.
2. **See: lenses.** Toggle one lens at a time over your page.
   - **Rhythm**: a thin bar beside each sentence showing its length. Monotony becomes visible, and *Short% / Long% / CV* become something you can see.
   - **Senses**: sight, sound, smell, touch and taste words tinted lightly, with a "missing: smell, taste" note.
   - **Plain nouns**: abstract words ("thing, feeling, very, really, beautiful") underlined, with no suggested replacement.
   - **Echoes**: a word repeated close together (Hemingway did it on purpose; you decide).
   - **Joins**: "and" chains, semicolons and dashes, to show how you link thoughts.
   - **Talk**: dialogue against narration.

   Each lens says what it sees, links to the card behind it, and never says "fix". Off by default.
3. **Do: practice room.**
   - **Franklin rewrite**: pick a public-domain passage, make notes, hide the original, write your version, then compare side by side.
   - **Noun list** (Bradbury): list 20 nouns from your childhood and pick one to start.
   - **Home town** (Narayan): a recurring place-and-people notebook inside your book.
   - **Window** (Bond): five minutes, one thing outside, first person, no adjectives.
   - **Iceberg** (Hemingway): write the scene, then cut the sentence that says what it means.
   - **Line of verse** (Shakespeare): rewrite one sentence as antithesis.

   Exercises are saved as journal pages marked "Practice".
4. **Later: the Mirror.** A book-level profile beside the 12 masters' profiles.

**One promise across all of it: Book never changes your words. It only shows, explains and invites.**

### Why this fits Book

- **Free and offline.** It is heuristics plus content: nothing to pay for and nothing sent anywhere.
- **On the user's side:** additive (R1), invited (R2), reviewable (R3), voice-protecting (R7), with a real off switch (R8).
- **Unlike other tools:** grammar checkers score, AI tools rewrite, and almost nobody teaches technique through the masters' own moves.

### Risks and how we handle them

| Risk | Handling |
|---|---|
| Pastiche: everyone writes "fake Bradbury" | Cards teach *moves*, not voices. Exercises always end in your own subject. |
| Homogenisation | No defaults to accept and no "ideal" profile. Lenses show contrasts between masters. |
| Goodhart / scoring | No scores. The Mirror compares; it doesn't rank. |
| Copyright | Quote only public-domain texts. Describe Bradbury, Narayan and Bond in our own words. Credit every source. |
| Heuristic errors (e.g. "light" as a sense word in "light meal") | Lenses are hints with an "ignore this" option, not judgements. Word lists are tested on the 12-book set. |
| Heavy content work | Hand-picked like the pictures: I prepare a shortlist and you strike out. |

## Roadmap (after we agree)

1. **Discuss**: settle the questions below.
2. **Shortlist** of passages and moves, sent for your strike-outs. Roughly 12 writers × 3 moves, with sources checked.
3. **Build Learn + Do**: the cards, the Franklin rewrite and three exercises. Test with Book-lab agents, then deploy.
4. **Build See**: the Rhythm and Senses lenses first, then Plain nouns, Echoes, Joins and Talk. Test the word lists against the 12 books and against the agents' pages.
5. **Mirror**, once the books in use are long enough.
6. **Part A rules** fold in along the way: the Manual promise, page snapshots, the storage gauge, "Try:" chips and the "Asked & answered" page.

## Questions for our debate

1. **Who is it for first?** Your own writing, students (an ISC/school setting), or any journal keeper? That decides the tone of the cards.
2. **Which 12 writers in version 1?** My suggestion: Shakespeare, Austen, Dickens, Poe, Twain, Kipling, Wilde, Crane, Hemingway, Tagore, and Bradbury, Narayan and Bond (described only). That's 13; one could wait.
3. **Numbers or no numbers?** Should lenses ever show figures ("14.6 words per sentence"), or only pictures (bars and tints)?
4. **Should the Desk be named "Masters' Desk"?** Alternatives: "The Workshop", "Lenses", "Writers' Room".
5. **Indian writing beyond English?** Translations in the public domain (Tagore's own English versions, Premchand) are possible. Original-language support is a bigger step.
6. **An optional AI "explain why" tier**, ever? Or a firm "never" written into the Manual?
7. **Mirror comparisons**: is "your rhythm is like Crane's" motivating, or does it invite imitation?

---

### Method notes

- **Texts**: Project Gutenberg plain text, 12 books, one request every 5 seconds, honest user agent. One download returned the wrong book and was discarded. No Indian author was tested yet, because I didn't want to guess book IDs; Tagore is next.
- **Analyser**: Python standard library only. Sentences are split on . ! ? and quotes. Sense and colour words come from small hand-made word lists. Vocabulary variety is the moving-average type–token ratio over 500-word windows.
- **Delta test**: the top 100 function words, z-scored, Manhattan distance, nearest other passage. 249 passages of 3,000 words; shorter passages were also tested.
- **Limits**: the books vary in length; Hemingway and Woolf are short samples; *Macbeth* is verse drama; the heuristics are crude by design. The figures illustrate the argument; they are not literary scholarship.

*Files: `research/tools/lens.py` (analyser), `research/style-metrics.json` (results).*
