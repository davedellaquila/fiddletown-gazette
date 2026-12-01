#!/usr/bin/env python3
import re
p="stats.html"
s=open(p,encoding="utf-8").read()
def sub(pattern,repl,html,flags=0,label=""):
    new,n=re.subn(pattern,lambda _: repl,html,count=1,flags=flags)
    if n==0: raise SystemExit(f"pattern not found: {label}")
    return new

s=sub(r'Figures as of Mon Nov 30, 2026, about 5:30 PM PT\.','Figures as of Tue Dec 1, 2026, about 6:00 AM PT.',s,label="stamp")
s=sub(r'Window: Nov 15 – Nov 30, 2026','Window: Nov 15 – Dec 1, 2026',s,label="window")
s=sub(r'<span>Mon Nov 30, as of the stamp above</span>','<span>Tue Dec 1, as of the stamp above</span>',s,label="today span")
s=sub(r'<div class="num">92</div><div class="what"><b>Editions published</b>','<div class="num">93</div><div class="what"><b>Editions published</b>',s,label="editions")
s=sub(r'Sat Oct 31 – Mon Nov 30, 2026 · morning, midday, and evening','Sat Oct 31 – Tue Dec 1, 2026 · morning, midday, and evening',s,label="editions span")
# Weather & Roads
s=sub(r'<div class="num">9h 42m</div><div class="what"><b>Daylight today</b><span>Sunrise 7:00 AM · sunset 4:42 PM · Mon Nov 30</span></div>','<div class="num">9h 41m</div><div class="what"><b>Daylight today</b><span>Sunrise 7:01 AM · sunset 4:42 PM · Tue Dec 1</span></div>',s,label="daylight")
s=sub(r'<div class="num">5h 10m</div>','<div class="num">5h 11m</div>',s,label="daylight lost")
s=sub(r'<div class="num">47°</div><div class="what"><b>Tonight&#8217;s forecast low</b><span>.*?</span></div>','<div class="num">43°</div><div class="what"><b>Tonight&#8217;s forecast low</b><span>A forecast, not a measurement: NWS, via the Morning Edition (Tue night, Dec 1) — partly cloudy, low near 43, rising to around 46 overnight</span></div>',s,flags=re.S,label="low")
s=sub(r'<div class="num">None</div><div class="what"><b>Restrictions on the foothill routes at the evening read</b><span>.*?</span></div>','<div class="num">Chain control</div><div class="what"><b>Restrictions on the foothill routes at the morning read</b><span>Caltrans, 6:02 AM, Tue Dec 1: SR-88 carries R2 chain control over Carson Pass (chains required except 4WD with snow tires, Peddler Hill to Picketts Junction); SR-49, SR-124 and SR-104 report no restrictions in the beat; SR-26&#8217;s only control is nighttime construction in San Joaquin County</span></div>',s,flags=re.S,label="restrictions")
s=sub(r'<div class="num">7·1·10</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>.*?</span></div>','<div class="num">7·3·8</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>The table as carried in the Morning Edition (Tue Dec 1) — 21 crossings, Morgan Summit to Tioga, every California row re-read fresh at 6:02–6:04 AM today under the week&#8217;s full-fresh-read instruction: the winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road (7 closed); three chain-control rows — Carson Pass (SR-88, R2), Donner Summit (I-80, chains plus truck screening) and Yuba Pass (SR-49, Bassetts to Sattley); eight crossings read fully open; US-395&#8217;s high-wind advisory still runs Bishop to the Nevada line (Conway Summit&#8217;s stretch included); and three Nevada-side passes are marked check-before-you-go — NDOT could not be freshly read this morning, so those rows carry their last known status with its read time stated</span></div>',s,flags=re.S,label="passes wording")
# Accidents & the Wire
s=sub(r'<div class="num">2</div><div class="what"><b>Incidents on the CHP board at the evening read</b><span>.*?</span></div>','<div class="num">4</div><div class="what"><b>Incidents on the CHP board at the morning read</b><span>6:03 AM, Tue Dec 1 — four incidents on the Stockton board: the SR-88 chain control over Carson Pass (Incident 0026, R2, Peddler Vista to Red Lake Creek), a no-injury deer collision on SR-88 at SR-104 (Incident 0033, 5:38 AM), and two unknown-injury collisions in Tracy; no closure posted</span></div>',s,flags=re.S,label="chp count")
s=sub(r'<div class="num">0</div><div class="what"><b>Collisions in the beat today</b><span>.*?</span></div>','<div class="num">1</div><div class="what"><b>Collisions in the beat today</b><span>One at the morning read — the SR-88 / SR-104 deer strike (Incident 0033, 5:38 AM, no injuries, vehicle driveable); the board&#8217;s other collisions are both in Tracy</span></div>',s,flags=re.S,label="beat collisions")
s=sub(r'still off it at the evening read \(Mon Nov 30\)','still off it this morning (Tue Dec 1)',s,label="dogs")
# Wine & Around Town
s=sub(r'Counted from today&#8217;s paper \(Mon Nov 30\)','Counted from today&#8217;s paper (Tue Dec 1)',s,label="counted-from date")
s=sub(r'<div class="num">2</div><div class="what"><b>Events in Today in the Foothills</b><span>.*?</span></div>','<div class="num">6</div><div class="what"><b>Events in Today in the Foothills</b><span>Today&#8217;s cards, Tue Dec 1 — Giving Tuesday: Coffee &amp; Conversations, the Community Center&#8217;s porch donations, Tapas Tuesday at Krissie Vineyards, the FNRW at Amador Giving Tuesday, and Jackson&#8217;s Tunnel of Lights and Great Christmas Light Show</span></div>',s,flags=re.S,label="today count")
# Fun Ledger
s=sub(r'<div class="num">15</div><div class="what"><b>Road Markers of the Day featured so far</b><span>No\. 15 — Rocklin Hose Company No\. 1, Rocklin — ran today \(Mon Nov 30\); No\. 14 was Truckee Trail - Forks Right &amp; Left</span></div>','<div class="num">16</div><div class="what"><b>Road Markers of the Day featured so far</b><span>No. 16 — Lower Fairchild Building, Placerville — ran today (Tue Dec 1); No. 15 was Rocklin Hose Company No. 1</span></div>',s,label="markers ledger")
s=sub(r'<div class="num">17</div><div class="what"><b>Zen sayings published</b>','<div class="num">18</div><div class="what"><b>Zen sayings published</b>',s,label="zen ledger")
s=sub(r'<div class="num">31</div><div class="what"><b>Daily jokes told</b>','<div class="num">32</div><div class="what"><b>Daily jokes told</b>',s,label="jokes ledger")
s=sub(r'<div class="num">31</div><div class="what"><b>Days of publication</b><span>Sat Oct 31 – Mon Nov 30, 2026 — three editions a day and counting</span></div>','<div class="num">32</div><div class="what"><b>Days of publication</b><span>Sat Oct 31 – Tue Dec 1, 2026 — three editions a day and counting</span></div>',s,label="days ledger")
open(p,"w",encoding="utf-8").write(s)
print("stats ok",len(s))
