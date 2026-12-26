---
name: th-trend
description: Judge a Threads trend before joining it: type, decay, crowding, pillar fit, and the honest version only this profile can post. Use when the user asks about a trending topic, a format everyone is doing, or whether to jump on something today.
---

# th-trend

A trend is borrowed attention with a decay date. On Threads the conversation moves fast and the reply window is short; the question is never 'is it trending' but 'do we have the honest version, in time'.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `th-core` instead of writing around the gap.

## Inputs

- The trend, described or pasted by the user
- When the user first saw it, and how crowded it looks
- The user's angle, proof, or experience, if any

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Classify the trend: topic, format, search surge, meme, or series wave, using intelligence/trends/trend-signals.json. Each decays at a different speed.
2. Rank it against other candidates with tools/trend_analyzer.py: crowding, freshness, momentum, pillar fit. The weakest component is named, not hidden.
3. Write the honest version: the post only this profile can make, with its own number or mistake. If there is none, the answer is skip, said plainly.
4. If joining, join as conversation first: a reply or quote that adds the missing piece often beats a late standalone copy.
5. Score the draft before publishing; a trend does not lower the bar.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The verdict: make, consider, or skip, with the weakest component
- The honest version's first line, if making
- The reply-or-quote version, if that is the better door

## Example

Everyone is posting 'day in my life' chains. Crowded, format type, pillar fit weak. Verdict skip as a chain; join with one quote post carrying the invoice number nobody else has.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Joining late with a copy and calling it participation
- A trend that pulls the profile off its pillars for one day of views
- Inventing a take the user does not hold to fit the moment
- Reading momentum from vibes instead of the collected rows

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape Threads or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/trend_analyzer.py                  collected trends, ranked
intelligence/trends/trend-signals.json   what a trend is and how it decays
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the post checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
