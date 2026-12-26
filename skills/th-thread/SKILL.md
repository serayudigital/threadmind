---
name: th-thread
description: Write a multi-post Threads chain where every post earns the next tap: a first post that promises, steps that escalate, a payoff before the ask, and a closing question that reopens the conversation. Use when an idea is too big for one post, for a story, a breakdown, a lesson in parts, or a numbered list with a point.
---

# th-thread

A thread chain is a promise paid in installments. Readers join and leave at every link, so each post must carry one step, end with a reason to continue, and still make sense to somebody who lands in the middle.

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

- The one promise the chain makes, in a sentence
- The steps, story beats, or list items, in rough order
- The proof: a number, a screenshot described, a before and after
- How many posts the user is willing to write, or 'as few as it takes'

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the first post as a standalone hook: promise, stakes, and who it is for. Score it with tools/hookscore.py. If post one needs post two to make sense, rewrite post one.
2. Give each following post one step and one concrete detail. Number the posts only if the order matters; delete any post whose removal loses nothing.
3. Open a loop early that closes late, and close every loop you open. A chain that teases a payoff it never delivers is bait with extra steps.
4. Check pacing with tools/beats.py: long unbroken posts are where readers leave. Split or sharpen them.
5. End with the payoff first, then one question that invites the reader's version. Lint the whole chain with tools/caption_linter.py, posts separated by blank lines, and score with tools/content_scorer.py --type thread.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The chain, post by post, ready to paste in order
- The loop map: what opens where, what closes where
- The closing question and the one topic tag for post one

## Example

Post 1: 'I billed 4 hours a week for formatting. Here is the clause that caused it, and the template that ended it.' Posts 2 to 4: the invoice, the clause, the fix. Last post: the result, then 'What do you bill for that is not the work?'

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A first post that is only 'a thread' with no promise in it
- Padding posts that repeat the previous one in new words
- The payoff held hostage behind a follow ask
- Twelve posts for an idea that needed four

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape Threads or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/beats.py                           chain pacing and dead stretches
intelligence/retention/retention-patterns.json conversation depth devices
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the post checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
