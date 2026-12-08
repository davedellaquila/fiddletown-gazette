#!/usr/bin/env python3
import re
p="stats.html"
s=open(p,encoding="utf-8").read()
def sub(pattern,repl,html,flags=0,label=""):
    new,n=re.subn(pattern,lambda _: repl,html,count=1,flags=flags)
    if n==0: raise SystemExit(f"pattern not found: {label}")
    return new
s=sub(r'Figures as of Tue Dec 8, 2026, about 6:00 AM PT\.','Figures as of Tue Dec 8, 2026, about 12:30 PM PT.',s,label="stamp")
s=sub(r'<div class="num">114</div><div class="what"><b>Editions published</b>','<div class="num">115</div><div class="what"><b>Editions published</b>',s,label="editions")
s=sub(r'<div class="num">41°</div><div class="what"><b>Tonight&#8217;s forecast low</b><span>.*?</span></div>','<div class="num">42°</div><div class="what"><b>Tonight&#8217;s forecast low</b><span>A forecast, not a measurement: NWS, via the Midday Edition (Tue night, Dec 8) — clear, low near 42</span></div>',s,flags=re.S,label="low")
s=sub(r'<div class="num">[^<]*</div><div class="what"><b>Restrictions on the foothill routes at the morning read</b><span>.*?</span></div>','<div class="num">No chain control anywhere on the crest</div><div class="what"><b>Restrictions on the foothill routes at the midday read</b><span>Caltrans, 12:30 PM, Tue Dec 8: no chain control on any crossing — SR-88 over Carson Pass stands open, with one-way controlled traffic at two maintenance points on SR-88 today until 4:00 PM (east of Kirkwood and at the Nevada State Line); SR-49, SR-124, SR-104 and SR-26 carry no restrictions in the beat</span></div>',s,flags=re.S,label="restrictions")
s=sub(r'<div class="num">[^<]*</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>.*?</span></div>','<div class="num">7·0·11</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>The table as carried in the Midday Edition (Tue Dec 8) — 21 crossings, Morgan Summit to Tioga, refreshed from the midday Caltrans reads of every California crossing route: the winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road (7 closed); no crossing carries chain control at midday; eleven crossings read open, Carson Pass among them (with one-way maintenance traffic on SR-88 until 4:00 PM today); and three Nevada-side passes are marked check-before-you-go — NDOT could not be freshly read at midday, so those rows carry their last known status with its read time stated</span></div>',s,flags=re.S,label="passes")
s=sub(r'<div class="num">\d+</div><div class="what"><b>Incidents on the CHP board at the morning read</b><span>.*?</span></div>','<div class="num">2</div><div class="what"><b>Incidents on the CHP board at the midday read</b><span>12:30 PM, Tue Dec 8 — two incidents on the Stockton board: a traffic collision with an ambulance en route on SR-4 at Commercial Way in San Andreas, and maintenance assistance on Wilcox Road in Stockton; none in the beat, and no chain-control posting for the Amador patch</span></div>',s,flags=re.S,label="chp")
s=sub(r'<div class="num">0</div><div class="what"><b>Collisions in the beat today</b><span>.*?</span></div>','<div class="num">0</div><div class="what"><b>Collisions in the beat today</b><span>None at the midday read — no incident at all stands in the beat on the Stockton board at midday</span></div>',s,flags=re.S,label="collisions")
open(p,"w",encoding="utf-8").write(s)
print("stats ok",len(s))
