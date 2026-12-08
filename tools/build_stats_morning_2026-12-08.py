#!/usr/bin/env python3
import re
p="stats.html"
s=open(p,encoding="utf-8").read()
def sub(pattern,repl,html,flags=0,label=""):
    new,n=re.subn(pattern,lambda _: repl,html,count=1,flags=flags)
    if n==0: raise SystemExit(f"pattern not found: {label}")
    return new
s=sub(r'Figures as of Mon Dec 7, 2026, about 5:30 PM PT\.','Figures as of Tue Dec 8, 2026, about 6:00 AM PT.',s,label="stamp")
s=sub(r'Window: Nov 15 – Dec 7, 2026','Window: Nov 15 – Dec 8, 2026',s,label="window")
s=sub(r'<span>Mon Dec 7, as of the stamp above</span>','<span>Tue Dec 8, as of the stamp above</span>',s,label="today span")
s=sub(r'<div class="num">113</div><div class="what"><b>Editions published</b>','<div class="num">114</div><div class="what"><b>Editions published</b>',s,label="editions")
s=sub(r'Sat Oct 31 – Mon Dec 7, 2026 · morning, midday, and evening','Sat Oct 31 – Tue Dec 8, 2026 · morning, midday, and evening',s,label="editions span")
s=sub(r'<div class="num">9h 35m</div><div class="what"><b>Daylight today</b><span>Sunrise 7:07 AM · sunset 4:42 PM · Mon Dec 7</span></div>','<div class="num">9h 33m</div><div class="what"><b>Daylight today</b><span>Sunrise 7:08 AM · sunset 4:41 PM · Tue Dec 8</span></div>',s,label="daylight")
s=sub(r'<div class="num">39°</div><div class="what"><b>Tonight&#8217;s forecast low</b><span>.*?</span></div>','<div class="num">41°</div><div class="what"><b>Tonight&#8217;s forecast low</b><span>A forecast, not a measurement: NWS, via the Morning Edition (Tue night, Dec 8) — clear, low near 41</span></div>',s,flags=re.S,label="low")
s=sub(r'<div class="num">[^<]*</div><div class="what"><b>Restrictions on the foothill routes at the evening read</b><span>.*?</span></div>','<div class="num">No chain control anywhere on the crest</div><div class="what"><b>Restrictions on the foothill routes at the morning read</b><span>Caltrans, 6:01 AM, Tue Dec 8: no chain control on any crossing — SR-88 over Carson Pass stands open with no restrictions; SR-49, SR-124, SR-104 and SR-26 carry no restrictions in the beat</span></div>',s,flags=re.S,label="restrictions")
s=sub(r'<div class="num">[^<]*</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>.*?</span></div>','<div class="num">7·0·11</div><div class="what"><b>Sierra passes: closed · chain controls · fully open</b><span>The table as carried in the Morning Edition (Tue Dec 8) — 21 crossings, refreshed from this morning&#8217;s Caltrans reads of every California crossing route: the winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road (7 closed); no crossing carries chain control; eleven crossings read fully open, Carson Pass among them; and three Nevada-side passes are marked check-before-you-go — NDOT could not be freshly read this morning, so those rows carry their last known status with its read time stated</span></div>',s,flags=re.S,label="passes")
s=sub(r'<div class="num">\d+</div><div class="what"><b>Incidents on the CHP board at the evening read</b><span>.*?</span></div>','<div class="num">3</div><div class="what"><b>Incidents on the CHP board at the morning read</b><span>6:01 AM, Tue Dec 8 — three incidents on the Stockton board: a solo-vehicle collision on SR-4 at Hunt Road in the San Andreas area, defective signals at O&#8217;Byrnes Ferry Road, and debris on southbound I-5 in Stockton; none in the beat, and no chain-control posting for the Amador patch</span></div>',s,flags=re.S,label="chp")
s=sub(r'Counted from today&#8217;s paper \(Mon Dec 7\)','Counted from today&#8217;s paper (Tue Dec 8)',s,label="counted-from date")
s=sub(r'<div class="num">2</div><div class="what"><b>Events in Today in the Foothills</b><span>.*?</span></div>','<div class="num">4</div><div class="what"><b>Events in Today in the Foothills</b><span>Today&#8217;s cards, Tue Dec 8 — Coffee &amp; Conversations in Jackson and Tapas Tuesday in Plymouth, plus Jackson&#8217;s two season-long light displays, the Tunnel of Lights and the Great Christmas Light Show</span></div>',s,flags=re.S,label="today count")
s=sub(r'<div class="num">22</div><div class="what"><b>Road Markers of the Day featured so far</b><span>.*?</span></div>','<div class="num">23</div><div class="what"><b>Road Markers of the Day featured so far</b><span>No. 23 — Robinson&#8217;s Ferry, Calaveras County — ran today (Tue Dec 8); No. 22 was Foresthill School Bell</span></div>',s,flags=re.S,label="markers ledger")
s=sub(r'<div class="num">24</div><div class="what"><b>Zen sayings published</b>','<div class="num">25</div><div class="what"><b>Zen sayings published</b>',s,label="zen ledger")
s=sub(r'<div class="num">38</div><div class="what"><b>Daily jokes told</b>','<div class="num">39</div><div class="what"><b>Daily jokes told</b>',s,label="jokes ledger")
s=sub(r'<div class="num">38</div><div class="what"><b>Days of publication</b><span>Sat Oct 31 – Mon Dec 7, 2026 — three editions a day and counting</span></div>','<div class="num">39</div><div class="what"><b>Days of publication</b><span>Sat Oct 31 – Tue Dec 8, 2026 — three editions a day and counting</span></div>',s,label="days ledger")
open(p,"w",encoding="utf-8").write(s)
print("stats ok",len(s))
