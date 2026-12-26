---
name: th-mention
description: Join other people's Threads conversations well: choosing which posts to reply to or quote, mentioning accounts with credit and consent, and being a good guest whose profile earns the visit. Use when the user wants visibility in their niche, collaborations, shout-outs, or to mention or tag somebody.
---

# th-mention

Visibility on Threads is mostly earned in other people's replies. This skill picks the right rooms, adds something real, and mentions people the way you would introduce them in person.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `th-core` instead of writing around the gap.

## Inputs

- The niche conversations the user wants to join
- Accounts already followed or admired, from brand memory
- Any planned mention, quote, or shout-out, and why

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Choose rooms by audience fit, not size: a mid-size conversation of your exact readers beats a huge one of strangers.
2. Enter with the missing piece, per th-reply. The profile visit is earned by the reply, never asked for in it.
3. Mention only who is actually involved, with credit for their work. Tagging for reach reads as spam and the tagged account knows it.
4. For shout-outs, say specifically what they do well and for whom. A list of handles with no reasons is a directory nobody reads.
5. Track what worked in the swipe file: which rooms sent profile visits and follows, from the user's own numbers.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The shortlist of conversations to join, with entry replies drafted
- Mention and quote drafts with credit lines
- The shout-out text, specific per account

## Example

Joining three freelancing conversations with the clause detail each thread lacked; mentioning the template author once, with credit, in the post that uses their template.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Tagging big accounts hoping for a repost
- Drive-by pitches dressed as replies
- Shout-out lists with no specific praise
- Joining arguments for visibility and inheriting the hostility

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape Threads or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/swipe.py                           the ranked research file
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the post checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
