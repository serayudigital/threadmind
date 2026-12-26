#!/usr/bin/env python3
"""Rank Threads posts you collected yourself, by outlier multiple.

Input is a TSV you fill in by hand from posts you saw. No scraping.
Each row is ranked by views against the median of the set, its first
line is classified against the 26 formulas in
shared/knowledge/hooks.json, and unclassified first lines are counted
honestly instead of forced into a box.

Columns (header row required, tab separated):
    title  account  views  likes  replies  reposts  format

Only title and views are required; the rest enrich the report.

Usage:
    python3 tools/swipe.py captured.tsv
    python3 tools/swipe.py captured.tsv --out swipe.md
    python3 tools/swipe.py captured.tsv --json
"""
import argparse
import csv
import io
import json
import os
import re
import statistics
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_HOOKS = os.path.join(REPO, "shared", "knowledge", "hooks.json")


def num(value):
    try:
        return float(str(value).replace(",", "").replace("%", "").strip())
    except (TypeError, ValueError):
        return None


def classify(title, formulas):
    for f in formulas:
        if re.search(f["match"], title, re.I):
            return f["name"]
    return None


def analyze(rows, formulas):
    usable = []
    for row in rows:
        reach = num(row.get("views"))
        title = (row.get("title") or "").strip()
        if not title or reach is None or reach <= 0:
            continue
        usable.append((row, title, reach))
    if not usable:
        return None
    median_reach = statistics.median(v for _, _, v in usable)
    ranked = []
    for row, title, reach in usable:
        likes = num(row.get("likes"))
        replies = num(row.get("replies"))
        reposts = num(row.get("reposts"))
        parts = [v for v in (likes, replies, reposts)
                 if v is not None]
        engagement = (round(sum(parts) / reach, 4)
                      if len(parts) == 3 else None)
        ranked.append({
            "title": title,
            "account": (row.get("account") or "").strip(),
            "format": (row.get("format") or "").strip(),
            "views": reach,
            "outlier_multiple": round(reach / median_reach, 2),
            "engagement_per_view": engagement,
            "formula": classify(title, formulas),
        })
    ranked.sort(key=lambda r: r["outlier_multiple"], reverse=True)
    unclassified = sum(1 for r in ranked if not r["formula"])
    by_formula = {}
    for r in ranked:
        if r["formula"]:
            by_formula.setdefault(r["formula"], []).append(
                r["outlier_multiple"])
    formula_medians = {k: round(statistics.median(v), 2)
                       for k, v in sorted(by_formula.items())}
    return {
        "rows": len(ranked),
        "median_views": median_reach,
        "ranked": ranked,
        "unclassified": unclassified,
        "formula_medians": formula_medians,
        "weakest": ("unclassified first lines"
                    if unclassified > len(ranked) / 2 else None),
        "fix": ("Most first lines match no formula. Either the niche "
                "writes differently than the formulas, or the "
                "collection is too mixed to read. Collect one niche "
                "at a time."
                if unclassified > len(ranked) / 2 else
                "Borrow the structure of the top rows, never the "
                "story or the numbers."),
        "note": "Outlier multiple compares rows in your collection "
                "to each other. It is not a benchmark.",
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", nargs="?", default="-",
                    help="TSV file, or - for stdin")
    ap.add_argument("--hooks", default=DEFAULT_HOOKS,
                    help="path to shared/knowledge/hooks.json")
    ap.add_argument("--out", help="also write the swipe file as markdown")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = sys.stdin.read() if args.input == "-" else open(
        args.input, encoding="utf-8").read()
    rows = list(csv.DictReader(io.StringIO(text), delimiter="\t"))
    with open(args.hooks, encoding="utf-8") as f:
        formulas = json.load(f)["hooks"]
    result = analyze(rows, formulas)
    if result is None:
        print("no usable rows: need title and views columns",
              file=sys.stderr)
        sys.exit(2)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("%d posts, median views %s"
              % (result["rows"], result["median_views"]))
        for r in result["ranked"]:
            print("%5.2fx  %-28s %s" % (r["outlier_multiple"],
                                        r["formula"] or "unclassified",
                                        r["title"]))
        print("unclassified: %d" % result["unclassified"])
        print("fix: " + result["fix"])
    if args.out:
        lines = ["# Swipe file", "",
                 "%d posts, median views %s. Outlier multiple "
                 "compares these rows to each other."
                 % (result["rows"], result["median_views"]), ""]
        for r in result["ranked"]:
            lines.append("- %.2fx [%s] %s (%s)" % (
                r["outlier_multiple"], r["formula"] or "unclassified",
                r["title"], r["account"] or "unknown account"))
        lines += ["", "Unclassified: %d" % result["unclassified"],
                  "", result["fix"], ""]
        with open(args.out, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
    sys.exit(0)


if __name__ == "__main__":
    main()
