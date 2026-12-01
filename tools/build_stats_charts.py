#!/usr/bin/env python3
"""Rebuild the Visitors charts on stats.html (Jonny's rotation design,
Nov 30, 2026): the daily chart as VERTICAL columns (most recent 31 days,
date ticks every 7th column, today's column in rust, gold cumulative
reader-days line over the columns, end-labeled with the running total)
plus the Visitors-per-week companion (Sunday-Saturday weeks).

Data: Analytics Buddy's canonical readers-per-day.json (closed Pacific
days) + today's figure (--today N; default: the live counter; fallback:
the page's baked #st-today). Rewrites ONLY the two marker-delimited
chart blocks and the #stats-daily-data JSON tag in stats.html; the
styles, the draw script (#stats-daily-script) and the live patch
(#stats-live-readers) are standing blocks and are not touched.

Run at every edition's stats refresh, after the Readership figures are
baked:  python3 tools/build_stats_charts.py [--today N]
"""
import argparse, json, re, sys, urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

REPO = Path(__file__).resolve().parent.parent
STATS = REPO / "stats.html"
CANON = Path.home() / "workspace/goals/analytics-buddy-website-visitor-tracking/hidden_files/readers-per-day.json"
PT = ZoneInfo("America/Los_Angeles")

def fmt_d(dt):  # "Sun Nov 15"
    return dt.strftime("%a %b ") + str(dt.day)
def fmt_s(dt):  # "Nov 15"
    return dt.strftime("%b ") + str(dt.day)

def grid_step(vmax):
    for s in (5, 10, 20, 25, 50, 100, 200):
        if vmax / s <= 5:
            return s
    return 500

def f1(x):
    return f"{x:.1f}"

def daily_svg(days):
    """days: the windowed (<=31) day dicts; returns (svg, cum_total)."""
    all_days = daily_svg.full
    start = len(all_days) - len(days)
    seed = sum(d["v"] for d in all_days[:start])
    n = len(days); P, G, T, plotH, A = 26, 24, 18, 140, 16
    W, H = G + n * P + 4, T + plotH + A + 4
    vmax = max([10] + [d["v"] for d in days])
    cum_total = seed + sum(d["v"] for d in days)
    step = grid_step(vmax)
    out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Unique visitors per day, vertical columns, with the cumulative reader-days line">']
    g = 0
    while g <= vmax:
        gy = T + plotH - (g / vmax) * plotH
        out.append(f'<line class="grid" x1="{G}" y1="{f1(gy)}" x2="{W-2}" y2="{f1(gy)}"/>')
        out.append(f'<text class="tickval" x="{G-4}" y="{f1(gy+3)}" text-anchor="end">{g}</text>')
        g += step
    cum = seed; pts = []
    for i, d in enumerate(days):
        cum += d["v"]
        cx = G + i * P + P / 2
        colH = (d["v"] / vmax) * plotH
        x = G + i * P + (P - 15) / 2; y = T + plotH - colH
        cy = T + plotH * (1 - cum / cum_total)
        pts.append((cx, cy))
        cls = "col" + (" today" if d.get("today") else "") + (" sel" if i == n - 1 else "")
        title = f'{d["d"]} — {d["v"]} readers' + (" so far" if d.get("today") else "")
        out.append(f'<rect class="{cls}" data-i="{i}" tabindex="0" x="{f1(x)}" y="{f1(y)}" width="15" height="{f1(max(colH,1.5))}" rx="2"><title>{title}</title></rect>')
        if (i % 7 == 0 and n - 1 - i > 2) or i == n - 1:
            out.append(f'<text class="tick" x="{f1(cx)}" y="{T+plotH+13}" text-anchor="middle">{d["s"]}</text>')
    out.append(f'<line class="axis" x1="{G-2}" y1="{T+plotH}" x2="{W-2}" y2="{T+plotH}"/>')
    out.append('<polyline class="cum-line" points="' + " ".join(f"{f1(x)},{f1(y)}" for x, y in pts) + '"/>')
    for x, y in pts[:-1]:
        out.append(f'<circle class="cum-dot" cx="{f1(x)}" cy="{f1(y)}" r="2.4"/>')
    lx, ly = pts[-1]
    out.append(f'<circle class="cum-last" cx="{f1(lx)}" cy="{f1(ly)}" r="3.6"/>')
    out.append(f'<text class="cum-val" x="{f1(lx-8)}" y="{f1(ly+4)}" text-anchor="end">{cum_total} reader-days, total</text>')
    out.append("</svg>")
    return "".join(out), cum_total

