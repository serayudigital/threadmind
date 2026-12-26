---
name: th-repurpose
description: Adapt one piece into Threads without copying it raw: an Instagram caption, a video, a newsletter, or a long post becomes a conversation-first post, a thread chain, or a reply ritual, re-hooked for readers who talk back. Use when the user says repurpose, cross-post, turn this into, or brings content from another platform.
---

# th-repurpose

Cross-posting is allowed by the mechanics and punished by the reader. This skill keeps the idea and rewrites the shape: caption becomes claim, announcement becomes question, link dump becomes conversation.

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

- The source piece, pasted or described
- Where it ran and what it earned there, if known
- The Threads job for this version: conversation, depth, proof, or sales

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Extract the one idea and the one real detail. Everything else in the source is packaging for another platform and gets left behind.
2. Choose the Threads shape by the idea, not by the source format: one claim is a post, steps are a chain, a reaction is a quote, a question is a poll.
3. Rewrite the first line as a conversation starter. Delete greeting, hashtag walls, 'link in bio' as the whole point, and any line that only made sense under a photo.
4. Add what Threads readers give back: the answerable question, and a reply plan for the first responses.
5. Lint and score the result as its own piece. If it still reads like a caption, it is not done.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The Threads version, ready to paste, in its chosen shape
- What was cut from the source, and why
- The reply plan for the first responses

## Example

An Instagram caption about an invoice template becomes a post: 'I charged for the formatting, not the work.' The photo's job is done by the number, the hashtag wall becomes one topic tag, and the caption's link becomes a question first.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Pasting the caption and calling it a strategy
- Bringing over platform slang the Threads reader does not use
- The same post on every platform on the same day, word for word
- Repurposing a flop without changing the hook that flopped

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
