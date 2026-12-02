#!/usr/bin/env python3
r"""Parsed-structure gate for The Fiddletown Gazette front page.

Dave's standing check (Nov 17, 2026) — MANDATORY on every publish.
Runs against the page as a strict tag-stack parse (NOT a browser's
error-recovering parse, NOT a text grep) and verifies:

  1. Tag balance — every container tag opened is closed in order;
     a stray or unclosed tag fails instantly (the Nov 17, 2026 stray
     </div> after the Week Ahead card is the canonical failure: the
     raw text looked fine while browsers ejected the rail).
  2. The layout grid (.grid) has exactly two element children:
     <main> then <aside>.
  3. Every rail section sits inside the <aside> — the aside must
     hold exactly the expected rail <h2> count (8) and the known
     rail section ids.
  4. No literal JSON escape sequences in body text — a \uXXXX or
     \UXXXXXXXX sequence outside <script>/<style> means contributor
     text was pasted out of a JSON surface (the Gmail connector)
     without being decoded (the Nov 19, 2026 Cowboy Soup defect:
     Nan's recipe printed \u00b7, \u2014, \U0001f4da as raw text).
  5. Masthead effect rotation (Dave, Nov 25, 2026; revised Dec 1,
     2026 — Dave removed the doghouse vignette and every effect
     anchored to it) — when the standing masthead treatment is
     installed (its <style id="mast-fx-style"> is present), the
     <header class="masthead …"> must carry exactly one fx-* class,
     and it must be the effect the rotation formula assigns to the
     page's fg-edition stamp: N = 3 × (days since Fri Nov 27, 2026)
     + (Morning 0 · Midday 1 · Evening 2);
     N mod 2 → 0 fx-leaves · 1 fx-snow.
     A build that carries the previous edition's class forward
     unchanged fails here — the rotation is the point.
  6. Sierra Passes table integrity — when the .passes-table is present
     it must hold 22 <tr>s (header + all 21 crossings) as real rows,
     and no literal \g<N> regex replacement fragments may appear in
     body text. (The Sat Nov 28, 2026 Morning build shipped a table
     whose row markup had been eaten by a replacement template —
     tag balance passed while the table was a header row and loose
     status text. The row count sees what balance cannot.)
  7. The Daily Question freshness — on the front page (fg-edition
     stamp present), the #daily-q box must be present and its
     data-date must equal the edition stamp's own date. (The
     Wed Dec 2, 2026 Morning build carried the launch-day box
     forward unchanged — yesterday's question, no result — because
     the roll-over lived only in prose. The stamp comparison sees
     what memory cannot.)

Usage: python3 tools/dom_gate.py [file-or-url ...]
Default: index.html in the repo root. Exit 0 = PASS, 1 = FAIL.
A FAIL blocks the publish announcement until fixed.
"""
import re, sys, urllib.request
from html.parser import HTMLParser

VOID = {"area","base","br","col","embed","hr","img","input","link","meta",
        "param","source","track","wbr","circle","path","rect","line",
        "polyline","polygon","stop","use"}

RAIL_IDS = ["around-town","community-wire","editors-desk","free-stuff",
            # "carl","kathys-corner" suppressed Nov 30, 2026 (standby) — restore this line when they return
            "more-gazette","resources"]
EXPECTED_RAIL_H2 = 6  # 8 until Nov 30, 2026 — Dave suppressed Carl + Kathy (standby, see PUBLISHING.md); back to 8 when both return

class Node:
    __slots__ = ("tag","attrs","children","parent")
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.children, self.parent = tag, attrs, [], parent

class Gate(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.root = Node("#root", {}, None)
        self.stack = [self.root]
        self.errors = []
    def handle_starttag(self, tag, attrs):
        node = Node(tag, dict(attrs), self.stack[-1])
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)
    def handle_startendtag(self, tag, attrs):
        node = Node(tag, dict(attrs), self.stack[-1])
        self.stack[-1].children.append(node)
    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if len(self.stack) <= 1:
            self.errors.append(f"stray closing </{tag}> with nothing open (line {self.getpos()[0]})")
            return
        if self.stack[-1].tag == tag:
            self.stack.pop()
            return
        # mismatched close: find whether the tag is open at all
        names = [n.tag for n in self.stack]
        if tag in names:
            idx = len(names) - 1 - names[::-1].index(tag)
            unclosed = [n.tag for n in self.stack[idx+1:]]
            self.errors.append(
                f"</{tag}> at line {self.getpos()[0]} closes over unclosed {unclosed}")
            del self.stack[idx:]
        else:
            self.errors.append(f"stray closing </{tag}> (line {self.getpos()[0]}) — no matching open tag")
    def close(self):
        super().close()
        if len(self.stack) > 1:
            self.errors.append(f"unclosed tags at end of file: {[n.tag for n in self.stack[1:]]}")

def walk(node):
    yield node
    for c in node.children:
        yield from walk(c)

