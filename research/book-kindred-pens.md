# Kindred Pens: Book watches you write and spots the masters in you

*Second draft, following your notes: no teaching, make it fun, and lean on provocative, cheeky, thought-provoking writers. Bradbury and Shakespeare are the stars. Nothing here is built yet.*

---

## The change in one line

The first draft taught. This one only **notices**: when your sentence pulls a trick that Shakespeare, Wilde or Bradbury pulled, Book points it out and grins. Nobody is told what to do. People grow by spotting their own tricks, seeing a master do the same thing, and wanting to try more.

**House rule: Book only ever notices what you did. It never points at what's missing, never scores, never corrects and never rewrites.** (So the "Senses: missing smell" lens from draft one is gone. That was teaching.)

## How it plays

1. **Write as usual.** Nothing appears while you type, unless you switch on "Spot while I type".
2. **Finish the entry** (close it, or tap the small ✒ quill). Book reads it over and leaves **stamps** in the margin, small and cheeky:
   - ✶ *and-and-and.* Hemingway would nod.
   - ✶ *A list of four.* Very Bradbury.
   - ✶ *Typo or coinage?* Shakespeare would say coinage.
3. **Tap a stamp** to see the **pair card**: your sentence beside a master's sentence doing the same trick. There's no explanation; side by side says it all:

   > **You:** *The kettle hissed and the dog barked and the rain came and nobody moved.*
   > **Hemingway, 1924:** *"Toro! and the bull charged and Villalta charged and just for a moment they became one."*

4. **The Stamp Book.** Each writer has a page of signature moves. Stamps fill in as you use those moves without trying. Fill a page and that writer's portrait (public domain) and one famous cheeky line go on it.
5. **The Dare Jar.** Optional, one tap: a cheeky dare in a writer's spirit, never homework. *Swift dares you: propose an outrageous fix for something that annoys you, with a perfectly straight face.*
6. **Kindred.** Once a book holds a couple of thousand words, Book can say which master's pen yours keeps company with: *"This month you keep company with Wilde and Twain."* It's based on rhythm and the little joining words (the 94%-accurate method from draft one). It only works over a whole book, never one entry: at 250 words that test was right only 44% of the time.

## Can a computer really spot these? Tested

I wrote `research/tools/spot.py`, another stdlib-only Python file with no AI and no internet, and ran it on the same 12 public-domain books. If a detector is good, the writer famous for a move should come out on top. Rates are per 1,000 sentences.

| Move | Top writers found | Verdict |
|---|---|---|
| **and-and-and** (polysyndeton) | **Hemingway 30.8**, then Kipling 8.7, Twain 7.5 | ✔ Excellent: Hemingway leads by a mile |
| **Simile** ("like a", "as if") | **Woolf 50.2, Crane 39.3**, Fitzgerald 28.2 | ✔ Good: the impressionists lead |
| **Sweeping one-liner** (epigram) | **Wilde 15.9**, Kipling 13.3, Austen 9.6 | ✔ Good: Wilde leads; the examples are real one-liners |
| **Dash cascade** | **Poe 34.3**, Fitzgerald 9.4 | ✔ Good: Poe and his dashes |
| **Alliteration** | Poe 31.1, Kipling 26.9, Dickens 26.3, Shakespeare 20.8 | ✔ Good (Twain: "grisly flag flying at the fore") |
| **Same opening, twice** (anaphora) | Woolf, Dickens, Kipling, Hemingway | ✔ Good ("There were pools of water… / There were wet dead leaves…") |
| **List of four or more** | Poe, Woolf, Dickens | ✔ Good (Fitzgerald: "shrill, languid, handsome, and horrible") |
| **Long breath, then a punch** | Shakespeare 27.5, Dickens 12.3 | ~ Needs work: confused by dialogue |
| **Three senses in one sentence** | Poe, Kipling, Fitzgerald | ~ Rare; some misses ("light" ≠ sight) |
| **Mirror** (chiasmus: "fair is foul and foul is fair") | Hemingway (false hits) | ✘ Mostly mistakes, so it waits |
| **Coinage** (a word not in the dictionary) | not tested yet | Needs a free offline word list (~300 KB) |

**Conclusion:** seven moves are reliable enough for version 1. Every stamp has a small "not quite" button: one tap and it disappears, which also teaches the detector what to drop.

## The cast: provocative, cheeky, thought-provoking

**© rule:** writers still in copyright are *described in our own words*, with no quoted lines. Their pair cards borrow a public-domain writer doing the same move. Public-domain writers are quoted freely, with credit.

### The two stars

