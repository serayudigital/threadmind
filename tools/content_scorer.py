#!/usr/bin/env python3
"""The seven-dimension score for a Threads draft.

Dimensions and weights live in intelligence/scoring/dimensions.json
and are editable. Brand checks read the machine-readable lines in
shared/brand-memory/voice.md and prohibited-claims.md.

Draft convention: the first line is the hook. Optional lines
"Visual: ..." and "Opening: ..." are read as those parts; the rest
is the post, caption, or script body.

Scores estimate quality against written criteria. They do not predict
reach, engagement, or distribution.

Usage:
    python3 tools/content_scorer.py draft.txt --type post --keywords "contract clause,invoice template"
    python3 tools/content_scorer.py draft.txt --json

Exit code: 1 when a FAIL override trips, 0 otherwise, 2 on no input.
That makes it usable as a gate, not just a report.
"""
import argparse
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DIMS = os.path.join(REPO, "intelligence", "scoring", "dimensions.json")
DEFAULT_BRAND = os.path.join(REPO, "shared", "brand-memory")

FIXES = {
    "promise": "Rewrite the first line as one promise a stranger "
               "understands before the fold: who, what changes, cost.",
    "specificity": "Add the concrete thing: a number, a name, or the "
                   "exact object. Abstract first lines score zero here.",
    "curiosity": "Open a gap the piece closes: name the mistake or the "
                 "missing piece without hiding the topic.",
    "visual_text": "Visual text is six words or fewer and never "
                      "copies the first line. Add a 'Visual:' line.",
    "honesty": "The body must deliver the first line's promise in its "
               "own words. Align the hook with what the piece does.",
    "value": "Add the thing only this piece gives: a demonstration, a "
             "number, a worked example.",
    "clarity": "One idea per section, shorter sentences. A stranger "
               "should be able to repeat the structure back.",
    "originality": "Put the thing only you can say in it: your number, "
                   "your mistake, your position.",
    "structure": "Give it the shape: promise, opening loop, sections "
                 "that escalate, payoff, bridge to the next post.",
    "opening": "Cut the greeting and announcement. The first line "
               "confirms the promise and opens the first loop.",
    "pacing": "Break long unbroken stretches. A change, a screen, a "
              "number, a new angle.",
    "open_loops": "Name something early that resolves later, and make "
                  "sure every loop closes.",
    "payoff": "Deliver the promised thing visibly before the end, in "
              "the form the title promised.",
    "discussion": "Take a point of view somebody would argue with, and "
                  "ask the one question that invites it.",
    "relevance": "Aim at the stated audience in their words, not at "
                 "everyone in the niche.",
    "interaction": "One primary ask, matched to the post's job.",
    "shareability": "Name the one person this is for, inside the piece.",
    "keyword": "Put the words a person types into Threads search in "
               "the first line, and file it under one topic tag.",
    "topic_relevance": "Answer the search phrase in the body, not only "
                       "in the first line.",
    "discoverability": "Move the search phrase into the first line, "
                       "as a sentence.",
    "naturalness": "One topic tag, in the reader's words. Cut the "
                   "hashtag wall; stuffing describes nothing.",
    "voice": "Remove the never-say words and match the voice profile.",
    "consistency": "Fill the brand memory placeholders, or cut the "
                   "sentences that need them.",
    "positioning": "Tie the draft back to the stated position and "
                   "pillars in brand memory.",
    "claims_safety": "Remove the prohibited claim. It is outside the "
                     "approved set.",
    "cta": "Name one clear next step that matches the piece's job.",
    "intent": "Speak to a reader who is deciding, not only browsing: "
              "cost, comparison, or next step.",
    "audience_fit": "Make the ask suit the stated segment, in their words.",
    "path": "Name the path plainly: profile link, pinned post, "
            "or a reply.",
}

GREETINGS = ("hi ", "hello", "hey guys", "welcome", "what's up",
             "just sharing", "announcement", "today we", "today i",
             "good morning", "good afternoon", "good evening")
ASKS = (r"\bfollow\b", r"\breply\b", r"\brepost\b", r"\bquote\b",
        r"\blink in (?:bio|the post)\b", r"\bbuy\b", r"\bshop\b",
        r"\bvote\b", r"\bsave this\b")


def clamp(v):
    return max(0, min(100, round(v)))


def parse_draft(text):
    lines = [ln.rstrip() for ln in text.strip().splitlines() if ln.strip()]
    title = lines[0] if lines else ""
    visual = ""
    opening = ""
    body_lines = []
    for ln in lines[1:]:
        low = ln.lower()
        if low.startswith("visual:"):
            visual = ln.split(":", 1)[1].strip()
        elif low.startswith("opening:"):
            opening = ln.split(":", 1)[1].strip()
            body_lines.append(opening)
        else:
            body_lines.append(ln)
    if not opening and body_lines:
        opening = body_lines[0]
    return title, visual, opening, "\n".join(body_lines)


def machine_list(brand_dir, filename, label):
    path = os.path.join(brand_dir, filename)
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if label.lower() in line.lower():
                m = re.search(r"`([^`]+)`", line)
                if not m:
                    return []
                raw = m.group(1)
                if "{{" in raw:
                    return []
                return [p.strip().strip('"').lower()
                        for p in raw.split(",") if p.strip()]
    return []