def check(html, label):
    g = Gate()
    g.feed(html)
    g.close()
    fails = list(g.errors)
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", html, flags=re.S | re.I)
    esc = re.findall(r"\\u[0-9a-fA-F]{4}|\\U[0-9a-fA-F]{8}", body)
    if esc:
        from collections import Counter
        top = ", ".join(f"{k} ×{v}" for k, v in Counter(esc).most_common(6))
        fails.append(f"{len(esc)} literal JSON escape sequence(s) in body text ({top}) — decode contributor text before print")
    nodes = list(walk(g.root))
    grids = [n for n in nodes if "grid" in (n.attrs.get("class") or "").split()]
    if len(grids) != 1:
        fails.append(f"expected exactly one .grid element, found {len(grids)}")
        grid = None
    else:
        grid = grids[0]
    if grid is not None:
        kids = [c.tag for c in grid.children]
        if kids != ["main", "aside"]:
            fails.append(f".grid children are {kids}, expected ['main', 'aside']")
        asides = [c for c in grid.children if c.tag == "aside"]
        if asides:
            aside = asides[0]
            inside = list(walk(aside))
            h2s = [n for n in inside if n.tag == "h2"]
            if len(h2s) != EXPECTED_RAIL_H2:
                fails.append(f"aside holds {len(h2s)} rail <h2>s, expected {EXPECTED_RAIL_H2}")
            ids_inside = {n.attrs.get("id") for n in inside}
            missing = [i for i in RAIL_IDS if i not in ids_inside]
            if missing:
                fails.append(f"rail section ids missing from the aside: {missing}")
            # and none of the rail ids may live outside the aside
            outside_ids = {n.attrs.get("id") for n in nodes if n not in inside}
            leaked = [i for i in RAIL_IDS if i in outside_ids]
            if leaked:
                fails.append(f"rail section ids found OUTSIDE the aside: {leaked}")
    # 5. Masthead effect rotation (see docstring).
    fx_note = ""
    if 'id="mast-fx-style"' in html:
        import datetime
        m = re.search(r'<meta name="fg-edition" content="(\d{4})-(\d{2})-(\d{2})-(morning|midday|evening)"', html)
        if not m:
            fails.append("masthead treatment installed but no readable fg-edition stamp — cannot verify the effect rotation")
        else:
            y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
            ed = {"morning": 0, "midday": 1, "evening": 2}[m.group(4)]
            days = (datetime.date(y, mo, d) - datetime.date(2026, 11, 27)).days
            # Dec 1, 2026: Dave removed the doghouse + dog; smoke, twinkle
            # and yule were anchored to the doghouse and retired with it.
            # The masthead-wide pair remains: N mod 2 → leaves · snow.
            pool = ["fx-leaves", "fx-snow"]
            n = 3 * days + ed
            expected = pool[n % 2]
            hm = re.search(r'<header class="([^"]*)"', html)
            classes = hm.group(1).split() if hm else []
            fx = [c for c in classes if c.startswith("fx-")]
            if fx != [expected]:
                fails.append(f"masthead effect rotation: header fx classes are {fx}, expected exactly ['{expected}'] for edition {y}-{mo:02d}-{d:02d}-{m.group(4)} (N = 3×{days} + {ed}) — set the class from the rotation formula, never carry it forward")
            else:
                fx_note = f" · masthead fx {expected} ✓"
    # 6. Sierra Passes table integrity (see docstring).
    tables = [n for n in nodes if n.tag == "table" and "passes-table" in (n.attrs.get("class") or "").split()]
    if tables:
        trs = [n for n in walk(tables[0]) if n.tag == "tr"]
        if len(trs) != 22:
            fails.append(f"passes table holds {len(trs)} <tr>s, expected 22 (header + 21 crossings) — row markup missing or mangled")
    if re.search(r"\\g<\d+>", body):
        fails.append("literal \\g<N> regex replacement fragment(s) in body text — a splice ran markup through a replacement template")
    # 7. Daily Question freshness (see docstring).
    em = re.search(r'<meta name="fg-edition" content="(\d{4}-\d{2}-\d{2})-(morning|midday|evening)"', html)
    if em:
        dq = re.search(r'id="daily-q" data-date="(\d{4}-\d{2}-\d{2})"', html)
        if 'id="daily-q"' in html and not dq:
            fails.append("daily question box present but its data-date is unreadable — the roll-over cannot be verified")
        elif dq and dq.group(1) != em.group(1):
            fails.append(f"daily question is stale: box data-date {dq.group(1)} != edition date {em.group(1)} — roll the box (yesterday's result line + today's question) before publishing")
        elif not dq and 'class="grid"' in html:
            fails.append("daily question box missing from the front page — standing furniture since Dec 1, 2026")
    if fails:
        print(f"DOM GATE FAIL — {label}")
        for f in fails:
            print(f"  ✗ {f}")
        return False
    print(f"DOM GATE PASS — {label} (tag balance OK · grid = MAIN + ASIDE · {EXPECTED_RAIL_H2} rail h2s inside the aside{fx_note})")
    return True

def main():
    targets = sys.argv[1:] or ["index.html"]
    ok = True
    for t in targets:
        if t.startswith("http"):
            req = urllib.request.Request(t, headers={"User-Agent": "Mozilla/5.0 (dom-gate)"})
            html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
        else:
            html = open(t, encoding="utf-8").read()
        ok = check(html, t) and ok
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
