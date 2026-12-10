#!/usr/bin/env python3
import re
p="stats.html"
s=open(p,encoding="utf-8").read()
def sub(pattern,repl,html,flags=0,label=""):
    new,n=re.subn(pattern,lambda _: repl,html,count=1,flags=flags)
    if n==0: raise SystemExit(f"pattern not found: {label}")
    return new
s=sub(r'Figures as of Wed Dec 9, 2026, about 12:30 PM PT\.','Figures as of Wed Dec 9, 2026, about 5:30 PM PT.',s,label="stamp")
s=sub(r'<div class="num">118</div><div class="what"><b>Editions published</b>','<div class="num">119</div><div class="what"><b>Editions published</b>',s,label="editions")
s=sub(r'A forecast, not a measurement: NWS, via the Midday Edition \(Wed night, Dec 9\) — clear, low near 44','A forecast, not a measurement: NWS, via the Evening Edition (Wed night, Dec 9) — clear, low near 44',s,label="low")
s=sub(r'<div class="num">[^<]*</div><div class="what"><b>Restrictions on the foothill routes at the midday read</b><span>.*?</span></div>','<div class="num">No chain control anywhere on the crest</div><div class="what"><b>Restrictions on the foothill routes at the evening read</b><span>Caltrans, 5:27 PM, Wed Dec 9: no chain control on any crossing — SR-88 over Carson Pass stands open with no restrictions reported; SR-49, SR-124, SR-104 and SR-26 carry no daytime restrictions in the beat (SR-49 runs one-way controlled traffic from the SR-26 junction to Main Street in Mokelumne Hill at night through Fri Dec 11)</span></div>',s,flags=re.S,label="restrictions")
s=sub(r'<div class="num">[^<]*</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>.*?</span></div>','<div class="num">7·0·11</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>The table as carried in the Evening Edition (Wed Dec 9) — 21 crossings, Morgan Summit to Tioga, refreshed from the evening Caltrans reads of every California crossing route: the winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road (7 closed); no crossing carries chain control this evening; eleven crossings read open, Carson Pass among them; and three Nevada-side passes are marked check-before-you-go — NDOT could not be freshly read this evening, so those rows carry their last known status with its read time stated</span></div>',s,flags=re.S,label="passes")
s=sub(r'<div class="num">\d+</div><div class="what"><b>Incidents on the CHP board at the midday read</b><span>.*?</span></div>','<div class="num">3</div><div class="what"><b>Incidents on the CHP board at the evening read</b><span>5:26 PM, Wed Dec 9 — three incidents on the Stockton board: a minor-injury collision on Byron Rd at Reeves Rd in the Tracy area, a traffic hazard on southbound I-5 at the Manthey Rd off-ramp, and a no-injury hit-and-run in Stockton; none in the beat, and no chain-control posting for the Amador patch</span></div>',s,flags=re.S,label="chp")
s=sub(r'<div class="num">1</div><div class="what"><b>Collisions in the beat today</b><span>.*?</span></div>','<div class="num">1</div><div class="what"><b>Collisions in the beat today</b><span>One today — the no-injury hit-and-run at Shenandoah Rd / Horseshoe Ln, reported 11:25 AM; it no longer stands on the Stockton board at the evening read</span></div>',s,flags=re.S,label="collisions")
open(p,"w",encoding="utf-8").write(s)
print("stats ok",len(s))
