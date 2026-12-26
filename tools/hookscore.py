#!/usr/bin/env python3
"""Score Threads first lines on five properties.

A checklist with weights, not a prediction. It kills weak titles and
openings; it does not pick winners among good ones. Every score names
its weakest property and a concrete fix.

Usage:
    python3 tools/hookscore.py titles.txt
    python3 tools/hookscore.py --hook "Stop announcing. Post the thing"
    python3 tools/hookscore.py titles.txt --json

Exit code: 0 when the best hook scores 70 or more, 1 below that,
2 when there is nothing to score.
"""
import argparse
import json
import re
import sys

GREETINGS = ("hi ", "hello", "hey guys", "welcome", "what's up", "whats up",
             "in this post", "today we", "today i")
STAKES = ("stop", "never", "mistake", "cost", "lose", "lost", "wrong", "fail",
          "flop", "kill", "killing", "waste", "wasted", "before", "secret",
          "nobody", "warning", "do not", "don't", "supposed", "actually",
          "nobody tells", "skips", "die", "dies", "dead", "broke", "avoid")
IMPERATIVES = ("stop", "watch", "change", "fix", "check", "do", "never",
               "try", "use", "cut", "start", "bring", "read")
CONCRETE = ("post", "posts", "thread", "reply", "replies", "quote",
            "topic", "profile", "bio", "poll",
            "script", "minute", "minutes", "second", "seconds", "hour",
            "hours", "day", "days", "week", "month", "year", "invoice",
            "price", "template", "section", "reply", "repost", "follower",
            "view", "views", "click", "retention", "publish")

FIXES = {
    "length": "Cut it to one breath: a first line a stranger can answer "
              "in one glance, without context.",
    "specificity": "Add the concrete thing: a number, a name, or the "
                   "exact object. Abstract words score zero here.",
    "stakes": "Name what is at stake: the cost, the mistake, or the "
              "thing the reader is doing wrong.",
    "frontload": "Move the payload word to the front. The deciding word "
                 "cannot sit in position nine.",
    "address": "Aim it at one reader: 'you', 'your', or an imperative "
               "that names their situation.",
}


def words_of(text):
    return re.findall(r"[A-Za-z0-9'$%]+", text.lower())


def score_hook(text):
    text = text.strip()
    words = words_of(text)
    lower = text.lower()
    props = {}

    n = len(words)
    if n == 0:
        length = 0
    elif 5 <= n <= 12:
        length = 100
    elif 3 <= n < 5 or 12 < n <= 15:
        length = 70
    elif n < 3:
        length = 40
    else:
        length = 35
    props["length"] = {"score": length,
                       "note": "%d words" % n}

    has_number = bool(re.search(r"\d", text))
    has_money = "$" in text or bool(re.search(r"\b\d+\s*(%|percent)\b", lower))
    concrete = [w for w in words if w in CONCRETE]
    if has_money:
        spec, note = 100, "a figure with a unit"
    elif has_number and concrete:
        spec, note = 95, "a number and a concrete noun"
    elif has_number:
        spec, note = 80, "a number, but no concrete noun"
    elif concrete:
        spec, note = 60, "concrete noun, no number"
    else:
        spec, note = 20, "abstract: no number, no concrete noun"
    props["specificity"] = {"score": spec, "note": note}

    stake_hits = [s for s in STAKES if s in lower]
    if len(stake_hits) >= 2:
        stakes, note = 100, "stakes named: " + ", ".join(stake_hits[:3])
    elif len(stake_hits) == 1:
        stakes, note = 75, "one stake word: " + stake_hits[0]
    elif "?" in text:
        stakes, note = 55, "a question, but nothing at stake"
    else:
        stakes, note = 25, "nothing at stake"
    props["stakes"] = {"score": stakes, "note": note}

    payload_at = None
    for i, w in enumerate(words):
        if re.search(r"\d", w) or w in STAKES or w in CONCRETE:
            payload_at = i
            break
    if payload_at is None:
        front, note = 20, "no payload word found"
    elif payload_at <= 2:
        front, note = 100, "payload at word %d" % (payload_at + 1)
    elif payload_at <= 5:
        front, note = 70, "payload at word %d" % (payload_at + 1)
    else:
        front, note = 35, "payload buried at word %d" % (payload_at + 1)
    props["frontload"] = {"score": front, "note": note}

    if re.search(r"\byou\b|\byour\b", lower):
        address, note = 100, "speaks to the reader"
    elif words and words[0] in IMPERATIVES:
        address, note = 90, "imperative opener (%s)" % words[0]
    elif re.search(r"\bi\b|\bmy\b|\bme\b", lower):
        address, note = 70, "first person, no reader named"
    else:
        address, note = 35, "third person, nobody in the room"
    props["address"] = {"score": address, "note": note}

    weights = {"length": 0.20, "specificity": 0.25, "stakes": 0.25,
               "frontload": 0.20, "address": 0.10}
    total = sum(props[k]["score"] * weights[k] for k in weights)
    greeting = lower.startswith(GREETINGS)
    if greeting:
        total = min(total, 25)
    weakest = min(props, key=lambda k: props[k]["score"])
    return {
        "hook": text,
        "score": round(total, 1),
        "greeting_opener": greeting,
        "properties": props,
        "weakest": weakest,
        "fix": ("Cut the greeting and start at the promise."
                if greeting else FIXES[weakest]),
    }


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", nargs="?", default="-",
                    help="file with one first line per line, or -")
    ap.add_argument("--hook", help="score a single hook given on the command line")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.hook:
        hooks = [args.hook]
    else:
        hooks = [ln.strip() for ln in read_input(args.input).splitlines()
                 if ln.strip()]
    if not hooks:
        print("nothing to score", file=sys.stderr)
        sys.exit(2)

    ranked = sorted((score_hook(h) for h in hooks),
                    key=lambda r: r["score"], reverse=True)
    if args.json:
        print(json.dumps(ranked, indent=2))
    else:
        for r in ranked:
            print("%5.1f  %s" % (r["score"], r["hook"]))
            for name, p in r["properties"].items():
                print("       %-12s %3d  %s" % (name, p["score"], p["note"]))
            print("       weakest: %s - %s" % (r["weakest"], r["fix"]))
            print()
        print("Scores estimate quality against written criteria. "
              "They do not predict views.")
    sys.exit(0 if ranked[0]["score"] >= 70 else 1)


if __name__ == "__main__":
    main()