def weekly_svg(days):
    weeks = []
    for d in days:
        if not weeks or d.get("sow"):
            weeks.append({"s": d["s"], "d": d["d"], "v": 0, "cur": False, "days": []})
        weeks[-1]["v"] += d["v"]; weeks[-1]["days"].append(d)
        if d.get("today"): weeks[-1]["cur"] = True
    n = len(weeks); G, T, plotH, A = 24, 20, 110, 16
    # Same viewBox width as the daily chart so weekly type renders at the
    # daily chart's size on any screen (Dave, Nov 30, 2026); pitch spreads.
    W = G + min(len(days), 31) * 26 + 4
    H = T + plotH + A + 4
    P = (W - G - 4) / n
    colW = max(30, min(64, P * 0.5))
    vmax = max([10] + [w["v"] for w in weeks])
    step = grid_step(vmax)
    out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Unique visitors per week, vertical columns">']
    g = 0
    while g <= vmax:
        gy = T + plotH - (g / vmax) * plotH
        out.append(f'<line class="grid" x1="{G}" y1="{f1(gy)}" x2="{W-2}" y2="{f1(gy)}"/>')
        out.append(f'<text class="tickval" x="{G-4}" y="{f1(gy+3)}" text-anchor="end">{g}</text>')
        g += step
    for i, w in enumerate(weeks):
        cx = G + i * P + P / 2
        colH = (w["v"] / vmax) * plotH
        x = G + i * P + (P - colW) / 2; y = T + plotH - colH
        cls = "col" + (" today" if w["cur"] else "") + (" sel" if w["cur"] else "")
        title = f'Week of {w["d"]} — {w["v"]} readers' + (" so far" if w["cur"] else "")
        out.append(f'<rect class="{cls}" data-w="{i}" tabindex="0" x="{f1(x)}" y="{f1(y)}" width="{f1(colW)}" height="{f1(max(colH,1.5))}" rx="2"><title>{title}</title></rect>')
        out.append(f'<text class="wk-val" x="{f1(cx)}" y="{f1(y-5)}" text-anchor="middle">{w["v"]}</text>')
        out.append(f'<text class="tick" x="{f1(cx)}" y="{T+plotH+13}" text-anchor="middle">{w["s"]}</text>')
    out.append(f'<line class="axis" x1="{G-2}" y1="{T+plotH}" x2="{W-2}" y2="{T+plotH}"/>')
    out.append("</svg>")
    return "".join(out), weeks

def readout_daily(day):
    txt = f'<b>{day["d"]}</b> — {day["v"]} reader' + ("s" if day["v"] != 1 else "")
    if day.get("today"): txt += " so far today"
    if day.get("partial"): txt += " · the partial first day — counting switched on mid-afternoon"
    return txt

def readout_weekly(w):
    first, last = w["days"][0], w["days"][-1]
    txt = f'<b>Week of {first["d"]}</b> — {w["v"]} reader' + ("s" if w["v"] != 1 else "")
    txt += (" so far" if w["cur"] else "") + f' ({first["d"]} – {last["d"]})'
    return txt

DAILY_FINE = ("Counting began Nov 15, 2026 · front-page readers per Pacific day · Sun Nov 15 is a partial first day "
              "— the counter switched on mid-afternoon · Each day counts that day&#8217;s unique readers, and the gold "
              "line adds those daily counts up into reader-days — a reader who comes every day counts once for each "
              "day they read, so the line is a total of reading days, not a count of people · How many distinct "
              "readers the paper has had since counting began can&#8217;t be known: the counter re-scrambles its "
              "reader codes every day and discards them nightly, on purpose, so no one can be followed from one day "
              "to the next · The line runs on its own scale; today&#8217;s point is the day so far, like today&#8217;s "
              "column · Tap a column to read its day")
