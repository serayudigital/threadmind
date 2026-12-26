---
name: th-brand
description: Keep brand identity and voice consistent across Threads posts and replies: pillars, position, and the words this profile uses and never uses, written back into brand memory. Use when the user asks about voice, positioning, consistency, or when drafts keep drifting off-brand.
---

# th-brand

Consistency on Threads is judged across posts and replies together. This skill holds the position steady and writes decisions back into brand memory so the next skill inherits them.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `th-core` instead of writing around the gap.

## Inputs

- The drift or decision to settle: voice, pillar, position, or claim
- Recent posts and replies that show the current state
- Anything the user wants to stop saying or start saying

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Compare recent posts and replies against voice.md and positioning.md. Name the drift with examples, not adjectives.
2. Decide the smallest rule that fixes it: a never-say word, a pillar boundary, a claim that needs proof before it ships.
3. Write the decision into the brand memory file it belongs to, in the machine-readable line where one exists, so tools/content_scorer.py enforces it.
4. Rewrite one drifting post under the new rule as proof the rule works.
5. Check the pillars still map to a small set of recurring topic tags, per th-topic.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The drift report with examples
- The brand memory edits, ready to save
- One rewritten post proving the rule

## Example

Replies had drifted into pitch voice while posts stayed generous. Rule written to voice.md: never pitch in another account's conversation; the scorer now fails drafts that do.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Rebranding by mood, weekly
- Voice rules nobody can check in a draft
- Decisions kept in chat instead of written to brand memory
- Consistency used as a reason to never test a new format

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
