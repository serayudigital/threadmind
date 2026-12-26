---
name: th-audit
description: Diagnose Threads performance and content from the user's own numbers and recent posts: which lever is weak, which format earns replies, and ranked repairs. Use when the user asks why posts flop, wants an audit, or brings analytics and recent posts for diagnosis.
---

# th-audit

An audit compares the profile to itself: its formats, its levers, its first lines. No benchmarks, no folklore about the algorithm, just ranked repairs from the user's rows.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/brand-memory/examples/rejected-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `th-core` instead of writing around the gap.

## Inputs

- Recent posts with their numbers, as a table if possible
- The goal the audit serves: conversation, follows, or sales
- Anything that changed recently: cadence, topic, format

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/analytics.py on the numbers. Name the weakest lever against the profile's own rows, and say when the sample is too small to conclude.
2. Read the recent first lines against the hook formulas. Count greetings, announcements, and caption copies; they are usually the audit.
3. Check conversation depth: replies per view and returning names, not likes alone. A liked profile nobody talks to has a specific problem.
4. Audit the profile surface with th-profile's rubric if visitors are not converting to follows.
5. Rank repairs by expected lever movement per hour, and pick one. An audit with twelve fixes has none.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The diagnosis: weakest lever, evidence, sample caveats
- Ranked repairs with the first one named
- The next three posts rewritten under the repair

## Example

Replies per view is the weak lever; first lines are announcements and questions are unanswerable. Repair one: every post ends with a one-line-answer question for two weeks, then re-measure.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Blaming the algorithm without reading the first lines
- Benchmarks imported from other niches or platforms
- Twelve repairs, none started
- Auditing views while the goal was conversation

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape Threads or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py                       your own numbers, read back
intelligence/performance/performance-model.json what each metric means
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the post checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
