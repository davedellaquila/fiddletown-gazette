#!/usr/bin/env python3
import re
p="stats.html"
s=open(p,encoding="utf-8").read()
def sub(pattern,repl,html,flags=0,label=""):
    new,n=re.subn(pattern,lambda _: repl,html,count=1,flags=flags)
    if n==0: raise SystemExit(f"pattern not found: {label}")
    return new
s=sub(r'Figures as of Sun Dec 6, 2026, about 12:30 PM PT\.','Figures as of Sun Dec 6, 2026, about 5:30 PM PT.',s,label="stamp")
s=sub(r'<div class="num">109</div><div class="what"><b>Editions published</b>','<div class="num">110</div><div class="what"><b>Editions published</b>',s,label="editions")
s=sub(r'A forecast, not a measurement: NWS, via the Midday Edition \(Sun night, Dec 6\) — mostly clear, low near 37','A forecast, not a measurement: NWS, via the Evening Edition (Sun night, Dec 6) — mostly clear, low near 37',s,label="low")
s=sub(r'<div class="num">[^<]*</div><div class="what"><b>Restrictions on the foothill routes at the midday read</b><span>.*?</span></div>','<div class="num">Chain control on SR-89 only</div><div class="what"><b>Restrictions on the foothill routes at the evening read</b><span>Caltrans, 5:27 PM, Sun Dec 6: chain control on SR-89 over Luther Pass only — SR-88 over Carson Pass stands open with no restrictions; SR-49, SR-124, SR-104 and SR-26 carry no restrictions in the beat</span></div>',s,flags=re.S,label="restrictions")
s=sub(r'<div class="num">[^<]*</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>.*?</span></div>','<div class="num">7·1·10</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>The table as carried in the Evening Edition (Sun Dec 6) — 21 crossings, Morgan Summit to Tioga, every California row re-read fresh at 5:27 PM today under the week&#8217;s full-fresh-read instruction (tonight&#8217;s edition is that instruction&#8217;s last scheduled run): the winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road (7 closed); chain control stands on one crossing — Luther Pass; ten crossings read fully open, Carson Pass among them; and three Nevada-side passes are marked check-before-you-go — NDOT could not be freshly read this evening, so those rows carry their last known status with its read time stated</span></div>',s,flags=re.S,label="passes")
s=sub(r'<div class="num">\d+</div><div class="what"><b>Incidents on the CHP board at the midday read</b><span>.*?</span></div>','<div class="num">4</div><div class="what"><b>Incidents on the CHP board at the evening read</b><span>5:27 PM, Sun Dec 6 — four incidents on the Stockton board: the Amador / Calaveras chain-control posting (SR-88 and SR-4 with no chain controls; R2 on Mt. Reba Road), a traffic hazard on SR-49 at SR-26 in the San Andreas area, a fire report on SR-99 in Stockton, and construction assistance at Tracy; none in the beat&#8217;s core towns</span></div>',s,flags=re.S,label="chp")
s=sub(r'<div class="num">\d+</div><div class="what"><b>Collisions in the beat today</b><span>.*?</span></div>','<div class="num">0</div><div class="what"><b>Collisions in the beat today</b><span>None at the evening read — the board&#8217;s one foothills item is a traffic hazard (a slow vehicle with traffic backed up behind it) on SR-49 at SR-26, not a collision</span></div>',s,flags=re.S,label="collisions")
open(p,"w",encoding="utf-8").write(s)
print("stats ok",len(s))
