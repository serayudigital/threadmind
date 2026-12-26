---
name: th-quote
description: Write a quote post that adds a headline to somebody else's post: your line as the claim, their post as the evidence, credit kept, and a question that turns their audience into a conversation. Use when the user wants to quote, react to, agree with, or respectfully push back on a post they found.
---

# th-quote

A quote post is two voices in one frame. Yours is read first and judged harder, because the quoted author did the original work. This skill makes your line earn its place on top.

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

- The post being quoted, pasted or described by the user
- Your honest reaction: agree, extend, correct, or translate for your audience
- What your readers get that the original audience did not

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read the quoted post for its actual claim, not its vibe. If you cannot state their point fairly in one line, you are not ready to quote it.
2. Write your line as the headline: the thing only you can add - your number, your counterexample, your translation for your niche. 'This.' and 'So true' add nothing and read as farming.
3. Credit stays visible and unedited. Never quote to mock a small account for your audience's amusement; that is a reputation cost, not content.
4. End with the question their post raises for your readers, answerable in one line.
5. Score with tools/content_scorer.py --type quote and lint with tools/caption_linter.py. Check the draft still works if the quoted post is deleted: your line should carry a thought, not just point.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Your quote line, ready to paste
- The fair one-line summary of their claim, for your own check
- The closing question

## Example

Quoting a post about invoice templates: 'The template is not the fix. The clause is. Mine cost me four hours a week until I read it.' Then the question: 'Which clause in your contract have you never actually read?'

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Quoting to dunk, especially downward at a smaller account
- A reaction with no added thought, hoping their audience rubs off
- Misstating their claim to make your reply look smarter
- Quoting your own post repeatedly instead of writing the next one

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
