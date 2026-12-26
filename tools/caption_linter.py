#!/usr/bin/env python3
"""Lint a Threads post or thread chain.

Checks the first line, the length of each post in the chain, the one
topic tag, mentions, links, asks, engagement bait phrasing, search
phrases as plain language, and placeholders. These are this pack's
writing rules, not platform rules, except the shape they assume: one
topic tag per post, and a post that fits before it must split.

Draft convention: posts in a chain are separated by a blank line.
A single post is one block.

Usage:
    python3 tools/caption_linter.py post.txt
    python3 tools/caption_linter.py post.txt --keywords "invoice template"
    python3 tools/caption_linter.py post.txt --json

Exit code: 0 only when the verdict is READY, 1 otherwise, 2 on no input.
"""
import argparse
import json
import re
import sys

MAX_POST_CHARS = 500

ASKS = {
    "follow": r"\bfollow\b",
    "reply": r"\breply\b",
    "comment": r"\bcomment\b",
    "repost": r"\brepost\b",
    "share": r"\bshare\b",
    "vote": r"\bvote\b",
    "buy/shop": r"\b(?:buy|shop|order|get yours)\b",
    "link in bio": r"\blink in (?:bio|the post)\b",
    "tag": r"\btag\b",
}
BAIT = (r"\btag (?:a friend|someone) (?:to win|for a chance)\b",
        r"\blike and (?:repost|share) to win\b",
        r"\brepost (?:this )?or (?:bad luck|you don'?t care)\b",
        r"\breply (?:yes|amen) if\b",
        r"\bfollow (?:me )?for (?:more|daily)\b")


def check(name, status, detail, fix=""):
    return {"name": name, "status": status, "detail": detail, "fix": fix}


