# Book: guiding directive

> **"What should an intellectual workspace become if we stopped assuming that everyone thinks, learns, researches and creates in the same way?"**
>
> *Set by the project owner on 10 Dec 2026. It guides all future interface and system design for Book.*

## Decisions recorded alongside it

- **Writing engines:** Pleias-350m (Apache-2.0, trained on open data) is the base model.
- **Authors:** Shakespeare, Mark Twain, Edgar Allan Poe, Oscar Wilde, Charles Dickens and Rabindranath Tagore.
  - Use public-domain texts only.
  - Use only works published in the author's lifetime.
  - For Tagore, use only his own English versions.
  - Leave out modern editors' introductions and notes.
- **Source texts:** downloaded from an official Project Gutenberg mirror, never by a script hitting the main site.
- **Order of work:** build the basic and most necessary systems first, then redo or rebuild specific parts of the interface.
