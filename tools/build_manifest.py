#!/usr/bin/env python3
"""Build sections-manifest.json from the published front page (index.html).

The manifest is the Gazette Email Delivery digest source (v1 implementation
plan, Phase 1): per-bundle, per-section headline / essence (text + HTML) /
canonical link / photo, structured event items for the events sections, the
Safety Wire `urgent` flag, and the morning conditions line. It is a
BY-PRODUCT of the edition build, never a dependency: if it fails, the paper
still ships; the digest job simply skips that day.

Bundle map (design brief §5):
  safety   Need to Know                    -> #safety-wire
  today    Today in the Foothills          -> #today-events
  week     The Week Ahead                  -> #week-events, #community-center
  stories  Stories                         -> #featured-story
  business Local Business & Tasting Room   -> #vendor-spotlight, #tasting-room
  roads    Roads & Wheels                  -> #marker-of-the-day, #car-shows
  reading  Reading & Reflection            -> #zen-today, #book-club
  history  This Day in History             -> #history
  levity   A Little Levity                 -> #friday-diversion, #joke-of-the-day

Seasonal fold-in (brief §5): #gold-country-christmas rides in `today`,
#gift-ideas rides in `business`, tagged seasonal:true with their parent.

Urgent flag (Brief Decision 5): edition builds set data-urgent="1" on the
#safety-wire element when an item is editor-flagged urgent (evacuation,
closure, active fire). The manifest surfaces it as bundle-level `urgent`.

Usage: python3 tools/build_manifest.py [index.html] [out.json]
"""
import json, re, sys
from datetime import datetime
from lxml import html as lh
from lxml.etree import tostring

BASE = "https://fiddletowngazette.com/"
BUNDLES = [
    ("lead",     "The Lead",                       ["the-lead"]),
    ("safety",   "Need to Know",                   ["safety-wire"]),
    ("today",    "Today in the Foothills",         ["today-events"]),
    ("week",     "The Week Ahead",                 ["week-events", "community-center"]),
    ("stories",  "Stories",                        ["featured-story"]),
    ("business", "Local Business & the Tasting Room", ["vendor-spotlight", "tasting-room"]),
    ("roads",    "Roads & Wheels",                 ["marker-of-the-day", "car-shows"]),
    ("passes",   "Sierra Passes",                  ["sierra-passes"]),
    ("around",   "Around Town",                    ["around-town"]),
    ("wild",     "The Wild Side",                  ["critter-desk"]),
    ("stars",    "Star Chart",                     ["star-chart"]),
    ("almanac",  "The Almanac",                    ["almanac"]),
    ("reading",  "Reading & Reflection",           ["zen-today", "book-club"]),
    ("history",  "This Day in History",            ["history"]),
    ("album",    "Album of the Day",               ["album-of-the-day"]),
    ("listening", "What We're Listening To",       ["listening-to"]),
    ("nerdy",    "Nerdy Stuff",                    ["nerdy-stuff"]),
    ("trading",  "The Trading Post",               ["trading-post"]),
    ("free",     "Free Stuff",                     ["free-stuff"]),
    ("burn",     "Burn Day Line",                  ["burn-line"]),
    ("nan",      "Nan's Corner",                   ["nans-corner"]),
    ("levity",   "A Little Levity",                ["friday-diversion", "joke-of-the-day"]),
]
SEASONAL = {"gold-country-christmas": "today", "gift-ideas": "business"}

# Curated outbound links for the digest email (Dave's ask, Dec 23, 2026):
# where a section's subject has a canonical home on the web, the email
# links to it instead of leaving the reader to hunt. ONE link per
# section, chosen by the first matching rule below — a link a reader
# would naturally tap, never a link farm. The digest renders these as
# a small link line under the section, above "Read in the paper".
# Rules are (needle, label) pairs matched against the section's hrefs
# in document order; a rule list is tried in order, so an album link
# beats an artist link for the Album of the Day.
LINK_RULES = {
    "album-of-the-day": [("/album/", "Listen on Apple Music"),
                         ("music.apple.com", "Listen on Apple Music")],
    "listening-to":     [("music.apple.com", "Listen on Apple Music")],
    "featured-story":   [("stories.fiddletowngazette.com", "Read the full story")],
    "nans-corner":      [("recipes.html", "See it in the Recipe Archive")],
    "marker-of-the-day": [("marker-buddy/markers/", "The marker's own page")],
    "trading-post":     [("trading-post.html", "All the listings")],
    "critter-desk":     [("sightings.html", "The Sightings Archive")],
}

def curated_link(el, sid):
    rules = LINK_RULES.get(sid)
    if not rules:
        return None
    hrefs = [a.get("href") for a in el.xpath(".//a[@href]")]
    hrefs = [h for h in hrefs if h and h.startswith(("http://", "https://", "/", "recipes.html", "trading-post.html", "sightings.html"))]
    for needle, label in rules:
        for h in hrefs:
            if needle in h:
                url = h if h.startswith("http") else BASE + h.lstrip("/")
                return {"label": label, "url": url}
    return None

