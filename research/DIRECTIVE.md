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

## Standards and reminders

- **Licences:** no third-party model, dataset, library or reference-style collection enters the production stack without a documented licence, provenance assessment and redistribution assessment. See `LICENCE-REGISTER.md`.
- **Reminder for when the formal interface build begins** (as opposed to small add-ons): decide on accounts and sharing, and on the "Shared with me" view. Until then, show "Imported".
