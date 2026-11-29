#!/usr/bin/env python3
import re
p="stats.html"; s=open(p,encoding="utf-8").read()
def sub(old,new,label):
    global s
    assert old in s, label
    s=s.replace(old,new,1)
sub('Figures as of Sat Nov 28, 2026, about 12:30 PM PT.','Figures as of Sat Nov 28, 2026, about 5:30 PM PT.','stamp')
sub('<div class="num" id="st-total">277</div>','<div class="num" id="st-total">281</div>','total')
sub('<div class="num" id="st-today">14</div>','<div class="num" id="st-today">18</div>','today')
sub('<div class="num">85</div><div class="what"><b>Editions published</b>','<div class="num">86</div><div class="what"><b>Editions published</b>','editions')
sub('<div class="bar-row"><span class="bar-label">Sat Nov 28</span><span class="bar-track"><span class="bar-fill partial" style="width:34%"></span></span><span class="bar-num">14</span></div>',
    '<div class="bar-row"><span class="bar-label">Sat Nov 28</span><span class="bar-track"><span class="bar-fill partial" style="width:44%"></span></span><span class="bar-num">18</span></div>','today bar')
sub('via the Midday Edition (Sat night, Nov 28)','via the Evening Edition (Sat night, Nov 28)','low source')
sub('<b>Restrictions on the foothill routes at midday</b><span>Caltrans, 12:32 PM, Sat Nov 28: SR-49, SR-88, SR-26 and SR-104 all report no restrictions — no closures, no one-way control, and no chain control</span>',
    '<b>Restrictions on the foothill routes this evening</b><span>Caltrans, 5:26 PM, Sat Nov 28: SR-49, SR-88, SR-124, SR-104 and SR-26 all report no restrictions — no closures, no one-way control, and no chain control (the CHP is providing traffic control at the SR-49 / SR-26 collision scene — see the wire card below)</span>','restrictions')
sub('The table as carried in the Midday Edition (Sat Nov 28) — 21 crossings, Morgan Summit to Tioga; refreshed from the morning&#8217;s Caltrans reads and Nevada 511, with SR-88 re-checked clear at midday (12:32 PM);',
    'The table as carried in the Evening Edition (Sat Nov 28) — 21 crossings, Morgan Summit to Tioga; refreshed from the morning&#8217;s Caltrans reads and Nevada 511, with SR-88 re-checked clear this evening (5:26 PM);','passes wording')
sub('<div class="num">1</div><div class="what"><b>Incidents on the CHP board at the midday read</b><span>12:30 PM, Sat Nov 28 — one incident on the Stockton board: a major-injury head-on collision on SR-4 at Jack Tone Rd in Stockton (reported 11:31 AM, partially blocking both directions); the Stockton–Amador region reads zero — nothing in the beat, and no chain control</span>',
    '<div class="num">3</div><div class="what"><b>Incidents on the CHP board at the evening read</b><span>5:26 PM, Sat Nov 28 — three incidents on the Stockton board: traffic control at a two-vehicle collision at SR-49 / SR-26 (logged 5:09 PM, San Andreas area), a traffic hazard on SR-99 in Stockton (4:59 PM), and a major-injury collision on SR-120 in Stockton (4:02 PM); no chain control</span>','chp')
sub('<div class="num">0</div><div class="what"><b>Collisions in the beat today</b><span>None — neither the morning nor the midday board has carried a collision in the beat today (Sat Nov 28); both boards&#8217; only incidents were in Stockton</span>',
    '<div class="num">1</div><div class="what"><b>Collisions in the beat today</b><span>One, at the evening read — the two-vehicle collision at SR-49 / SR-26 south of Mokelumne Hill (logged 5:09 PM, Sat Nov 28), with traffic control being provided; the morning and midday boards carried no collision in the beat, their only incidents in Stockton</span>','beat')
sub('gone from the CHP board at the morning read and still off it this morning (Sat Nov 28)',
    'gone from the CHP board at the morning read and still off it this evening (Sat Nov 28)','dogs')
open(p,"w",encoding="utf-8").write(s); print("stats ok")
