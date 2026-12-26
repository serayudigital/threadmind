---
name: th-analytics
description: Read the user's own Threads numbers back as one decision: engagement per view by format, weakest lever among likes, replies, reposts, clicks and followers, and whether hook scores paid off on their rows. Use when the user brings a metrics table or asks what their numbers mean.
---

# th-analytics

Numbers without a decision are decoration. This skill turns the user's table into the weakest lever and the next post that addresses it, with sample-size honesty.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `th-core` instead of writing around the gap.

## Inputs

- A TSV of posts: title, format, views, likes, replies, reposts, clicks, followers, hook_score
- The period the rows cover
- The decision the numbers must inform

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/analytics.py on the table. Report format medians only where a format has enough rows; say so when it does not.
2. Name the weakest lever against the profile's own other levers. Replies weak means conversation; reposts weak means identity; followers weak means the series promise.
3. Check whether recorded hook scores correlate with repost rate on these rows, and state the row count beside any correlation.
4. Refuse conclusions the sample cannot carry. Under five rows, describe and collect more.
5. End with one recommendation and the next post that tests it.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The lever table and format medians, with row counts
- The weakest lever and the recommendation
- What the sample cannot yet say, stated plainly

## Example

Chains earn triple the replies per view of single posts on these rows; reposts are the weak lever. Next post names its reader inside the text and asks the question they would quote.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Benchmarks from outside the user's rows
- Correlations quoted without row counts
- Averaging formats together until nothing is visible
- Recommendations the numbers did not ask for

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
