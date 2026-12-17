# Stage 0: Context

Collect the owner's raw context before the model starts.

## Inputs

- The owner's message, and the notes, links and files that the owner gives.

## Do

1. Write each note of the owner as one line in `model/context.notes`, as the owner wrote it.
2. Write each source (a document, an export, a link) in `model/context.sources`.
3. Write `model/meta`: `title`, `eyebrow` (`Domain model`), `system` (the name of the system box).

## Ask

These are check questions: ask them in chat only (see `rules.md`).


- What is the system for, in one sentence?
- What is not part of it?
- Who and what uses it: people, tools, other systems?
- What exists today, and what is missing?
- What is missing from these notes?

## Stop

Wait for the answers. Add each answer to `model/context.notes` as the owner wrote it.

## Done when

- The owner says that the context is complete.
- You can say the purpose and the scope in two sentences.

## Writes

`model/meta`, `model/context`