def clean(t):
    return re.sub(r"\s+", " ", t or "").strip()

def text_of(el):
    return clean(" ".join(el.itertext()))

def section_entry(doc, sid):
    try:
        el = doc.get_element_by_id(sid)
    except Exception:
        return None
    h3 = el.xpath(".//h3[1]")
    headline = text_of(h3[0]) if h3 else ""
    if not headline:
        b = el.xpath(".//p//b[1]")
        headline = text_of(b[0]) if b else ""
    paras = [text_of(p) for p in el.xpath(".//p") if text_of(p)]
    essence_text = " ".join(paras)[:1200].strip()
    if not headline and essence_text:
        # Sections that lead with their content (Zen's saying, the Diversion's
        # title line) carry no h3/bold lead-in; the first sentence stands in.
        headline = re.split(r"(?<=[.!?]) ", essence_text)[0][:90]
    img = el.xpath(".//img[1]")
    photo = alt = None
    if img:
        src = img[0].get("src", "")
        photo = src if src.startswith("http") else BASE + src.lstrip("/")
        alt = img[0].get("alt", "")
    # essence_html must be email-safe at the source: drop style/script blocks
    # (site CSS like the FCC banner is meaningless and broken in a mail
    # client), absolutize relative URLs, and drop in-body <img> tags when the
    # section's photo field already carries the picture (no duplicates).
    frag = lh.fragment_fromstring(
        "<div>" + "".join(tostring(c, encoding="unicode")
                          for c in el.iterchildren()) + "</div>")
    for bad in frag.xpath(".//style|.//script"):
        bad.getparent().remove(bad)
    for node in frag.xpath(".//*[@src or @href]"):
        for attr in ("src", "href"):
            v = node.get(attr)
            if v and not v.startswith(("http://", "https://", "mailto:", "#")):
                node.set(attr, BASE + v.lstrip("/"))
    if photo:
        for im in frag.xpath(".//img"):
            im.getparent().remove(im)
    inner = "".join(tostring(c, encoding="unicode") for c in frag.iterchildren())
    entry = {
        "id": sid,
        "headline": headline,
        "essence_text": essence_text,
        "essence_html": inner[:6000],
        "link": BASE + "#" + sid,
        "photo": photo,
        "photo_alt": alt,
    }
    link = curated_link(el, sid)
    if link:
        entry["links"] = [link]
    if sid == "safety-wire":
        entry["urgent"] = el.get("data-urgent") == "1"
    if sid == "today-events":
        items = []
        for card in el.xpath('.//article[contains(@class,"ev")]'):
            t = card.xpath('.//*[contains(@class,"ev-time")]')
            h = card.xpath(".//h3[1]")
            v = card.xpath('.//*[contains(@class,"ev-venue")]')
            items.append({
                "time": text_of(t[0]) if t else "",
                "title": text_of(h[0]) if h else "",
                "venue": text_of(v[0]).lstrip("📍 ").strip() if v else "",
            })
        entry["items"] = items
    if sid == "week-events":
        days = []
        for p in el.xpath('.//div[contains(@class,"item")]/p[1]'):
            txt = text_of(p)
            m = re.match(r"((?:Mon|Tue|Wed|Thu|Fri|Sat|Sun) [A-Z][a-z]{2} \d{1,2}):", txt)
            days.append({"day": m.group(1) if m else "", "text": txt})
        entry["items"] = days
    return entry

def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "index.html"
    out = sys.argv[2] if len(sys.argv) > 2 else "sections-manifest.json"
    doc = lh.parse(src).getroot()
    meta = doc.xpath('//meta[@name="fg-edition"]/@content')
    edition = meta[0] if meta else ""
    date = edition.rsplit("-", 1)[0] if edition else ""
    bundles = {}
    for bid, name, sids in BUNDLES:
        secs = [e for e in (section_entry(doc, s) for s in sids) if e]
        if secs:
            bundles[bid] = {"name": name, "sections": secs}
    for sid, parent in SEASONAL.items():
        e = section_entry(doc, sid)
        if e and parent in bundles:
            e["seasonal"] = True
            e["parent_bundle"] = parent
            bundles[parent]["sections"].append(e)
    if "safety" in bundles:
        bundles["safety"]["urgent"] = any(
            s.get("urgent") for s in bundles["safety"]["sections"])
    cond = ""
    board = doc.xpath('//ul[contains(@class,"lead-board")]/li')
    for li in board:
        t = text_of(li)
        if t.startswith("Weather —"):
            cond = t[len("Weather —"):].strip()
    manifest = {
        "date": date,
        "edition": edition,
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "conditions_line": cond,
        "bundles": bundles,
    }
    with open(out, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print(f"{out}: edition={edition} bundles={list(bundles)} "
          f"today_items={len(bundles.get('today',{}).get('sections',[{}])[0].get('items',[])) if 'today' in bundles else 0} "
          f"urgent={bundles.get('safety',{}).get('urgent')} conditions={'yes' if cond else 'NO'}")

if __name__ == "__main__":
    main()