def score(text, dims, brand_dir, keywords, draft_type):
    title, visual, opening, body = parse_draft(text)
    full = (title + "\n" + visual + "\n" + body).lower()
    title_words = re.findall(r"[A-Za-z0-9'$%]+", title.lower())
    body_words = re.findall(r"[A-Za-z0-9'$%]+", body.lower())
    sentences = [s for s in re.split(r"[.!?]+", body) if s.strip()]
    sent_lens = [len(s.split()) for s in sentences] or [0]
    hashtags = re.findall(r"#\w+", full)
    asks = sum(1 for pat in ASKS if re.search(pat, full))
    has_number = bool(re.search(r"\d", title))
    greeting = opening.lower().startswith(GREETINGS)
    sections = len(re.findall(r"(?m)^\s*(?:\d{1,2}:[0-5]\d|#+\s)", body))

    prohibited = machine_list(brand_dir, "prohibited-claims.md",
                              "Prohibited phrases")
    never_say = machine_list(brand_dir, "voice.md",
                             "Words I would never say out loud")
    hit_prohibited = [p for p in prohibited if p and p in full]
    hit_never = [p for p in never_say if p and
                 re.search(r"\b" + re.escape(p) + r"\b", full)]
    placeholder = "{{" in text

    title_set = set(title_words) - {"the", "a", "an", "and", "or", "to",
                                    "of", "in", "is", "it", "you", "your"}
    overlap = (len(title_set & set(body_words)) / len(title_set)
               if title_set else 0)
    kw_hits = [k for k in keywords if k and k.lower() in full]
    kw_title = [k for k in keywords if k and k.lower() in title.lower()]

    comp = {}
    comp["promise"] = clamp(
        40 + (25 if 4 <= len(title_words) <= 14 else 0)
        + (20 if has_number else 0)
        + (15 if re.search(r"\byou\b|\byour\b", title.lower()) else 0))
    comp["specificity"] = clamp(
        20 + (45 if has_number else 0)
        + (35 if re.search(r"\b(post|thread|reply|quote|topic|poll|profile|bio|"
                           r"invoice|template|clause|price)\b",
                           title.lower()) else 0))
    comp["curiosity"] = clamp(
        30 + (35 if re.search(r"\b(stop|never|mistake|cost|nobody|secret|"
                              r"wrong|supposed|skips|killing)\b",
                              title.lower()) else 0)
        + (20 if "?" in title else 0)
        + (15 if has_number else 0))
    if not visual:
        comp["visual_text"] = 30
    else:
        tw = visual.split()
        comp["visual_text"] = clamp(
            50 + (30 if len(tw) <= 3 else 0)
            + (20 if visual.lower() not in title.lower() else 0))
    comp["honesty"] = clamp(25 + overlap * 75)

    comp["value"] = clamp(30 + min(40, len(body_words) / 8)
                           + (30 if re.search(r"\d", body) else 0))
    avg_sent = sum(sent_lens) / len(sent_lens)
    comp["clarity"] = clamp(100 - max(0, avg_sent - 14) * 4)
    comp["originality"] = clamp(
        30 + (35 if re.search(r"\bi\b|\bmy\b", body.lower()) else 0)
        + (35 if re.search(r"\d", body) else 0))
    comp["structure"] = clamp(
        35 + min(35, sections * 12)
        + (30 if re.search(r"\b(finally|result|payoff|in the end|"
                           r"that is why)\b", body.lower()) else 0))

    comp["opening"] = 25 if greeting else clamp(
        55 + (45 if set(re.findall(r"[a-z']+", opening.lower()))
               & title_set else 0))
    long_lines = sum(1 for ln in body.splitlines()
                     if len(ln.split()) > 45)
    comp["pacing"] = clamp(90 - long_lines * 20
                            - max(0, avg_sent - 18) * 3)
    comp["open_loops"] = clamp(
        35 + (35 if re.search(r"\b(later|at the end|but first|before "
                              r"that|wait)\b", body.lower()) else 0)
        + (30 if sections >= 2 else 0))
    tail = body.lower()[-600:]
    comp["payoff"] = clamp(
        35 + (40 if re.search(r"\b(result|finally|so the|that is why|"
                              r"the answer)\b", tail) else 0)
        + (25 if overlap > 0.4 else 0))

    comp["discussion"] = clamp(
        35 + (35 if "?" in body else 0)
        + (30 if re.search(r"\b(wrong|disagree|actually|but)\b",
                           body.lower()) else 0))
    comp["relevance"] = clamp(
        45 + (55 * len(kw_hits) / len(keywords) if keywords else 20))
    comp["interaction"] = 100 if asks == 1 else (45 if asks > 1 else 30)
    comp["shareability"] = clamp(
        40 + (35 if re.search(r"\b(repost|quote|send) (?:this|it)\b",
                              body.lower()) else 0)
        + (25 if re.search(r"\bif you\b", full) else 0))

    if keywords:
        comp["keyword"] = clamp(100 * len(kw_hits) / len(keywords))
        comp["discoverability"] = clamp(
            40 + 60 * len(kw_title) / len(keywords))
    else:
        comp["keyword"] = 50
        comp["discoverability"] = 50
    comp["topic_relevance"] = clamp(30 + overlap * 70)
    comp["naturalness"] = clamp(100 - max(0, len(hashtags) - 1) * 30)

    comp["voice"] = 30 if hit_never else 85
    comp["consistency"] = 30 if placeholder else 80
    comp["positioning"] = clamp(45 + (40 if kw_hits else 0)
                                 + (15 if sections else 0))
    comp["claims_safety"] = 0 if hit_prohibited else 95

    comp["cta"] = 95 if asks == 1 else (50 if asks > 1 else 25)
    comp["intent"] = clamp(
        40 + (35 if re.search(r"\b(cost|price|vs|versus|compare|"
                              r"before you)\b", full) else 0)
        + (25 if asks else 0))
    comp["audience_fit"] = comp["relevance"]
    comp["path"] = clamp(
        35 + (40 if re.search(r"\b(pinned post|profile link|link in bio|"
                              r"reply|repost)\b", full) else 0)
        + (25 if asks == 1 else 0))

    dimensions = {}
    weakest = None
    for dim_key, dim in dims["scores"].items():
        components = {}
        dim_total = 0.0
        for comp_key, spec in dim["components"].items():
            value = comp.get(comp_key, 50)
            components[comp_key] = {"label": spec["label"],
                                    "score": value,
                                    "basis": spec["basis"]}
            dim_total += value * spec["weight"]
            if weakest is None or value < weakest["score"]:
                weakest = {"dimension": dim_key, "component": comp_key,
                           "label": spec["label"], "score": value,
                           "fix": FIXES.get(comp_key, "")}
        dimensions[dim_key] = {"label": dim["label"],
                               "weight": dim["weight"],
                               "score": round(dim_total, 1),
                               "components": components}
    if hit_prohibited:
        dimensions["brand"]["score"] = 0
    overall = round(sum(d["score"] * d["weight"]
                        for d in dimensions.values()), 1)

    fails, warnings = [], []
    if placeholder:
        fails.append("unfilled-placeholder: ask for the real value, "
                     "or cut the sentence")
    for p in hit_prohibited:
        fails.append("prohibited-claim: %r is outside the approved set" % p)
    for p in hit_never:
        fails.append("off-voice: %r is on the never-say list" % p)
    if greeting:
        warnings.append("greeting-opener: start at the payoff's doorstep")
    if len(hashtags) > 1:
        warnings.append("topic-tag-stuffing: one topic tag, in the reader's words")

    verdict = "WEAK"
    for name, spec in sorted(dims["verdicts"].items(),
                             key=lambda kv: kv[1]["min"], reverse=True):
        if overall >= spec["min"]:
            verdict = name
            break
    return {
        "type": draft_type,
        "title": title,
        "overall": overall,
        "verdict": verdict,
        "dimensions": dimensions,
        "weakest": weakest,
        "fails": fails,
        "warnings": warnings,
        "note": "Scores estimate quality against written criteria. "
                "They do not predict views or replies.",
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", nargs="?", default="-",
                    help="draft file, or - for stdin")
    ap.add_argument("--type", default="generic",
                    choices=["generic", "post", "thread", "reply", "quote", "visual"])
    ap.add_argument("--keywords", default="",
                    help="comma-separated search phrases")
    ap.add_argument("--brand", default=DEFAULT_BRAND,
                    help="path to the brand-memory directory")
    ap.add_argument("--scores", default="",
                    help="comma-separated dimension keys to score only")
    ap.add_argument("--dimensions", default=DEFAULT_DIMS,
                    help="path to dimensions.json")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = sys.stdin.read() if args.input == "-" else open(
        args.input, encoding="utf-8").read()
    if not text.strip():
        print("nothing to score", file=sys.stderr)
        sys.exit(2)
    with open(args.dimensions, encoding="utf-8") as f:
        dims = json.load(f)
    if args.scores:
        wanted = [s.strip() for s in args.scores.split(",") if s.strip()]
        dims = dict(dims)
        dims["scores"] = {k: v for k, v in dims["scores"].items()
                          if k in wanted}
    keywords = [k.strip() for k in args.keywords.split(",") if k.strip()]
    result = score(text, dims, args.brand, keywords, args.type)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("hook: " + result["title"])
        print("overall %.1f  %s" % (result["overall"], result["verdict"]))
        for key, dim in result["dimensions"].items():
            print("  %-12s %5.1f" % (key, dim["score"]))
            for ckey, c in dim["components"].items():
                print("    %-18s %3d  %s" % (ckey, c["score"], c["basis"]))
        w = result["weakest"]
        print("weakest: %s / %s (%d)" % (w["dimension"], w["component"],
                                         w["score"]))
        print("fix: " + w["fix"])
        for fail in result["fails"]:
            print("FAIL " + fail)
        for warn in result["warnings"]:
            print("WARN " + warn)
        print(result["note"])
    sys.exit(1 if result["fails"] else 0)


if __name__ == "__main__":
    main()
