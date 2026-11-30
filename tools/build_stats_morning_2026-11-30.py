#!/usr/bin/env python3
import re
p="stats.html"
s=open(p,encoding="utf-8").read()
def sub(pattern,repl,html,flags=0,label=""):
    new,n=re.subn(pattern,lambda _: repl,html,count=1,flags=flags)
    if n==0: raise SystemExit(f"pattern not found: {label}")
    return new

s=sub(r'Figures as of Sun Nov 29, 2026, about 5:30 PM PT\.','Figures as of Mon Nov 30, 2026, about 6:00 AM PT.',s,label="stamp")
s=sub(r'<div class="num" id="st-total">301</div>','<div class="num" id="st-total">307</div>',s,label="total")
s=sub(r'<div class="num" id="st-today">13</div>','<div class="num" id="st-today">2</div>',s,label="today")
s=sub(r'Window: Nov 15 – Nov 29, 2026','Window: Nov 15 – Nov 30, 2026',s,label="window")
s=sub(r'<span>Sun Nov 29, as of the stamp above</span>','<span>Mon Nov 30, as of the stamp above</span>',s,label="today span")
s=sub(r'<div class="num">89</div><div class="what"><b>Editions published</b>','<div class="num">90</div><div class="what"><b>Editions published</b>',s,label="editions")
s=sub(r'Sat Oct 31 – Sun Nov 29, 2026 · morning, midday, and evening','Sat Oct 31 – Mon Nov 30, 2026 · morning, midday, and evening',s,label="editions span")
s=sub(r'<div class="bar-row"><span class="bar-label">Sun Nov 29</span><span class="bar-track"><span class="bar-fill partial" style="width:32%"></span></span><span class="bar-num">13</span></div>',
      '<div class="bar-row"><span class="bar-label">Sun Nov 29</span><span class="bar-track"><span class="bar-fill" style="width:41%"></span></span><span class="bar-num">17</span></div><div class="bar-row"><span class="bar-label">Mon Nov 30</span><span class="bar-track"><span class="bar-fill partial" style="width:5%"></span></span><span class="bar-num">2</span></div>',s,label="readers bars")
