#!/usr/bin/env python3
import re
p="stats.html"; s=open(p,encoding="utf-8").read()
def sub(old,new,label):
    global s
    assert old in s, label
    s=s.replace(old,new,1)
sub('Figures as of Sat Nov 28, 2026, about 6:00 AM PT.','Figures as of Sat Nov 28, 2026, about 12:30 PM PT.','stamp')
sub('<div class="num" id="st-total">263</div>','<div class="num" id="st-total">277</div>','total')
sub('<div class="num" id="st-today">0</div>','<div class="num" id="st-today">14</div>','today')
sub('<div class="num">84</div><div class="what"><b>Editions published</b>','<div class="num">85</div><div class="what"><b>Editions published</b>','editions')
sub('<div class="bar-row"><span class="bar-label">Sat Nov 28</span><span class="bar-track"><span class="bar-fill partial" style="width:0%"></span></span><span class="bar-num">0</span></div>',
    '<div class="bar-row"><span class="bar-label">Sat Nov 28</span><span class="bar-track"><span class="bar-fill partial" style="width:34%"></span></span><span class="bar-num">14</span></div>','today bar')
sub('<b>Restrictions on the foothill routes this morning</b><span>Caltrans, 6:08 AM, Sat Nov 28: SR-49, SR-88, SR-124 and SR-104 all report no restrictions — no closures, no one-way control, and no chain control</span>',
    '<b>Restrictions on the foothill routes at midday</b><span>Caltrans, 12:32 PM, Sat Nov 28: SR-49, SR-88, SR-26 and SR-104 all report no restrictions — no closures, no one-way control, and no chain control</span>','restrictions')
sub('The table as carried in the Morning Edition (Sat Nov 28) — 21 crossings, Morgan Summit to Tioga; the whole table refreshed from this morning&#8217;s Caltrans reads (6:08 AM) and Nevada 511;',
    'The table as carried in the Midday Edition (Sat Nov 28) — 21 crossings, Morgan Summit to Tioga; refreshed from the morning&#8217;s Caltrans reads and Nevada 511, with SR-88 re-checked clear at midday (12:32 PM);','passes wording')
sub('<b>Incidents on the CHP board at the morning read</b><span>6:09 AM, Sat Nov 28 — one incident on the Stockton board: a no-injury collision on N Hwy-99 at Eight Mile Rd in Stockton (reported 4:57 AM); nothing in the beat, and no chain control</span>',
    '<b>Incidents on the CHP board at the midday read</b><span>12:30 PM, Sat Nov 28 — one incident on the Stockton board: a major-injury head-on collision on SR-4 at Jack Tone Rd in Stockton (reported 11:31 AM, partially blocking both directions); the Stockton–Amador region reads zero — nothing in the beat, and no chain control</span>','chp')
sub('<span>None — the morning board&#8217;s only incident is the Stockton collision on Hwy 99 (Sat Nov 28)</span>',
    '<span>None — neither the morning nor the midday board has carried a collision in the beat today (Sat Nov 28); both boards&#8217; only incidents were in Stockton</span>','beat')
sub('via the Morning Edition (Sat night, Nov 28)','via the Midday Edition (Sat night, Nov 28)','low source')
open(p,"w",encoding="utf-8").write(s); print("stats ok")
