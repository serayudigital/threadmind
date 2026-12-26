---
name: th-visual
description: Direct the photo, carousel, or video that sits with a Threads post: one focal point readable at phone size, words on the image that never copy the first line, alt text, and a caption line that starts the conversation the visual cannot. Use when the user has an image, a screenshot, a carousel idea, or asks what the visual should be.
---

# th-visual

On Threads the visual stops the thumb and the words start the conversation. A visual that needs its caption to be understood, or a caption that repeats the visual, wastes both.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `th-core` instead of writing around the gap.

## Inputs

- What the visual shows, or the raw material: photo, screenshot, chart, clip
- The one idea the post must land
- Any words that must appear on the image, exactly

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name the focal point in one phrase. If there are two, the visual is two posts.
2. Write on-image words at six words or fewer, saying what the first line cannot. Score the pairing: visual shows, first line says, neither copies the other.
3. For a carousel, each card carries one step and the last card asks the question. A carousel that is one image sliced into pieces is a thread with worse pacing - use th-thread.
4. Write alt text that describes the image for somebody who cannot see it, including any numbers in it. Alt text is content, not a keyword slot.
5. Lint the caption line with tools/caption_linter.py and score the draft with tools/content_scorer.py --type visual, with a Visual: line naming the on-image words.

## Output

Return the ThreadMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The visual brief: focal point, on-image words, crop notes
- The caption first line that starts the conversation
- Alt text, ready to paste

## Example

Screenshot of an invoice with the formatting line circled. On-image words: '4 HOURS A WEEK'. First line: 'I charged for the formatting, not the work.' Alt text naming the line item and the amount the user supplied.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A stock photo that could sit under any post in the niche
- On-image text that copies the first line word for word
- Screenshots with private names, emails, or numbers left visible
- Ten carousel cards for a three-step idea

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape Threads or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
intelligence/hooks/hook-patterns.json    what kind of hook this surface needs
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the post checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
