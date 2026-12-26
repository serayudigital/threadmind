---
name: th-voice
description: Write a voice post script for Threads: a first sentence spoken mid-thought, one story or claim in under a minute of speech, and a written line that carries the searchable words. Use when the user wants to record a voice post, a spoken update, or a story that sounds better said than typed.
---

# th-voice

A voice post is judged before the second sentence, by a listener who cannot skim. It needs a spoken hook, one turn, and a landing - plus written words for everybody who will never press play.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `th-core` instead of writing around the gap.

## Inputs

- The one thing the voice post must land
- The story or moment, in the user's own words
- Target length in seconds, or 'as short as it takes'

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the first sentence as the hook, spoken mid-thought: the confession or the cost first, context after. No 'hey guys', no announcing the topic.
2. One turn only: the moment it changed, the number, the mistake. A voice post with two turns is two voice posts.
3. Time it with tools/beats.py against the target. Long unbroken stretches are where listeners leave; cut or put a change inside them.
4. Write the accompanying text line as if the audio did not exist: searchable words, the claim, and the question. Most readers meet the text, not the voice.
5. Score the script with tools/content_scorer.py --type post and lint the text line with tools/caption_linter.py.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The script, beat by beat, with timing
- The written line that sits with the voice post
- The closing question, spoken and written

## Example

Spoken: 'I billed four hours a week for formatting. Not the work - the formatting. One clause did that.' Then the clause, the fix, and the question. Written line carries 'invoice template' and the topic tag.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A spoken greeting and topic announcement eating the first seconds
- Reading a written post aloud, punctuation and all
- No written line, so search and silent readers get nothing
- Background music or polish used to hide a missing point

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape Threads or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/beats.py                           voice timing and dead stretches
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the post checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
