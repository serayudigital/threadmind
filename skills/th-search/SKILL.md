---
name: th-search
description: Make Threads posts findable: search phrases as plain language in the first line, the one topic tag, bio vocabulary, and replies that carry the same words. Use when the user asks about search, discovery, SEO on Threads, or why good posts are not found.
---

# th-search

Discovery on Threads is a reader typing words and browsing a topic. This skill puts the reader's words where readers and search actually look, without stuffing.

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

- The post, profile, or topic area to make findable
- Words the audience types, from brand memory or the user
- Current bio and recent topic tags

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. List the phrases a reader types for this problem, in their words. Brand vocabulary is not search vocabulary.
2. Place the main phrase in the first line as a sentence, the topic in the one tag, and the same words in bio and pinned post so the profile confirms the topic.
3. Treat replies as searchable posts: the missing-piece reply carries the phrase naturally or not at all.
4. Lint with tools/caption_linter.py --keywords and fix any phrase that only exists inside a tag.
5. Say plainly what is not known: nobody outside the platform knows its weights, and this skill does not claim them.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The phrase set, ranked by reader language
- First line, topic tag, and bio edits carrying them
- The linter result proving placement

## Example

'Invoice template' in the first line, Freelancing as the tag, bio naming invoice autopsies. The phrase a freelancer types is present in all three places a reader checks.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Keyword stuffing dressed as optimization
- Hashtag walls where one topic tag belongs
- Claiming ranking factors nobody outside Threads knows
- Optimizing posts while the bio contradicts the topic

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
tools/caption_linter.py                  the post checks
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the post checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