| Writer | Stamps on their page | Dare |
|---|---|---|
| **William Shakespeare** (PD) | **Coinage**: a word that isn't in the dictionary yet ("typo or coinage?"); he is first on record for hundreds of words, many of them nouns turned into verbs, though the counts are argued over ([David Crystal](https://davidcrystal.com/Files/BooksAndArticles/-4218.pdf), [Dictionary.com](https://www.dictionary.com/e/spurious-neologisms-shakespeare/)). **Noun into verb** ("elbow", "champion"; later, the detector is hard). Alliteration. A long speech, then a short line. Insult with style. A run of questions (soliloquy). An "O" apostrophe ("O tiger's heart…"). | *Turn a noun into a verb, then dare anyone to correct you.* *Insult the weather in the grand style.* |
| **Ray Bradbury** (©, described) | **The noun list** (he grew stories from lists of nouns: [Marginalian](https://www.themarginalian.org/2013/10/18/ray-bradbury-on-lists/)). Three senses in one breath. Metaphor upon metaphor. A smell that carries a memory. Autumn, carnivals and the uncanny in an ordinary town. | *List ten nouns from one summer you remember. Write about the third, fast, without stopping.* |

### The provocateurs (suggested; you strike out)

| Writer | © | Cheeky signature | Dare |
|---|---|---|---|
| **Oscar Wilde** | PD | Epigram and paradox: flip the proverb | *Contradict a proverb and make it sound wiser.* |
| **Mark Twain** | PD | Plain words that puncture pomp | *Describe something pompous in the plainest words possible.* |
| **Jonathan Swift** | PD | Deadpan outrage (*A Modest Proposal* suggested the Irish poor sell their babies as food) ([Listverse](https://listverse.com/2011/10/31/top-10-great-satirists/)) | *Propose a monstrous fix for a small problem, straight-faced.* |
| **Ambrose Bierce** | PD | *The Devil's Dictionary*: unkind definitions ("bitter Bierce") ([Wikipedia](https://wikipedia.com/wiki/Satirist)) | *Define a word you dislike, unkindly.* (Spot: "Word, n. …") |
| **Laurence Sterne** | PD | *Tristram Shandy*: digressions, a black page, a marbled page, squiggle diagrams ([Utah library](https://blog.lib.utah.edu/?p=14677), [Cambridge](https://assets.cambridge.org/97811088/22602/excerpt/9781108822602_excerpt.pdf)) | *Start a story and get sidetracked three times.* Book could even let you add a black page. |
| **Lewis Carroll** | PD | Invented words, logic run mad | *Invent a word and never explain it.* |
| **Saki** | PD | Wicked children, smug adults, a sting in the last line | *End with a sentence that bites.* |
| **G. K. Chesterton** | PD | Paradox as argument | *Defend something everyone hates.* |
| **Edgar Allan Poe** | PD | The dash as a held breath; the unreliable "I" | *Narrate as someone who insists they're perfectly calm.* |
| **Emily Dickinson** | PD | Dashes, slant rhyme, death made casual | *Write four short lines about something huge, as if it were small.* |
| **Gogol / Dostoevsky** (old translations) | PD | A nose that walks off; the spiteful Underground Man | *Let one ordinary object misbehave.* |
| **Sukumar Ray** (*Abol Tabol*) | PD in Bengali; English translations © | Nonsense as satire of very real habits ([Wikipedia](https://en.wikipedia.org/wiki/Abol_Tabol), [Different Truths](https://www.differenttruths.com/nonsense-and-satire-exploring-the-whimsical-world-of-sukumar-ray/)) | *Make up a ridiculous creature that is secretly someone you know.* |
| **Rabindranath Tagore** | PD | The lyric epigram | *Say something true in one line, gently.* |
| **Saadat Hasan Manto** | © in translation (described) | Razor-wire satire; the unsayable said plainly ([Wikipedia](https://en.wikipedia.com/wiki/Sadat_Hassan_Manto)) | *Write the thing everyone at the table is avoiding.* |
| **Kurt Vonnegut** | © (described) | Dark jokes, tiny chapters, a refrain | *Repeat one three-word phrase after every sad thing.* |
| **Douglas Adams / Terry Pratchett** | © (described) | Cosmic deadpan; footnotes that heckle the text | *Add a footnote that argues with you.* |
| **Dorothy Parker** | partly PD (pre-1931 in the US) | The two-line knife | *Two lines. One is lovely. The other ruins it.* |

## How it stays fun (and still helps people grow)

- **Compliments only.** Stamps celebrate; nothing is ever red.
- **Curiosity, not instruction.** The pair card shows; it never explains unless you tap "why does this work?", and even that answer is one line.
- **Collecting.** Stamp pages and Kindred give people a reason to come back and to try a new trick.
- **Dares, not homework.** They are optional, cheeky, and skippable forever.
- **The writing stays yours.** No text is generated and nothing leaves the device.

The growth is real but hidden: a writer who has collected Wilde's epigram stamp, Twain's puncture and Bradbury's list now has three tools, and nobody ever "taught" them.

## Fits the rules from Part A

- **Invited (R2):** stamps come after the entry, or live only if you switch that on.
- **Every stamp can be dismissed (R3).**
- **Voice protected (R7):** nothing is rewritten.
- **One switch hides it all (R8).**

## Next, once you've read section 1

1. Strike out writers from the cast and add any I've missed. Bradbury and Shakespeare stay.
2. Pick a name: **Kindred Pens**, *Ink Spotting*, *Ghost Readers* or *The Stamp Book*.
3. I'll hand-pick a pair-card sentence for each move from public-domain texts, and you strike those out too.
4. Build version 1: the 7 reliable detectors, stamps, pair cards, the Stamp Book and the Dare Jar. Test with Book-lab agents, then deploy. Kindred and Coinage come next.

### Questions for you

- Should stamps appear **after each entry** (my suggestion), or **live as you type** by default?
- Should Kindred say **"you keep company with Wilde"**, or show your book's **"literary relatives" as a family tree**?
- Should the Sterne-style **black page** be a real page you can insert? Cheeky, and very Book.
