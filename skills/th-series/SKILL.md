---
name: th-series
description: Design a named Threads series: the promise, the recurring shape, the part order, and how a stranger who lands on part four finds part one. Use when the user wants a series, a recurring format, a daily or weekly ritual, or to turn one good post into a franchise.
---

# th-series

A series is a promise repeated on schedule. On Threads it lives or dies by whether a stranger landing mid-series can tell what it is, why it matters, and where to start.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/positioning.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `th-core` instead of writing around the gap.

## Inputs

- The series idea and the audience it serves
- Cadence the user can keep, honestly
- Parts already published, if any

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name the series in the reader's words, with the promise inside the name or the first line of every part.
2. Fix the recurring shape: same opening move, same length family, same closing question shape. Recognition is the point; novelty lives inside the shape.
3. Order the parts so each stands alone and the chain rewards bingeing. Part numbers help only if a stranger can find part one - pin it or link the chain.
4. Write the first three parts' first lines and score them. A series whose third part has no hook is a two-post idea.
5. Decide the ending or the review point now: how many parts, and what number, from the user's own analytics, would say continue or stop.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The series name, promise, shape, and cadence
- Part order with first lines for the first three
- How a stranger finds part one, and the review rule

## Example

'Invoice Autopsy', every Friday: one real line item, what it cost, the clause behind it, one question. Part one pinned, each part numbered and standalone.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A series name only the author understands
- Part seven with no path back to part one
- A daily promise from a weekly writer
- No review point, so a dead series runs on guilt

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape Threads or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/templates/hook-bank.md            what you have already tried
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the post checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