DAILY_FINE_WINDOW = " · Showing the most recent 31 days — the weekly chart below carries the full run, and the gold line still runs from the first day"
WEEKLY_FINE = ("The same readers, gathered into Sunday–Saturday weeks · each week counts that week&#8217;s unique "
               "readers — reader-days are explained with the daily chart above · the first week began Sun Nov 15, "
               "2026, the day counting switched on · the current week is the week so far · Tap a column to read its week")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--today", type=int, default=None)
    args = ap.parse_args()

    canon = json.loads(CANON.read_text())
    days = []
    for cd in canon["days"]:
        dt = datetime.strptime(cd["date"], "%Y-%m-%d")
        days.append({"d": fmt_d(dt), "s": fmt_s(dt), "v": int(cd["readers"]),
                     "sow": dt.weekday() == 6, **({"partial": True} if "note" in cd else {})})
    today_pt = datetime.now(PT)
    today_val = args.today
    if today_val is None:
        url = "https://visitor-counter.dave-5d7.workers.dev/counts?site=fiddletown-gazette&paths=%2Ffiddletown-gazette%2F"
        try:
            with urllib.request.urlopen(url, timeout=15) as r:
                today_val = int(json.loads(r.read())["counts"]["/fiddletown-gazette/"]["today"])
        except Exception:
            try:  # the sandbox's urllib egress can fail where curl works
                import subprocess
                out = subprocess.run(["curl", "-s", "--max-time", "20", url], capture_output=True, text=True, timeout=30).stdout
                today_val = int(json.loads(out)["counts"]["/fiddletown-gazette/"]["today"])
            except Exception:
                m = re.search(r'id="st-today">(\d+)<', STATS.read_text())
                today_val = int(m.group(1)) if m else 0
    days.append({"d": fmt_d(today_pt), "s": fmt_s(today_pt), "v": today_val,
                 "sow": today_pt.weekday() == 6, "today": True})

    daily_svg.full = days
    windowed = days[-31:]
    dsvg, cum_total = daily_svg(windowed)
    wsvg, weeks = weekly_svg(days)

    fine = DAILY_FINE + (DAILY_FINE_WINDOW if len(days) > 31 else "")
    daily_block = ("<!-- stats-daily-block -->\n"
        '<div class="chart-block" id="chart-daily"><p class="chart-title"><b>Unique visitors per day</b> '
        f'<span class="meta">{fine}</span></p>'
        '<p class="cum-legend"><span class="cum-swatch"></span>Cumulative reader-days — the gold line, labeled at its end with the running total</p>'
        f'<div id="daily-chart">{dsvg}</div>'
        f'<p class="chart-readout" id="daily-readout">{readout_daily(days[-1])}</p></div>\n'
        "<!-- /stats-daily-block -->")
    weekly_block = ("<!-- stats-weekly-block -->\n"
        '<div class="chart-block" id="chart-weekly"><p class="chart-title"><b>Unique visitors per week</b> '
        f'<span class="meta">{WEEKLY_FINE}</span></p>'
        f'<div id="weekly-chart">{wsvg}</div>'
        f'<p class="chart-readout" id="weekly-readout">{readout_weekly(weeks[-1])}</p></div>\n'
        "<!-- /stats-weekly-block -->")

    html = STATS.read_text()
    html, n1 = re.subn(r"<!-- stats-daily-block -->.*?<!-- /stats-daily-block -->", lambda _: daily_block, html, flags=re.S)
    html, n2 = re.subn(r"<!-- stats-weekly-block -->.*?<!-- /stats-weekly-block -->", lambda _: weekly_block, html, flags=re.S)
    data = {"days": days}
    html, n3 = re.subn(r'(<script type="application/json" id="stats-daily-data">).*?(</script>)',
                       lambda m: m.group(1) + json.dumps(data) + m.group(2), html, flags=re.S)
    if not (n1 == n2 == n3 == 1):
        sys.exit(f"marker replacement failed: daily={n1} weekly={n2} data={n3}")
    STATS.write_text(html)
    print(f"charts rebuilt: {len(days)} days ({len(windowed)} drawn), {len(weeks)} weeks, today={today_val}, cumulative={cum_total}")

if __name__ == "__main__":
    main()
