#!/usr/bin/env python3
"""The Daily Question — yesterday-result helper for the Morning build.

Fetches yesterday's tallies from the visitor-counter Worker's votes
endpoint and composes the box's result line under the paper's
small-numbers rules (PUBLISHING.md, "The Daily Question"):

  total == 0   -> prints NO LINE (the Morning build prints no result line)
  total < 5    -> the "only a few readers" line; the question returns
                  to the bench (the desk records it in the ledger)
  top tie (2)  -> "Dead even, X to X" wording
  otherwise    -> "Yesterday: N readers answered — Label count · ..."
                  with percentages appended when N >= 10.

Usage:
  daily_question.py --date 2026-12-01 --q 1 \
      --labels "Real tree|Artificial|No tree"

--labels are the bench's result labels for choices a, b, c, ... in order.
Exit code 0 always on a composed line (including NO LINE); 2 when the
endpoint cannot be read (the build then prints no line and says so).
"""
import argparse, json, subprocess, sys, urllib.request

ENDPOINT = "https://visitor-counter.dave-5d7.workers.dev"
SITE = "fiddletown-gazette"


def fetch(date):
    url = f"{ENDPOINT}/votes?site={SITE}&edition={date}"
    try:
        with urllib.request.urlopen(url, timeout=20) as r:
            return json.loads(r.read())
    except Exception:
        out = subprocess.run(["curl", "-s", "--max-time", "25", url],
                             capture_output=True, text=True)
        if out.returncode == 0 and out.stdout:
            return json.loads(out.stdout)
        raise


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True, help="the question's date (edition key)")
    ap.add_argument("--q", required=True, type=int, help="bench question number")
    ap.add_argument("--labels", required=True,
                    help="result labels for choices a,b,c,... separated by |")
    a = ap.parse_args()
    labels = a.labels.split("|")
    try:
        res = fetch(a.date)
    except Exception as e:
        print(f"UNREADABLE: {e}", file=sys.stderr)
        return 2
    counts = []
    for i in range(len(labels)):
        tid = f"dq-{a.q:02d}-{chr(97 + i)}"
        ups = 0
        for t in res.get("targets", []):
            if t.get("target_type") == "section" and t.get("target_id") == tid:
                ups = t.get("ups", 0)
        counts.append(ups)
    total = sum(counts)
    if total == 0:
        print("NO LINE")
        return 0
    if total < 5:
        print("Yesterday: Only a few readers weighed in — we’ll ask that one again another day.")
        return 0
    top = max(counts)
    leaders = [i for i, c in enumerate(counts) if c == top]
    parts = []
    for lab, c in zip(labels, counts):
        p = f"{lab} {c}"
        if total >= 10:
            p += f" ({round(100 * c / total)}%)"
        parts.append(p)
    if len(leaders) == 2:
        l1, l2 = leaders
        rest = [parts[i] for i in range(len(labels)) if i not in leaders]
        line = (f"Yesterday: {total} readers answered — Dead even, {top} to {top} "
                f"between {labels[l1]} and {labels[l2]}")
        if rest:
            line += " · " + " · ".join(rest)
        print(line)
        return 0
    print(f"Yesterday: {total} readers answered — " + " · ".join(parts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
