---
name: th-community
description: Build community on Threads through conversation rituals: recurring questions, reply habits, welcoming new followers, and norms that keep disagreement kind. Use when the user wants community, more conversation, loyal readers, or help with a quiet or hostile replies tab.
---

# th-community

Threads has no group room to moderate; community here is a pattern of conversations people recognize and return to. This skill designs the rituals and the norms behind them.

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

- Who the community is for, in one sentence
- Current rhythm: posts, replies, rituals already running
- Any friction: spam, bait, arguments, silence

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name the ritual: a recurring question, a weekly thread, a reply habit readers can predict. Community is recognition plus return.
2. Write the norms in plain words for the pinned post: what gets answered, what gets ignored, how disagreement works here.
3. Plan the author's presence: which conversations to join daily, which of your own questions get a follow-up reply, how new followers are welcomed without a sales pitch.
4. Design for the quiet majority: questions a lurker can answer in three words before they ever write a paragraph.
5. Review monthly against the user's own numbers: reply depth and returning names, not follower count alone.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The ritual design: name, cadence, shape, first three prompts
- The norms text for the pinned post
- The weekly conversation rhythm, posts and replies together

## Example

Friday Invoice Autopsy becomes the ritual: readers bring one line item, the author replies to every one with the clause to check. Norms pinned: numbers welcome, pitches are not.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Calling followers a community while only broadcasting
- Rituals that need the author online all day
- Feeding bait and arguments because they inflate replies
- Welcoming new followers with an offer instead of a conversation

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
