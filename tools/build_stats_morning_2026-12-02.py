#!/usr/bin/env python3
import re
p="stats.html"
s=open(p,encoding="utf-8").read()
def sub(pattern,repl,html,flags=0,label=""):
    new,n=re.subn(pattern,lambda _: repl,html,count=1,flags=flags)
    if n==0: raise SystemExit(f"pattern not found: {label}")
    return new

s=sub(r'Figures as of Tue Dec 1, 2026, about 5:30 PM PT\.','Figures as of Wed Dec 2, 2026, about 6:00 AM PT.',s,label="stamp")
s=sub(r'Window: Nov 15 – Dec 1, 2026','Window: Nov 15 – Dec 2, 2026',s,label="window")
s=sub(r'<span>Tue Dec 1, as of the stamp above</span>','<span>Wed Dec 2, as of the stamp above</span>',s,label="today span")
s=sub(r'<div class="num">95</div><div class="what"><b>Editions published</b>','<div class="num">96</div><div class="what"><b>Editions published</b>',s,label="editions")
s=sub(r'Sat Oct 31 – Tue Dec 1, 2026 · morning, midday, and evening','Sat Oct 31 – Wed Dec 2, 2026 · morning, midday, and evening',s,label="editions span")
# Weather & Roads
s=sub(r'<div class="num">9h 41m</div><div class="what"><b>Daylight today</b><span>Sunrise 7:01 AM · sunset 4:42 PM · Tue Dec 1</span></div>','<div class="num">9h 39m</div><div class="what"><b>Daylight today</b><span>Sunrise 7:02 AM · sunset 4:42 PM · Wed Dec 2</span></div>',s,label="daylight")
s=sub(r'<div class="num">5h 11m</div>','<div class="num">5h 13m</div>',s,label="daylight lost")
s=sub(r'<div class="num">43°</div><div class="what"><b>Tonight&#8217;s forecast low</b><span>.*?</span></div>','<div class="num">46°</div><div class="what"><b>Tonight&#8217;s forecast low</b><span>A forecast, not a measurement: NWS, via the Morning Edition (Wed night, Dec 2) — partly cloudy, low near 46, with patchy fog possible between 1 AM and 5 AM</span></div>',s,flags=re.S,label="low")
s=sub(r'<div class="num">None</div><div class="what"><b>Restrictions on the foothill routes at the evening read</b><span>.*?</span></div>','<div class="num">Chain control</div><div class="what"><b>Restrictions on the foothill routes at the morning read</b><span>Caltrans, 6:01 AM, Wed Dec 2: SR-88 carries chain control over Carson Pass (chains required except 4WD with snow tires, Kirkwood to 5 mi west of Picketts Junction); SR-49, SR-124 and SR-104 report no restrictions in the beat; SR-26&#8217;s only control is nighttime construction in San Joaquin County</span></div>',s,flags=re.S,label="restrictions")
s=sub(r'<div class="num">7·1·10</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>.*?</span></div>','<div class="num">7·1·10</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>The table as carried in the Morning Edition (Wed Dec 2) — 21 crossings, Morgan Summit to Tioga, every California row re-read fresh at 6:01 AM today under the week&#8217;s full-fresh-read instruction: the winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road (7 closed); one chain-control row — Carson Pass (SR-88, Kirkwood to Picketts Junction) — with SR-108&#8217;s open lower stretch also chained below its closure; ten crossings read fully open, Yuba Pass and Donner Summit both clear of chain control this morning; and three Nevada-side passes are marked check-before-you-go — NDOT could not be freshly read this morning, so those rows carry their last known status with its read time stated</span></div>',s,flags=re.S,label="passes wording")
# Accidents & the Wire
s=sub(r'<div class="num">4</div><div class="what"><b>Incidents on the CHP board at the evening read</b><span>.*?</span></div>','<div class="num">0</div><div class="what"><b>Incidents on the CHP board at the morning read</b><span>6:02 AM, Wed Dec 2 — the Stockton board is completely empty (&#8220;Number of Incidents: 0&#8221;): no collisions, no closures, and no chain-control posting of its own; the SR-88 chain control in the Safety Wire is Caltrans&#8217; report</span></div>',s,flags=re.S,label="chp count")
s=sub(r'<div class="num">1</div><div class="what"><b>Collisions in the beat today</b><span>.*?</span></div>','<div class="num">0</div><div class="what"><b>Collisions in the beat today</b><span>None at the morning read — the board is empty; yesterday&#8217;s one beat collision, the SR-88 / SR-104 deer strike, cleared the board by the midday read on Dec 1</span></div>',s,flags=re.S,label="beat collisions")
# Wine & Around Town
s=sub(r'Counted from today&#8217;s paper \(Tue Dec 1\)','Counted from today&#8217;s paper (Wed Dec 2)',s,label="counted-from date")
s=sub(r'<div class="num">6</div><div class="what"><b>Events in Today in the Foothills</b><span>.*?</span></div>','<div class="num">4</div><div class="what"><b>Events in Today in the Foothills</b><span>Today&#8217;s cards, Wed Dec 2 — Amador All Stars at Feist Wines, Christmas in Ioneberry R.F.D. in Ione, and Jackson&#8217;s Tunnel of Lights and Great Christmas Light Show</span></div>',s,flags=re.S,label="today count")
# Fun Ledger
s=sub(r'<div class="num">16</div><div class="what"><b>Road Markers of the Day featured so far</b><span>.*?</span></div>','<div class="num">17</div><div class="what"><b>Road Markers of the Day featured so far</b><span>No. 17 — Georgetown Community United Methodist Church, Georgetown — ran today (Wed Dec 2); No. 16 was Lower Fairchild Building</span></div>',s,flags=re.S,label="markers ledger")
s=sub(r'<div class="num">18</div><div class="what"><b>Zen sayings published</b>','<div class="num">19</div><div class="what"><b>Zen sayings published</b>',s,label="zen ledger")
s=sub(r'<div class="num">32</div><div class="what"><b>Daily jokes told</b>','<div class="num">33</div><div class="what"><b>Daily jokes told</b>',s,label="jokes ledger")
s=sub(r'<div class="num">32</div><div class="what"><b>Days of publication</b><span>Sat Oct 31 – Tue Dec 1, 2026 — three editions a day and counting</span></div>','<div class="num">33</div><div class="what"><b>Days of publication</b><span>Sat Oct 31 – Wed Dec 2, 2026 — three editions a day and counting</span></div>',s,label="days ledger")
open(p,"w",encoding="utf-8").write(s)
print("stats ok",len(s))
