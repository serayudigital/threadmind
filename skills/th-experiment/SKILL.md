---
name: th-experiment
description: Design one-variable Threads experiments judged on the user's own baseline: hypothesis, the single change, how many posts, and the number that decides. Use when the user wants to test a format, a posting time, a question style, or asks whether a change worked.
---

# th-experiment

An experiment is a question with a decision rule attached. This skill keeps Threads tests honest: one variable, enough posts, judged against the profile's own baseline.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `th-core` instead of writing around the gap.

## Inputs

- The change to test, in one sentence
- Baseline numbers from recent comparable posts
- How many posts the user can honestly run

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the hypothesis as a lever: 'ending with a one-line question raises replies per view', not 'engagement will improve'.
2. Change one variable. Hook style, question ending, topic tag, chain versus post - pick one, hold the rest as steady as real life allows.
3. Set the run length and the decision number before posting, from the baseline median. Deciding afterwards is storytelling.
4. Record hook scores for every test post so tools/analytics.py can check whether the score or the variable did the work.
5. Report the result either way, including 'no difference on these rows', and write the lesson into the hook bank.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The experiment card: hypothesis, variable, run length, decision rule
- The recording table columns to fill
- The verdict template for when the run ends

## Example

Test question endings for eight posts against the baseline replies-per-view median. Decision: median of the test set above baseline keeps the habit; below it, the habit dies without a funeral.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Changing format, topic, and timing at once, then crediting one
- Two posts called a test
- Moving the decision number after seeing results
- Testing on a trend week and crediting the variable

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
shared/templates/hook-bank.md            what you have already tried
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the post checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
