---
name: th-research
description: Research what is working on Threads from posts the user collected by hand: rank by outlier against the set, classify first lines against the hook formulas, and extract structures worth borrowing without copying stories or numbers. Use when the user brings collected posts, asks what is working, or wants research before writing.
---

# th-research

Research here means reading your own collection honestly. No scraping, no trend database: posts the user saw, numbers they copied, compared to each other.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `th-core` instead of writing around the gap.

## Inputs

- Collected posts as a table: first line, account, views, likes, replies, reposts, format
- The niche or topic the collection covers
- What decision the research must inform

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Rank the collection with tools/swipe.py. Outlier multiple compares rows to each other; it is not a benchmark and the report must say so.
2. Classify first lines against the 26 formulas in shared/knowledge/hooks.json. Count the unclassified honestly instead of forcing boxes.
3. Separate structure from story: the shape of the top rows is borrowable, their numbers and anecdotes are not.
4. Check reply depth, not only views: a post with modest views and deep replies may teach more than a viral one-liner.
5. End with three structures to test in the user's own voice, each tied to a pillar.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The ranked table with outlier multiples and formulas
- What the top rows share, stated as structure
- Three structures to test, with first-line drafts

## Example

Twelve collected freelancing posts ranked; the top three all open with a cost confession and end with a question. The borrowable structure is cost plus question, not their invoices.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Scraping or asking for automated collection - refused, by design
- Copying a top post's story with the names changed
- Reading one outlier as a strategy
- Mixing niches in one collection and averaging the noise

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape Threads or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/swipe.py                           the ranked research file
shared/knowledge/hooks.json              the hook formulas
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the post checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
