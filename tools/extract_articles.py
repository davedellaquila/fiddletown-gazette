#!/usr/bin/env python3
"""Extract every article ever run in The Fiddletown Gazette from the edition
snapshots (editions/*.html), deduped to first appearance, and emit a JSON
index for the Article Archive page. Archives run as they ran: each entry
links to the snapshot where the piece first appeared, anchored at the piece.
"""
import json, re, sys
from pathlib import Path
from lxml import html as lh

REPO = Path(__file__).resolve().parent.parent
SLOT = {"morning": 0, "midday": 1, "evening": 2}
SLOT_NAME = {"morning": "Morning", "midday": "Midday", "evening": "Evening"}

EXCLUDE = [
    "zen for today", "joke a day", "star chart", "almanac", "burn day",
    "pass cameras", "sierra passes", "suggestion box", "more from the gazette",
    "resources", "text size", "the lead", "weather",
]
SECTION_AUTHOR = {
    "nan's corner": "Nan Dell'Aquila",
    "nan's recipe corner": "Nan Dell'Aquila",
    "from the editor's desk": "Dave Dell'Aquila",
    "editor's desk": "Dave Dell'Aquila",
    "what's carl working on": "Carl Towne",
    "kathy's corner": "Kathy Towne",
    "the winsteads' bocce court": "The Winsteads",
    "marci's corner": "Marci Swager",
    "swager's clubhouse": "Dave Swager",
}
BYLINE = re.compile(r"\bBy ([A-Z][A-Za-z'\-]+(?: [A-Z][A-Za-z'\-]+){0,2})(?=\s*[·—\-,.]|\s*$)")
BAD_AUTHOR_WORDS = {"The", "A", "An", "Gazette", "Our"}

SECTION_MAP = [
    (re.compile(r"^This Day in History — .+$"), "This Day in History"),
    (re.compile(r"^Need to Know — the Safety Wire$"), "Safety Wire"),
    (re.compile(r"^Car Shows — .+$"), "Car Shows"),
    (re.compile(r"^The Critter Desk — .+$"), "The Critter Desk"),
    (re.compile(r"^Road Marker of the Day$"), "Marker of the Day"),
]

def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()

def clean_section(raw):
    s = clean(raw).replace("’", "'")
    s = re.sub(r"\bNEW\b", "", s)
    s = re.sub(r"^[^\w]+", "", s)  # leading emoji/symbols
    s = clean(s).rstrip("?").strip()
    for pat, canon in SECTION_MAP:
        if pat.match(s):
            return canon
    return s

def unit_title(unit, text):
    for tag in ("h3", "h4"):
        el = unit.find(f".//{tag}")
        if el is not None:
            t = clean(el.text_content())
            if t:
                return t[:110]
    b = unit.find(".//b")
    if b is not None:
        t = clean(b.text_content())
        if len(t) >= 8:
            return t[:110].rstrip(" —–-·")
    return text[:90].rstrip() + ("…" if len(text) > 90 else "")

def main():
    files = sorted(
        (REPO / "editions").glob("*.html"),
        key=lambda p: (p.name[:10], SLOT.get(p.name[11:-5], 9)),
    )
    seen = {}
    order = []
    for f in files:
        date, slot = f.name[:10], f.name[11:-5]
        doc = lh.parse(str(f)).getroot()
        grid = doc.find(".//div[@class='grid']") or doc.find(".//*[@class='grid']")
        if grid is None:
            continue
        section = None
        for el in grid.iter():
            if el.tag == "h2":
                section = clean_section(el.text_content())
                continue
            if section is None:
                continue
            low = section.lower()
            if any(x in low for x in EXCLUDE):
                continue
            cls = set((el.get("class") or "").split())
            if not (cls & {"card", "item", "ev"}):
                continue
            # skip units nested inside another unit
            anc = el.getparent()
            nested = False
            while anc is not None and anc is not grid:
                if set((anc.get("class") or "").split()) & {"card", "item", "ev"}:
                    nested = True
                    break
                anc = anc.getparent()
            if nested:
                continue
            text = clean(el.text_content())
            if len(text) < 40:
                continue
            title = unit_title(el, text)
            if not title or len(title) < 4:
                continue
            key = (low, re.sub(r"[^a-z0-9 ]", "", title.lower()))
            if key in seen:
                continue
            anchor = el.get("id")
            if not anchor:
                anc = el.getparent()
                while anc is not None:
                    if anc.get("id"):
                        anchor = anc.get("id")
                        break
                    anc = anc.getparent()
            author = None
            m = BYLINE.search(text.replace("’", "'"))
            if m:
                cand = clean(m.group(1))
                if not (set(cand.split()) & BAD_AUTHOR_WORDS):
                    author = cand
            if not author:
                author = SECTION_AUTHOR.get(low)
            url = f"editions/{f.name}" + (f"#{anchor}" if anchor else "")
            entry = {
                "t": title, "s": section, "a": author, "d": date,
                "e": SLOT_NAME.get(slot, slot.title()), "u": url,
                "x": text[:170].rstrip() + ("…" if len(text) > 170 else ""),
                "k": text[:1500],
            }
            seen[key] = entry
            order.append(entry)
    slot_rank = {"Morning": 0, "Midday": 1, "Evening": 2}
    order.sort(key=lambda e: (e["d"], slot_rank[e["e"]]), reverse=True)
    out = REPO / "hidden_files" / "article-index.json"
    out.write_text(json.dumps(order, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print("articles:", len(order))
    print("sections:", len(set(e["s"] for e in order)))
    for s, c in Counter(e["s"] for e in order).most_common(40):
        print(f"  {c:4d}  {s}")
    print("authors:", Counter(e["a"] for e in order if e["a"]).most_common(12))

if __name__ == "__main__":
    main()
