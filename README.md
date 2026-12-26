<p align="center">
  <img src="assets/threadmind.png" alt="ThreadMind - Threads intelligence &amp; agent skills" width="100%">
</p>

# ThreadMind

**Threads intelligence & agent skills.**

A Threads content toolkit that scores what it produces. Not a
generator that hands you a post - a set of skills that hand you a
draft, the scores that say where it is weak, and the one thing to
fix next. Built for conversation: first lines strangers can answer,
replies that build a profile, and threads people finish.

Built by [Serayu Digital](https://serayudigital.com/).

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/serayudigital)

---

## What makes it different

3 things, and they are the reason this exists rather than another
prompt collection.

### Brand Memory

11 files in `shared/brand-memory/` hold who you are, who you talk
to, what you sell, what you may not claim, and what your good posts
looked like.

Every skill reads them. The result is that no skill ever asks "who
is this profile for?" twice, and that a post, a reply, and an offer
sound like the same person.

### The Intelligence Layer

Content is scored on **7 independent dimensions** - Hook, Content,
Conversation, Engagement, Discovery, Brand, Conversion - each broken
into weighted components. Conversation is this platform's retention:
replies, replies to replies, and threads people finish.

Every score comes with the weakest component named, a concrete fix
for it, and a revised version of that one component. Not a total
number and a shrug.

The criteria live in `intelligence/scoring/dimensions.json` and you
can edit them. The score is only as good as the criteria behind it.

Around that sit 5 more specs, one per layer - `intelligence/hooks/`,
`intelligence/retention/`, `intelligence/seo/`,
`intelligence/trends/` and `intelligence/performance/`. Each one
holds the reasoning for a decision a skill has to make: what kind
of first line starts a conversation, what deepens it, where the
searchable words and the one topic tag go, how a trend decays, and
what a repost actually means compared to a like.

### It reads your own numbers back

2 tools take the tables you fill in by hand and give them back as a
decision. `analytics.py` reads your post metrics - views, likes,
replies, reposts, clicks - and answers which format earns the most
conversation per view, which lever your content is not pulling, and
whether a higher hook score actually paid off **for you**.
`trend_analyzer.py` ranks the trends you collected against crowding,
freshness, momentum and pillar fit, and names the one worth joining.

Neither has a benchmark in it, because there is no published
benchmark for a good reply rate in your niche. Both compare your
rows to each other and tell you when the sample is too small to
conclude anything.

### The Quality Control Pipeline

7 stages, every time: Input & Context, Research, Generation,
Scoring, Optimization, Validation, Final Output.

The stages with a tool behind them use the tool. The scoring stage
is not optional and the validation stage can fail a draft.

---

## Install

```bash
/plugin marketplace add serayudigital/threadmind
/plugin install threadmind@serayu-mind
```

Or clone and point Claude Code at it:

```bash
git clone https://github.com/serayudigital/threadmind
```

Then set up your brand memory - ten minutes, and it is the
difference between content you publish and content you rewrite:

```
shared/brand-memory/identity.md
shared/brand-memory/voice.md
shared/brand-memory/audience.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
```

Every field is a `{{placeholder}}` until you fill it. An unfilled
file is treated as unset rather than guessed at.

---

## The skills

24 skills: one orchestrator, 23 specialists.

### The orchestrator

| Skill | What it does |
| --- | --- |
| `th-core` | Routes any request to the right specialist, holds the shared context, runs the QC pipeline |

### Content

| Skill | What it does |
| --- | --- |
| `th-post` | Short post that starts a conversation, scored |
| `th-thread` | Multi-post chain where every post earns the next tap |
| `th-quote` | Quote post: your line as headline, their post as evidence |
| `th-visual` | Photo, carousel and video direction, alt text included |
| `th-voice` | Voice post script with a written line that carries search |
| `th-repurpose` | One piece adapted for conversation, never copied raw |

### Strategy and research

| Skill | What it does |
| --- | --- |
| `th-plan` | Content plan with a first line and a reply plan per slot |
| `th-series` | Named series: promise, part order, recurring shape |
| `th-topic` | The one topic tag and the searchable words, in reader language |
| `th-research` | Research from your own collected posts, ranked by outlier |
| `th-trend` | Trend judgment: type, decay, pillar fit, honest version |

### Engagement