# Weather & Roads
s=sub(r'<div class="num">9h 40m</div><div class="what"><b>Daylight today</b><span>Sunrise 7:01 AM · sunset 4:41 PM · Sun Nov 29</span></div>','<div class="num">9h 42m</div><div class="what"><b>Daylight today</b><span>Sunrise 7:00 AM · sunset 4:42 PM · Mon Nov 30</span></div>',s,label="daylight")
s=sub(r'<div class="num">5h 12m</div>','<div class="num">5h 10m</div>',s,label="daylight lost")
s=sub(r'<div class="num">49°</div><div class="what"><b>Tonight&#8217;s forecast low</b><span>.*?</span></div>','<div class="num">47°</div><div class="what"><b>Tonight&#8217;s forecast low</b><span>A forecast, not a measurement: NWS, via the Morning Edition (Mon night, Nov 30) — rain after 7 PM, low near 47, rising to around 49 overnight</span></div>',s,flags=re.S,label="low")
s=sub(r'<div class="num">None</div><div class="what"><b>Restrictions on the foothill routes at the evening read</b><span>.*?</span></div>','<div class="num">Chain control</div><div class="what"><b>Restrictions on the foothill routes at the morning read</b><span>Caltrans, 6:01 AM, Mon Nov 30: SR-88 carries R2 chain control over Carson Pass (chains required except 4WD with snow tires, Silver Lake to Picketts Junction); SR-49, SR-124, SR-104 and SR-26 report no restrictions</span></div>',s,flags=re.S,label="restrictions")
s=sub(r'<div class="num">7·0·11</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>.*?</span></div>','<div class="num">7·1·10</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>The table as carried in the Morning Edition (Mon Nov 30) — 21 crossings, Morgan Summit to Tioga; the table stands as refreshed from yesterday&#8217;s Caltrans reads and Nevada 511, with SR-88 re-checked this morning (6:01 AM) and now carrying the season&#8217;s first chain control (R2 over Carson Pass); the winter closures hold on SR-4, SR-108, SR-120 and Monitor Pass, ten crossings read fully open, and three Nevada-side passes are marked check-before-you-go where NDOT posts no current report</span></div>',s,flags=re.S,label="passes wording")
# Accidents & the Wire
s=sub(r'<div class="num">0</div><div class="what"><b>Incidents on the CHP board at the evening read</b><span>.*?</span></div>','<div class="num">4</div><div class="what"><b>Incidents on the CHP board at the morning read</b><span>6:02 AM, Mon Nov 30 — four incidents on the Stockton board: the SR-88 chain control over Carson Pass (Incident 0253, R2, Martin Meadow to Red Lake Creek), two no-injury collisions on SR-4 (Hunt Rd, San Andreas area, 5:38 AM; S Hewitt Rd, Stockton, 5:37 AM), and a no-injury collision on I-205 in Tracy; no closure posted</span></div>',s,flags=re.S,label="chp count")
s=sub(r'<div class="num">1</div><div class="what"><b>Collisions in the beat today</b><span>.*?</span></div>','<div class="num">0</div><div class="what"><b>Collisions in the beat today</b><span>None at the morning read — the board&#8217;s beat item is the SR-88 chain control, not a collision; the board&#8217;s collisions are both on SR-4, west and south of the beat</span></div>',s,flags=re.S,label="beat collisions")
s=sub(r'still off it this morning \(Sun Nov 29\)','still off it this morning (Mon Nov 30)',s,label="dogs")
# Wine & Around Town — counted from the new front page
s=sub(r'Counted from today&#8217;s paper \(Sun Nov 29\)','Counted from today&#8217;s paper (Mon Nov 30)',s,label="counted-from date")
s=sub(r'<div class="num">8</div><div class="what"><b>Events in Today in the Foothills</b><span>.*?</span></div>','<div class="num">2</div><div class="what"><b>Events in Today in the Foothills</b><span>Today&#8217;s cards, Mon Nov 30 — a quiet Monday: Jackson&#8217;s Tunnel of Lights and Great Christmas Light Show, both lit through Dec 31, are the day&#8217;s two in-beat events</span></div>',s,flags=re.S,label="today count")
# Fun Ledger
s=sub(r'<div class="num">14</div><div class="what"><b>Road Markers of the Day featured so far</b><span>No\. 14 — Truckee Trail - Forks Right &amp; Left, Chicago Park — ran today \(Sun Nov 29\); No\. 13 was The Fire Queen</span></div>','<div class="num">15</div><div class="what"><b>Road Markers of the Day featured so far</b><span>No. 15 — Rocklin Hose Company No. 1, Rocklin — ran today (Mon Nov 30); No. 14 was Truckee Trail - Forks Right &amp; Left</span></div>',s,label="markers ledger")
s=sub(r'<div class="num">16</div><div class="what"><b>Zen sayings published</b>','<div class="num">17</div><div class="what"><b>Zen sayings published</b>',s,label="zen ledger")
s=sub(r'<div class="num">30</div><div class="what"><b>Daily jokes told</b>','<div class="num">31</div><div class="what"><b>Daily jokes told</b>',s,label="jokes ledger")
s=sub(r'<div class="num">2</div><div class="what"><b>Stories featured in the Sunday Stories collection</b><span>.*?</span></div>','<div class="num">3</div><div class="what"><b>Stories featured in the Sunday Stories collection</b><span>The Kit Carson Story (Sun Nov 15), The Snowshoe Thompson Story (Sun Nov 22) and The Mormon Emigrant Trail (Sun Nov 29); Sutter&#8217;s Fort is next, Sun Dec 6</span></div>',s,flags=re.S,label="stories ledger")
s=sub(r'<div class="num">30</div><div class="what"><b>Days of publication</b><span>Sat Oct 31 – Sun Nov 29, 2026 — three editions a day and counting</span></div>','<div class="num">31</div><div class="what"><b>Days of publication</b><span>Sat Oct 31 – Mon Nov 30, 2026 — three editions a day and counting</span></div>',s,label="days ledger")
open(p,"w",encoding="utf-8").write(s)
print("stats ok",len(s))
