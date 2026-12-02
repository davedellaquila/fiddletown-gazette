#!/usr/bin/env python3
import re
p="stats.html"
s=open(p,encoding="utf-8").read()
def sub(pattern,repl,html,flags=0,label=""):
    new,n=re.subn(pattern,lambda _: repl,html,count=1,flags=flags)
    if n==0: raise SystemExit(f"pattern not found: {label}")
    return new

s=sub(r'Figures as of Tue Dec 1, 2026, about 12:30 PM PT\.','Figures as of Tue Dec 1, 2026, about 5:30 PM PT.',s,label="stamp")
s=sub(r'<div class="num" id="st-total">326</div>','<div class="num" id="st-total">332</div>',s,label="total")
s=sub(r'<div class="num" id="st-today">6</div>','<div class="num" id="st-today">8</div>',s,label="today")
s=sub(r'<div class="num">94</div><div class="what"><b>Editions published</b>','<div class="num">95</div><div class="what"><b>Editions published</b>',s,label="editions")
s=sub(r'<div class="num">43°</div><div class="what"><b>Tonight&#8217;s forecast low</b><span>.*?</span></div>','<div class="num">43°</div><div class="what"><b>Tonight&#8217;s forecast low</b><span>A forecast, not a measurement: NWS, via the Evening Edition (Tue night, Dec 1) — partly cloudy, low near 43, rising to around 45 overnight</span></div>',s,flags=re.S,label="low")
s=sub(r'<div class="num">None</div><div class="what"><b>Restrictions on the foothill routes at the midday read</b><span>.*?</span></div>','<div class="num">None</div><div class="what"><b>Restrictions on the foothill routes at the evening read</b><span>Caltrans, 5:27 PM, Tue Dec 1: no restrictions on any of the five in the beat — the morning&#8217;s R2 chain control on SR-88 over Carson Pass was lifted at 11:24 AM (CHP CAD log) and stays off tonight; SR-49, SR-124 and SR-104 report no restrictions; SR-26&#8217;s only control is nighttime construction in San Joaquin County</span></div>',s,flags=re.S,label="restrictions")
s=sub(r'<div class="num">7·1·10</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>.*?</span></div>','<div class="num">7·1·10</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>The table as carried in the Evening Edition (Tue Dec 1) — 21 crossings, Morgan Summit to Tioga, every California row re-read fresh at 5:27 PM today under the week&#8217;s full-fresh-read instruction: the winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road (7 closed); one chain-control row — Donner Summit (I-80, truck screening only this evening; no passenger-car requirement); ten crossings read fully open, Carson Pass and Yuba Pass among them after the morning&#8217;s lifted controls; and three Nevada-side passes are marked check-before-you-go — NDOT could not be freshly read this evening, so those rows carry their last known status with its read time stated</span></div>',s,flags=re.S,label="passes wording")
s=sub(r'<div class="num">3</div><div class="what"><b>Incidents on the CHP board at the midday read</b><span>.*?</span></div>','<div class="num">4</div><div class="what"><b>Incidents on the CHP board at the evening read</b><span>5:28 PM, Tue Dec 1 — four incidents on the Stockton board: the SR-88 chain-control posting (Incident 0026, its log&#8217;s last entries still the 11:24 AM &#8220;NO CHAIN CONTROL&#8221;), a no-injury vehicle-into-power-pole collision on Little John Rd at Quiver St near San Andreas (Incident 0218 — power lines across the roadway, in neighboring Calaveras County), and two collisions on the I-5 / SR-4 connector in Stockton, both outside the beat; no incident stands in the Amador beat</span></div>',s,flags=re.S,label="chp count")
s=sub(r'<div class="num">1</div><div class="what"><b>Collisions in the beat today</b><span>.*?</span></div>','<div class="num">1</div><div class="what"><b>Collisions in the beat today</b><span>One so far today — the SR-88 / SR-104 deer strike (Incident 0033, 5:38 AM, no injuries, vehicle driveable), which cleared the board by the midday read; no collision stands in the Amador beat this evening</span></div>',s,flags=re.S,label="beat collisions")
s=sub(r'still off it at midday \(Tue Dec 1\)','still off it this evening (Tue Dec 1)',s,label="dogs")
open(p,"w",encoding="utf-8").write(s)
print("stats ok",len(s))
