---
name: th-plan
description: Build a Threads content plan where every slot has a job, a first line, and a reply plan: posts, chains, polls, and conversation time balanced against the pillars. Use when the user wants a calendar, a week of posts, or asks what to publish next.
---

# th-plan

A Threads plan is not a list of topics. It is a rhythm of conversation: posts that start things, replies that keep them alive, and series a stranger can binge. This skill plans all three.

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

- The period: a week, a month, a launch window
- How often the user can honestly post and reply
- Any fixed dates, offers, or series already running

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Set the rhythm from the user's real capacity, including reply time. A plan that needs daily chains from a weekly writer is fiction.
2. Assign each slot a job and a shape: conversation post, chain, poll, quote, voice, or reply session in the niche. Balance pillars across the period, not inside every post.
3. Write the first line for every slot now, scored with tools/hookscore.py. A slot without a first line is a topic, not a plan.
4. Schedule the replies: which posts get a follow-up reply from the author, and when the author joins other conversations.
5. Check the plan against brand memory pillars and prohibited claims before presenting it.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The plan table: date, shape, job, first line, topic tag
- The reply rhythm that keeps each post alive
- The one slot to cut first if the week goes wrong

## Example

A week: Monday confession post, Tuesday reply session, Wednesday chain part one, Thursday poll, Friday quote with a counterexample, weekend one story post. Every slot carries its first line.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A calendar of topics with no first lines and no jobs
- Seven chains a week from somebody with an hour
- Planning posts and forgetting the replies that make them work
- Every slot selling, so the profile reads as an ad break

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape Threads or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/templates/content-brief.md        the brief to fill in
shared/templates/hook-bank.md            what you have already tried
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the post checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
