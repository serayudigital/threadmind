---
name: th-post
description: Write a short Threads post that starts a conversation: a first line that is a claim, a question, or a scene a stranger can answer, one idea, one topic tag, and one answerable question. Use when the user wants a text post, asks what to post today, or has a thought that needs shaping before it is published.
---

# th-post

A Threads post is read between other people's conversations, on a phone, with the reply button one thumb away. This skill writes posts built for that moment: the first line starts something, the body pays it off fast, and the ending hands the reader one easy way in.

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

- The topic and the one idea the post must land
- The job: conversation, depth, proof, community, or sales - pick one
- Any real detail only the user has: a number, a name, a moment
- The one topic tag a reader would browse for this, or none yet

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write three first lines before writing the post: a confession, a cost, and a contradiction. Score them with tools/hookscore.py and keep the winner. No greeting, no announcement, no 'just sharing'.
2. Pay part of the promise in the second line. Background goes after the reader cares, or nowhere. If the idea needs more than one screen, it is a thread - hand it to th-thread instead of cramming.
3. Put the searchable words in the first line as plain language, and attach exactly one topic tag in the reader's words. A hashtag wall is another platform's habit.
4. End with one question a stranger can answer in one line from their own experience. 'What do you think?' is not a question, it is a shrug.
5. Lint with tools/caption_linter.py and score with tools/content_scorer.py --type post. Fix the weakest component, then re-run.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Three scored first lines and the winner
- The post, ready to paste, with its one topic tag named
- The closing question, and why a stranger can answer it
- The one ask, named

## Example

First line: 'I charged for the formatting, not the work. Four hours a week of it.' Then three short lines on the clause that caused it, the template that ended it, topic tag Freelancing, and one question: 'What line on your invoice would embarrass you if a client read it closely?'

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Starting with a greeting, a date, or an announcement of the topic
- A caption copied from Instagram, written for a photo that is not here
- Three ideas and two asks, so the reader answers none of them
- A hashtag wall where one topic tag belongs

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
