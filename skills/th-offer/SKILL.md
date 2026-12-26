---
name: th-offer
description: Write offer and affiliate posts for Threads honestly: the problem first, the product as one answer, disclosure in plain words, one link path, and no promised results. Use when the user wants to sell, share an affiliate link, launch something, or write a post with a link that does not read as an ad break.
---

# th-offer

Threads readers follow people, not storefronts. An offer post earns its link by being a good post first: problem, proof, honest limits, then the path.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `th-core` instead of writing around the gap.

## Inputs

- The product or affiliate offer, with real price and terms
- The user's own experience with it, including limits
- Disclosure wording the user is comfortable publishing

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Open with the problem in the reader's words, not the product name. The first line must work for somebody who never clicks.
2. Show the proof the user actually has: their number, their before and after, flagged if unproven. No borrowed results.
3. Disclose the relationship in plain words inside the post, not buried: affiliate, own product, or gifted. Honesty is the conversion strategy here.
4. One link path, named for what it is. The conversation continues in the replies; answer questions there instead of repeating the link.
5. Score with tools/content_scorer.py and check every claim against prohibited-claims.md before it ships.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The offer post, ready to paste, disclosure included
- The reply plan for price and skepticism questions
- Claims removed or flagged, listed

## Example

'I billed four hours a week for formatting. The template that ended it is mine, it costs what the user states, and the clause matters more than the template.' Link once, disclosure in the open.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- An ad break in a conversation feed, link first and value never
- Undisclosed affiliate links
- Promised results the user has not seen themselves
- Repeating the link in every reply instead of answering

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
