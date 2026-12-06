#!/usr/bin/env python3
import re
p="stats.html"
s=open(p,encoding="utf-8").read()
def sub(pattern,repl,html,flags=0,label=""):
    new,n=re.subn(pattern,lambda _: repl,html,count=1,flags=flags)
    if n==0: raise SystemExit(f"pattern not found: {label}")
    return new
s=sub(r'Figures as of Sun Dec 6, 2026, about 6:00 AM PT\.','Figures as of Sun Dec 6, 2026, about 12:30 PM PT.',s,label="stamp")
s=sub(r'<div class="num">108</div><div class="what"><b>Editions published</b>','<div class="num">109</div><div class="what"><b>Editions published</b>',s,label="editions")
s=sub(r'A forecast, not a measurement: NWS, via the Morning Edition \(Sun night, Dec 6\) — partly cloudy, low near 37','A forecast, not a measurement: NWS, via the Midday Edition (Sun night, Dec 6) — mostly clear, low near 37',s,label="low")
s=sub(r'<div class="num">[^<]*</div><div class="what"><b>Restrictions on the foothill routes at the morning read</b><span>.*?</span></div>','<div class="num">Chain control on SR-89 only</div><div class="what"><b>Restrictions on the foothill routes at the midday read</b><span>Caltrans, 12:31 PM, Sun Dec 6: chain control on SR-89 over Luther Pass only — SR-88 over Carson Pass stands open with no restrictions; SR-49, SR-124, SR-104 and SR-26 carry no restrictions in the beat</span></div>',s,flags=re.S,label="restrictions")
s=sub(r'<div class="num">[^<]*</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>.*?</span></div>','<div class="num">7·1·10</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>The table as carried in the Midday Edition (Sun Dec 6) — 21 crossings, Morgan Summit to Tioga, every California row re-read fresh at 12:31 PM today under the week&#8217;s full-fresh-read instruction: the winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road (7 closed); chain control stands on one crossing — Luther Pass; ten crossings read fully open, Carson Pass among them; and three Nevada-side passes are marked check-before-you-go — NDOT could not be freshly read at midday, so those rows carry their last known status with its read time stated</span></div>',s,flags=re.S,label="passes")
s=sub(r'<div class="num">\d+</div><div class="what"><b>Incidents on the CHP board at the morning read</b><span>.*?</span></div>','<div class="num">7</div><div class="what"><b>Incidents on the CHP board at the midday read</b><span>12:31 PM, Sun Dec 6 — seven incidents on the Stockton board: the Amador / Calaveras chain-control posting (SR-88 and SR-4 with no chain controls; R2 on Mt. Reba Road), a live-or-dead animal report on SR-49 at Redhill Rd in the San Andreas area, and five west of the beat near Stockton and Tracy; none in the beat</span></div>',s,flags=re.S,label="chp")
s=sub(r'<div class="num">\d+</div><div class="what"><b>Collisions in the beat today</b><span>.*?</span></div>','<div class="num">0</div><div class="what"><b>Collisions in the beat today</b><span>None at the midday read — no incident at all stands in the beat on the Stockton board at midday</span></div>',s,flags=re.S,label="collisions")
open(p,"w",encoding="utf-8").write(s)
print("stats ok",len(s))
