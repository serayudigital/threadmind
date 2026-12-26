---
name: th-human
description: Run the AI-fingerprint pass on Threads drafts: rhythm, stock phrases, announcement voice, and caption-speak replaced with how a person actually talks in conversation. Use when a draft sounds like AI, sounds like a press release, or the user asks to humanize or make it sound like them.
---

# th-human

Threads readers have a finely tuned ear for generated text, because the whole platform is people talking. This skill removes the fingerprints without sanding off the point.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/brand-memory/examples/rejected-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `th-core` instead of writing around the gap.

## Inputs

- The draft to humanize
- A sample of the user's real writing, if brand memory lacks one
- What must not change: numbers, claims, the question

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/detector.py for the report and tools/humanizer.py for the mechanical pass. Read both; the tools name phrases, the human decides.
2. Fix rhythm by hand: vary sentence length, let one short sentence stand alone, cut the transitions that announce structure instead of having it.
3. Replace announcement voice ('excited to share', 'in today's world') with the concrete thing being announced, said plainly.
4. Check against voice.md: contractions, register, never-say words. A humanized draft in the wrong voice is still wrong.
5. Re-score with tools/content_scorer.py. Humanizing must not soften the claim or move the numbers.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The humanized draft, ready to paste
- The detector report: weakest check and its fix
- Any line changed for meaning, flagged for the user's eye

## Example

'In today's fast-paced world, leveraging robust invoicing systems is crucial' becomes 'I billed four hours a week for formatting. The system was not robust. It was a clause.'

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Adding slang the user would never say to sound casual
- Random typos as a humanity costume
- Smoothing out the opinion until nothing is claimed
- Trusting the tool output without reading it aloud

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape Threads or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/humanizer.py                       the AI-fingerprint pass
tools/detector.py                        the same pass, as a report
shared/knowledge/slop.json               the words that read as AI
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the post checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
