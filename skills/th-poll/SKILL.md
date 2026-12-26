---
name: th-poll
description: Write a Threads poll or question post whose options are the content: honest choices, a reason to vote, and a follow-up post that uses the result. Use when the user wants a poll, a question post, audience research, or a conversation starter with low friction.
---

# th-poll

A poll is research disguised as conversation, or it is bait with buttons. The difference is whether the author uses the answer and whether every option is one a reader can tap honestly.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `th-core` instead of writing around the gap.

## Inputs

- The decision or curiosity behind the poll
- What the user will do with the result
- Options the user already has in mind, if any

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. State the question so a stranger can vote without context, and make every option a real position somebody holds. A joke option everyone taps teaches nothing.
2. Add one line of stakes: why you are asking, what changes with the answer. Readers vote for authors who visibly use results.
3. Plan the follow-up before posting: the post that reports the result, names the surprise, and asks the next question. A poll without a follow-up is a dead end.
4. Keep the ask single: vote, or reply with your version if none fits. That reply path is where the depth lives.
5. Lint and score the post text; the question carries the hook, so score it with tools/hookscore.py.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The poll question and options, ready to post
- The stakes line and the reply path
- The follow-up post outline that uses the result

## Example

'What eats your Friday? Formatting invoices / Chasing payments / Email / Meetings that should be posts.' Follow-up reports the winner and opens the chain that fixes it.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Options rigged so one answer is obviously correct
- A poll whose result the author ignores
- Asking what the audience wants, then posting the opposite
- Polls as daily filler with no decision behind them

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape Threads or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the post checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
