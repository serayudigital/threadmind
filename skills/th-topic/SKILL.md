---
name: th-topic
description: Choose the one topic tag and the searchable words for a Threads post: the topic a reader actually browses, in their vocabulary, matched to the pillars without stuffing. Use when the user asks which topic tag, how to be found, why a post was not discovered, or wants a tag strategy across posts.
---

# th-topic

Threads gives a post one topic tag. That scarcity is the strategy: the tag files the post where browsers of that topic will meet it, and the first line carries the words searchers type.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/positioning.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `th-core` instead of writing around the gap.

## Inputs

- The post or draft, or the topic area
- The pillars from brand memory
- Tags already used recently, if known

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. List candidate topics in the reader's words, not the brand's. 'Freelancing' is a topic; your product name is not.
2. Pick the one topic whose browsers are the audience for this post. A bigger topic with the wrong browsers loses to a smaller one with the right ones.
3. Check consistency across the profile: a profile that files under a new topic every post teaches nobody where it belongs. Pillars map to a small set of recurring tags.
4. Put the search phrase in the first line as plain language; the tag supports it, never replaces it.
5. Lint with tools/caption_linter.py --keywords to prove the phrase and the single tag are both present.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The chosen topic tag and the two runners-up, with reasons
- The search phrase for the first line
- The recurring tag set for the profile's pillars

## Example

For the invoice post: tag Freelancing over Business, because the browsers are freelancers with invoices. Search phrase 'invoice template' sits in the first line, not only in the tag.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A hashtag wall imported from Instagram habits
- Tagging the biggest topic instead of the right browsers
- A new tag every post, so the profile belongs nowhere
- Brand words as tags nobody browses

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape Threads or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
intelligence/seo/seo-rules.json          where the searchable words go
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the post checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
