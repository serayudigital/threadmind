---
name: th-profile
description: Audit and rewrite a Threads profile: name, bio promise, pinned post, link path, and the replies tab a stranger reads before following. Use when the user wants a profile review, a better bio, a pinned post, or asks why visitors do not follow.
---

# th-profile

A profile visit is a decision made in seconds, from the bio, the pinned post, and the replies tab. This skill scores that decision surface against a weighted rubric and ranks the repairs.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `th-core` instead of writing around the gap.

## Inputs

- The current bio, pinned post, and link, pasted by the user
- Recent posts and replies, or a description of them
- Who the profile must convince, and to do what

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Score the profile against shared/knowledge/profile_rubric.json, honestly. A generous score helps nobody.
2. Rewrite the bio as promise plus proof plus path: who it is for, what it posts, one reason to believe, where the link goes.
3. Write or repair the pinned post: what this profile is, where to start, the best chain to binge, one question to answer.
4. Read the replies tab as a stranger: if recent replies are thanks and pitches, that is the repair before any bio word changes.
5. Rank repairs by rubric points recovered per hour of work. One repair at a time, starting with the largest.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The rubric score, item by item, with evidence
- Bio and pinned post rewrites, ready to paste
- Ranked repairs with the first one named

## Example

Bio from 'Freelancer | Templates | DM for work' to 'I help freelancers stop billing for formatting. Invoice autopsies every Friday. Template in the link.' Pinned post routes to part one of the series.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A bio that is a keyword list with no promise
- A pinned announcement from three months ago
- Polishing the bio while the replies tab argues with strangers
- A link path that contradicts the bio's promise

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape Threads or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/knowledge/profile_rubric.json    the profile checks
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the post checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
