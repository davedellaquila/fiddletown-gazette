#!/usr/bin/env python3
import re
p="stats.html"
s=open(p,encoding="utf-8").read()
def sub(pattern,repl,html,flags=0,label=""):
    new,n=re.subn(pattern,lambda _: repl,html,count=1,flags=flags)
    if n==0: raise SystemExit(f"pattern not found: {label}")
    return new

s=sub(r'Figures as of Mon Nov 30, 2026, about 12:30 PM PT\.','Figures as of Mon Nov 30, 2026, about 5:30 PM PT.',s,label="stamp")
s=sub(r'<div class="num" id="st-total">317</div>','<div class="num" id="st-total">320</div>',s,label="total")
s=sub(r'<div class="num" id="st-today">12</div>','<div class="num" id="st-today">15</div>',s,label="today")
s=sub(r'<div class="num">91</div><div class="what"><b>Editions published</b>','<div class="num">92</div><div class="what"><b>Editions published</b>',s,label="editions")
# Weather & Roads
s=sub(r'<div class="num">47°</div><div class="what"><b>Tonight&#8217;s forecast low</b><span>.*?</span></div>','<div class="num">47°</div><div class="what"><b>Tonight&#8217;s forecast low</b><span>A forecast, not a measurement: NWS, via the Evening Edition (Mon night, Nov 30) — a chance of rain before 10 PM, showers and thunderstorms 10 PM–1 AM, then rain; low near 47, rising to around 49 overnight; a quarter to half an inch of rain possible</span></div>',s,flags=re.S,label="low")
s=sub(r'<div class="num">None</div><div class="what"><b>Restrictions on the foothill routes at the midday read</b><span>.*?</span></div>','<div class="num">None</div><div class="what"><b>Restrictions on the foothill routes at the evening read</b><span>Caltrans, 5:26–5:27 PM, Mon Nov 30: no restrictions on any of the five — SR-88 over Carson Pass stayed open with no chain control all day after the morning&#8217;s R2 was lifted (CHP CAD log, 8:45 AM); SR-49, SR-124, SR-104 and SR-26 report no restrictions</span></div>',s,flags=re.S,label="restrictions")
s=sub(r'<div class="num">7·1·10</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>.*?</span></div>','<div class="num">7·1·10</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>The table as carried in the Evening Edition (Mon Nov 30) — 21 crossings, Morgan Summit to Tioga, every California row re-read fresh at 5:26–5:27 PM today: the winter closures hold on SR-4, SR-108, SR-120 and Monitor Pass (7 closed); Donner Summit is the one chain-control row (I-80 truck screening at Applegate and Mogul); ten crossings read fully open, Carson Pass among them; US-395&#8217;s high-wind advisory widened to Bishop–state line (Conway Summit&#8217;s stretch included); and three Nevada-side passes are marked check-before-you-go — NDOT could not be freshly read this evening, so those rows carry their last known status with its read time stated</span></div>',s,flags=re.S,label="passes wording")
# Accidents & the Wire
s=sub(r'<div class="num">1</div><div class="what"><b>Incidents on the CHP board at the midday read</b><span>.*?</span></div>','<div class="num">2</div><div class="what"><b>Incidents on the CHP board at the evening read</b><span>5:27 PM, Mon Nov 30 — two incidents on the Stockton board: the SR-88 chain-control posting (Incident 0253), whose log&#8217;s standing line reads no chain control, and a car fire on the Downing Ave off-ramp at I-5 in Stockton (Incident 0217); no closure is posted and nothing stands in the beat</span></div>',s,flags=re.S,label="chp count")
s=sub(r'<div class="num">0</div><div class="what"><b>Collisions in the beat today</b><span>.*?</span></div>','<div class="num">0</div><div class="what"><b>Collisions in the beat today</b><span>None at the evening read — the board&#8217;s two items are the SR-88 chain-control posting and the Stockton car fire, neither a collision in the beat</span></div>',s,flags=re.S,label="beat collisions")
s=sub(r'still off it at midday \(Mon Nov 30\)','still off it at the evening read (Mon Nov 30)',s,label="dogs")
open(p,"w",encoding="utf-8").write(s)
print("stats ok",len(s))