def lint(text, keywords):
    checks = []
    body = text.strip()
    lines = [ln.rstrip() for ln in body.splitlines()]
    lower = body.lower()
    first = lines[0] if lines else ""
    posts = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]

    if "{{" in body:
        checks.append(check("placeholder", "FAIL",
                            "an unfilled {{placeholder}} is still in the text",
                            "Ask for the real value, or cut the sentence."))
    else:
        checks.append(check("placeholder", "PASS", "no placeholders"))

    if len(first) < 20:
        checks.append(check("first_line", "WARN",
                            "first line is %d characters" % len(first),
                            "The first line is the audition: a claim, a "
                            "question, or a scene, as a sentence."))
    elif len(first) > 160:
        checks.append(check("first_line", "WARN",
                            "first line is %d characters" % len(first),
                            "One hook sentence, then a line break."))
    else:
        checks.append(check("first_line", "PASS",
                            "first line is %d characters" % len(first)))

    over = [len(p) for p in posts if len(p) > MAX_POST_CHARS]
    if over:
        checks.append(check("post_length", "FAIL",
                            "%d post(s) over %d characters (longest %d)"
                            % (len(over), MAX_POST_CHARS, max(over)),
                            "Split it into a thread chain, one step "
                            "per post, separated by a blank line."))
    else:
        checks.append(check("post_length", "PASS",
                            "%d post(s), longest %d characters"
                            % (len(posts), max(len(p) for p in posts))))

    walls = [p for p in posts if len(p.split()) > 90]
    if walls:
        checks.append(check("paragraphs", "WARN",
                            "%d post(s) over 90 words" % len(walls),
                            "One idea per post. Cut, or split the chain."))
    else:
        checks.append(check("paragraphs", "PASS", "no wall-of-text posts"))

    tags = re.findall(r"#\w+", body)
    if len(tags) > 1:
        checks.append(check("topic_tag", "FAIL",
                            "%d tags: %s" % (len(tags), ", ".join(tags)),
                            "One topic tag per post, in the reader's "
                            "words. Cut the wall."))
    elif len(tags) == 1:
        checks.append(check("topic_tag", "PASS", "one topic tag: " + tags[0]))
    else:
        checks.append(check("topic_tag", "WARN", "no topic tag",
                            "File it under the one topic a reader "
                            "would browse for this."))

    mentions = re.findall(r"@\w+", body)
    if len(mentions) > 3:
        checks.append(check("mentions", "WARN",
                            "%d mentions" % len(mentions),
                            "Mention who is actually involved, "
                            "nobody for reach."))
    else:
        checks.append(check("mentions", "PASS",
                            "%d mentions" % len(mentions)))

    links = re.findall(r"https?://\S+", body)
    if len(links) > 1:
        checks.append(check("links", "WARN", "%d links" % len(links),
                            "One path per post. Cut links nobody clicks."))
    else:
        checks.append(check("links", "PASS", "%d links" % len(links)))

    bait = [p for p in BAIT if re.search(p, lower)]
    if bait:
        checks.append(check("engagement_bait", "FAIL",
                            "bait phrasing present",
                            "Ask a real question instead of "
                            "renting engagement."))
    else:
        checks.append(check("engagement_bait", "PASS",
                            "no bait phrasing"))

    found_asks = [name for name, pat in ASKS.items()
                  if re.search(pat, lower)]
    if len(found_asks) > 1:
        checks.append(check("asks", "WARN",
                            "%d asks: %s" % (len(found_asks),
                                             ", ".join(found_asks)),
                            "One primary ask per post. Two asks "
                            "is the same as none."))
    elif len(found_asks) == 1:
        checks.append(check("asks", "PASS", "one ask: " + found_asks[0]))
    else:
        checks.append(check("asks", "WARN", "no ask found",
                            "Name the one next step, usually a reply "
                            "to one answerable question."))

    text_without_tags = re.sub(r"#\w+", "", lower)
    for kw in keywords:
        kw = kw.strip().lower()
        if not kw:
            continue
        if kw in text_without_tags:
            where = "first line" if kw in first.lower() else "body"
            checks.append(check("keyword:" + kw, "PASS",
                                "present as plain language (%s)" % where))
        elif kw.replace(" ", "") in lower.replace(" ", ""):
            checks.append(check("keyword:" + kw, "WARN",
                                "present only inside a tag or split up",
                                "Write the phrase as a sentence a "
                                "person would type."))
        else:
            part = [w for w in kw.split() if w in text_without_tags]
            if part:
                checks.append(check("keyword:" + kw, "WARN",
                                    "partly present: " + ", ".join(part),
                                    "Use the whole phrase once, naturally."))
            else:
                checks.append(check("keyword:" + kw, "FAIL",
                                    "search phrase missing",
                                    "Put the words a person types in "
                                    "the first line."))

    if re.search(r"\b(guaranteed|get rich|number one in the world)\b",
                 lower):
        checks.append(check("claims", "FAIL",
                            "a prohibited-style claim is present",
                            "Remove it. See prohibited-claims.md."))
    else:
        checks.append(check("claims", "PASS",
                            "no prohibited-style claim"))

    fails = [c for c in checks if c["status"] == "FAIL"]
    warns = [c for c in checks if c["status"] == "WARN"]
    verdict = "FAIL" if fails else ("REVISE" if warns else "READY")
    weakest = (fails + warns)[0] if (fails or warns) else None
    return {"verdict": verdict, "checks": checks,
            "weakest": weakest["name"] if weakest else None,
            "fix": weakest["fix"] if weakest else "Ready to publish."}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", nargs="?", default="-",
                    help="post file, or - for stdin")
    ap.add_argument("--keywords", default="",
                    help="comma-separated search phrases you want "
                         "to be found for")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = sys.stdin.read() if args.input == "-" else open(
        args.input, encoding="utf-8").read()
    if not text.strip():
        print("nothing to lint", file=sys.stderr)
        sys.exit(2)
    result = lint(text, args.keywords.split(",") if args.keywords else [])
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for c in result["checks"]:
            print("%-4s %-24s %s" % (c["status"], c["name"], c["detail"]))
            if c["fix"] and c["status"] != "PASS":
                print("     fix: " + c["fix"])
        print("verdict: " + result["verdict"])
    sys.exit(0 if result["verdict"] == "READY" else 1)


if __name__ == "__main__":
    main()