| Skill | What it does |
| --- | --- |
| `th-reply` | Replies that build a profile, in your voice |
| `th-community` | Conversation rituals, norms, and a replies tab worth reading |
| `th-poll` | Polls and questions whose options are the content |
| `th-mention` | Joining other conversations well, mentions with credit |

### Brand and optimization

| Skill | What it does |
| --- | --- |
| `th-human` | The AI-fingerprint pass - rhythm, structure, stock phrases |
| `th-profile` | Profile audit against a weighted rubric, ranked repairs |
| `th-brand` | Brand identity and voice consistency in brand memory |
| `th-search` | Threads search words as plain language, never stuffed |
| `th-offer` | Offer and affiliate posts with disclosure, without promises |
| `th-audit` | Performance and content diagnosis, ranked repairs |
| `th-analytics` | Your numbers in, one recommendation out |
| `th-experiment` | One-variable experiments judged on your own baseline |

---

## The tools

All local, all Python, no network, no API key. They run on your
machine and the data never leaves it. 9 Python tools:

```bash
# the seven-dimension score
python3 tools/content_scorer.py draft.txt --type post --keywords "invoice template,formatting"

# first lines, ranked
python3 tools/hookscore.py hooks.txt

# the post checks: length, one topic tag, asks, bait
python3 tools/caption_linter.py post.txt

# the AI-fingerprint pass
python3 tools/humanizer.py draft.txt
python3 tools/detector.py draft.txt

# chain pacing for a thread or voice post
python3 tools/beats.py thread.txt --target 120

# the ranked research file
python3 tools/swipe.py captured.tsv

# your own post metrics, read back
python3 tools/analytics.py posts.tsv

# the trends you collected, ranked
python3 tools/trend_analyzer.py trends.tsv --pillars "education,systems"
```

`content_scorer.py` exits non-zero when a draft trips a FAIL
override - an unfilled placeholder, a prohibited claim, an
off-limits word. That makes it usable as a gate, not just a report.

---

## Tests

```bash
python tests/test_tools.py
```

62 tests over the 9 tools and the pack itself: every tool runs,
every skill's frontmatter parses, every `tools/` path a skill names
exists, every `intelligence/` layer has a spec, and the FAIL
overrides actually fail. No dependencies beyond the standard
library.

---

## What this will not do

Being straight about the edges matters more than the feature list.

- **It does not predict performance.** Every score estimates
  quality against written criteria. The tools are checklists with
  weights: they are good at killing weak first lines and drafts,
  and they cannot tell you which of two good posts wins. Nothing
  that reads text can, because that is decided by your timing,
  your audience, and who Threads shows it to.
- **It does not fabricate.** No invented metrics, clients, revenue,
  or credentials under your name. Not even as a placeholder that
  looks plausible. If a number is needed and you did not supply
  it, the draft ships with `{{your number}}` in it and a flag.
- **It does not scrape Threads.** No scraping, no automation, no
  access to a private account. The research skills work from posts
  you collect yourself.
- **It does not post.** It produces drafts and scores. You publish.
- **It does not promise a result.** It measures, and it tells you
  what it measured.

---

## Repository layout

```
serayudigital/threadmind/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── assets/                      images used by this README
├── skills/                      23 specialists + th-core as the orchestrator
│   ├── th-core/                 the orchestrator
│   ├── th-post/  th-thread/  th-quote/  th-visual/
│   ├── th-voice/ th-plan/  th-human/  th-profile/
│   ├── th-reply/ th-community/ th-poll/  th-repurpose/ th-audit/
│   └── th-research/ th-trend/ th-search/ th-brand/ th-topic/
│       th-mention/ th-series/ th-offer/ th-experiment/ th-analytics/
├── intelligence/
│   ├── scoring/                 the scoring spec, editable
│   ├── hooks/                   what kind of first line starts a conversation
│   ├── retention/               what deepens a conversation
│   ├── seo/                     where the searchable words go
│   ├── trends/                  what a trend is and how it decays
│   └── performance/             what each metric actually means
├── shared/
│   ├── brand-memory/            11 files, yours to fill
│   ├── knowledge/               hook formulas, AI-slop lexicon, profile rubric
│   ├── guidelines/              platform facts and the writing rules
│   ├── templates/               brief, receipt, hook bank
│   └── state/                   runtime output: swipe, plan, log
├── tools/                       9 Python tools
├── tests/                       one suite, every tool and every skill
└── LICENSE
```

---

## License

MIT. See [LICENSE](LICENSE).

> Developed by Serayu Digital
> Smarter Agents. Better Social Media.
