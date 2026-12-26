---
name: th-reply
description: Write replies that build a profile: the missing piece first, credit where due, disagreement without heat, and replies to your own posts that keep the conversation alive. Use when the user wants reply drafts, help answering comments, or a strategy for showing up in other conversations.
---

# th-reply

On Threads, replies are posts. They sit on your profile, they are read by the other author's audience, and a good one outsells a week of standalone posts. This skill treats every reply as publishing.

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

- The post or comment being answered, pasted by the user
- The relationship: follower, stranger, peer, critic
- What the user actually thinks, in their words

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Add the missing piece first: the number, the counterexample, the step they skipped. Agreement alone is a like with extra typing.
2. Credit the original point fairly before extending or correcting it. Readers judge you by how you treat the author.
3. Disagree with the claim, never the person, and leave a door open: one question they can answer without losing face.
4. For replies to your own posts, answer the question behind the question and name the next post only when it truly continues this one.
5. Check every reply as a standalone post: if it were quoted alone, would it still sound like you on a good day? Lint long replies with tools/caption_linter.py.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Reply drafts, ready to paste, in the user's voice
- The one reply to prioritize, and why
- What not to say in this thread, named

## Example

Under a post praising invoice templates: 'The template helped me too. The clause underneath it was the actual fix - four hours a week of formatting lived there.' Credit, addition, no pitch.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Pitching in somebody else's conversation
- Replying to everything with thanks and an emoji
- Winning an argument and losing the audience watching it
- Automated-sounding replies that could sit under any post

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
