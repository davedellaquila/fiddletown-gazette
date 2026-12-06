#!/usr/bin/env python3
import re
p="stats.html"
s=open(p,encoding="utf-8").read()
def sub(pattern,repl,html,flags=0,label=""):
    new,n=re.subn(pattern,lambda _: repl,html,count=1,flags=flags)
    if n==0: raise SystemExit(f"pattern not found: {label}")
    return new
s=sub(r'Figures as of Sat Dec 5, 2026, about 12:30 PM PT\.','Figures as of Sat Dec 5, 2026, about 5:30 PM PT.',s,label="stamp")
s=sub(r'<div class="num">106</div><div class="what"><b>Editions published</b>','<div class="num">107</div><div class="what"><b>Editions published</b>',s,label="editions")
s=sub(r'A forecast, not a measurement: NWS, via the Midday Edition \(Sat night, Dec 5\) — mostly cloudy, low near 36','A forecast, not a measurement: NWS, via the Evening Edition (Sat night, Dec 5) — mostly cloudy, low near 36',s,label="low")
s=sub(r'<div class="num">[^<]*</div><div class="what"><b>Restrictions on the foothill routes at the midday read</b><span>.*?</span></div>','<div class="num">Chain control on SR-89 only</div><div class="what"><b>Restrictions on the foothill routes at the evening read</b><span>Caltrans, 5:26 PM, Sat Dec 5: chain control on SR-89 over Luther Pass only — SR-88 over Carson Pass stays open with no restrictions after its midday lift; SR-49, SR-124, SR-104 and SR-26 carry no restrictions in the beat</span></div>',s,flags=re.S,label="restrictions")
s=sub(r'<div class="num">[^<]*</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>.*?</span></div>','<div class="num">7·1·10</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>The table as carried in the Evening Edition (Sat Dec 5) — 21 crossings, Morgan Summit to Tioga, every California row re-read fresh at 5:26 PM today under the week&#8217;s full-fresh-read instruction: the winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road (7 closed); chain control stands on one crossing — Luther Pass; ten crossings read fully open, Carson Pass among them; and three Nevada-side passes are marked check-before-you-go — NDOT could not be freshly read this evening, so those rows carry their last known status with its read time stated</span></div>',s,flags=re.S,label="passes")
s=sub(r'<div class="num">\d+</div><div class="what"><b>Incidents on the CHP board at the midday read</b><span>.*?</span></div>','<div class="num">2</div><div class="what"><b>Incidents on the CHP board at the evening read</b><span>5:26 PM, Sat Dec 5 — two incidents on the Stockton board, both west of the beat (a no-injury hit-and-run on I-80 at Greenback Lane and an animal hazard on SR-120 at Main St); no chain-control posting on the board, and the midday SR-88 traffic-control posting in the beat has cleared</span></div>',s,flags=re.S,label="chp")
s=sub(r'<div class="num">\d+</div><div class="what"><b>Collisions in the beat today</b><span>.*?</span></div>','<div class="num">0</div><div class="what"><b>Collisions in the beat today</b><span>None at the evening read — no incident at all stands in the beat on the Stockton board this evening</span></div>',s,flags=re.S,label="collisions")
open(p,"w",encoding="utf-8").write(s)
print("stats ok",len(s))
