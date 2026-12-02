#!/usr/bin/env python3
import re
p="index.html"
html=open(p,encoding="utf-8").read()
def block_span(html,id_attr,tag="div"):
    m=re.search(r'(<%s[^>]*id="%s"[^>]*>)'%(tag,re.escape(id_attr)),html)
    if not m: raise SystemExit(f"not found {id_attr}")
    start=m.end(); depth=1; pat=re.compile(r'</?%s\b[^>]*>'%tag)
    for mm in pat.finditer(html,start):
        if mm.group(0).startswith('</'):
            depth-=1
            if depth==0: return start,mm.start()
        elif not mm.group(0).endswith('/>'): depth+=1
    raise SystemExit("unbalanced")
def replace_block(html,id_attr,new_inner,tag="div"):
    s,e=block_span(html,id_attr,tag); return html[:s]+new_inner+html[e:]
def sub(pattern,repl,html,flags=0,label=""):
    new,n=re.subn(pattern,lambda _: repl,html,count=1,flags=flags)
    if n==0: raise SystemExit(f"pattern not found: {label or pattern[:90]}")
    return new

html=sub(r'<meta name="fg-edition" content="2026-12-02-morning">','<meta name="fg-edition" content="2026-12-02-midday">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Midday Edition — published 12:30 PM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
# Masthead fx rotation: N = 3*5 + 1 = 16; 16 mod 2 = 0 -> fx-leaves
html=sub(r'<header class="masthead fx-[a-z]+">','<header class="masthead fx-leaves">',html,label="masthead fx")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ✅ Chain control LIFTED on SR-88 over Carson Pass — no restrictions at midday; mostly sunny in the foothills this afternoon, high 58° falling to 51°, tonight mostly cloudy, low 43°; SR-49, SR-124, SR-104 &amp; SR-26 clear in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Chains off Carson Pass by midday — a mostly sunny afternoon, an Ioneberry evening ahead, and Thursday&#8217;s rain still coming <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The morning&#8217;s chain control has come off the home crossing. <b>Caltrans&#8217; midday report (12:30 PM) lists no traffic restrictions on SR-88</b> — the Kirkwood-to-Picketts Junction control that led the morning edition is lifted, and Carson Pass reads open. The CHP Stockton board, read at 12:30 PM, holds <b>six incidents, none in the beat</b> and no chain-control posting of its own. Down here the afternoon stays dry: <b>mostly sunny, high near 58 with temperatures falling to around 51</b>, then <b>tonight mostly cloudy, low near 43</b> — and <b>no National Weather Service alert is in effect</b>. Tomorrow is still the week&#8217;s wet day: <b>Thursday brings rain with a 100% chance of precipitation</b>. The day&#8217;s events, built only from the events database, still run to <b>four in-beat events</b>: the <b>Amador All Stars</b> at Feist Wines in Drytown, <b>Christmas in Ioneberry R.F.D.</b> at Cornerstone Church in Ione at 5:30 PM — the evening still ahead — and Jackson&#8217;s two season-long light displays, lit tonight under a mostly cloudy sky. One housekeeping note: the Fiddletown Neighborhood Radio Watch feature, whose Giving Tuesday gathering ran Tue Dec 1, retires in this edition, its run complete. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

safety='''
    <div class="item"><p><b>Roads — CHAIN CONTROL LIFTED on SR-88 over Carson Pass.</b> The control that led the morning edition is off: Caltrans&#8217; midday report (12:30 PM) lists <b>no traffic restrictions on SR-88</b> anywhere. Every other route the paper checks in the beat is likewise clear: <b>SR-49, SR-124 and SR-104 all report no restrictions</b>; SR-26&#8217;s only control remains one-way traffic for nighttime construction from the SR-99 junction east 10.7 miles in San Joaquin County (8 PM–5 AM, through Dec 4), well west of the beat. On I-80 over Donner Summit there is <b>no chain requirement</b> at midday; all westbound trucks must still stop at the brake-check area west of Nyack. On SR-108&#8217;s open lower stretch, chains are still required from 5 miles west of Long Barn to 6 miles east of Strawberry.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-49, SR-124, SR-104, SR-26, I-80 &amp; SR-108, checked 12:30 PM PT, Dec 2 · CHP CAD Traffic — Stockton center, read 12:30 PM PT, Dec 2</p></div>
    <div class="item"><p><b>Weather — no alert in effect; a mostly sunny afternoon, tonight mostly cloudy, Thursday&#8217;s rain certain.</b> At the midday check (12:30 PM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>This afternoon:</b> mostly sunny, high near 58 with temperatures falling to around 51, on a light south wind. <b>Tonight:</b> mostly cloudy, low near 43 rising to around 46 overnight, with only a slight chance of rain (6%). <b>Thursday:</b> rain, high near 50, chance of precipitation 100% — the week&#8217;s wet day, arriving after a dry afternoon to prepare in.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 12:30 PM PT, Dec 2</p></div>
    <div class="item"><p><b>CHP board — six incidents at the midday read; none in the beat.</b> The Stockton center&#8217;s board, updated <b>12:30 PM</b>, holds <b>six incidents</b>. None stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Volcano, Pine Grove or Martell, and the board carries no chain-control posting. The nearest items are outside the beat: a <b>collision with an ambulance en route on Winton Rd in the San Andreas area</b> (Incident 0145, reported 12:06 PM) and a <b>live-or-dead animal report on SR-12 at Toyon Cir</b>, also in the San Andreas area (Incident 0129, 11:07 AM). The rest are in the Stockton area: a no-injury collision on I-5 at Downing Ave, an unknown-injury collision on Airport Way, a fire report at Lafayette and Union Streets, and a Caltrans sweeping assist. No closure is posted in the beat.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 12:30 PM PT, Dec 2</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the midday check.</b> No fire incident in the beat appears on the CHP board at midday (the board&#8217;s one fire report is in Stockton, outside the beat). Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 12:30 PM PT, Dec 2</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

# Today intro refresh only; four DB cards stand (feed re-verified at midday, unchanged)
s,e=block_span(html,"today-events"); blk=html[s:e]
blk2,n=re.subn(r'<p><b>A sunny Wednesday — four in-beat events today\.</b>.*?</p>','<p><b>A mostly sunny Wednesday — four in-beat events today, the evening still ahead.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>four in-beat events stand today</b>, listed below as cards in time order, verified against the feed at midday and unchanged from the morning edition. Still ahead: <b>Christmas in Ioneberry R.F.D.</b> at Cornerstone Church in Ione at 5:30 PM, and Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> lit tonight under a mostly cloudy sky. Tomorrow&#8217;s look-ahead: the <b>Amador City Holiday Market</b> opens (Dec 3–6), Ioneberry returns at 5:30 PM, and the <b>Fiddletown Community Center holds its Annual Meeting</b> — board at 4:30 PM, membership meeting and elections at 5:30 PM.</p>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("today intro not found")
html=html[:s]+blk2+html[e:]

# Star Chart viewing note refresh for midday conditions (box otherwise carried forward)
html=sub(r'<p><b>Viewing note \(honest\):</b> today is <b>sunny, high near 60</b>, and tonight turns <b>partly cloudy, low near 46</b>, with patchy fog possible only between 1 AM and 5 AM — the evening itself should be clear enough for Saturn at 8 PM\. Look early; the fog is a small-hours worry, not an evening one\.</p>','<p><b>Viewing note (honest):</b> this afternoon is <b>mostly sunny, high near 58</b>, and tonight turns <b>mostly cloudy, low near 43</b> — cloud may veil Saturn at times this evening. Try the early evening gaps; the moonless sky stays dark either way.</p>',html,label="star viewing note")

# Almanac civic note refresh (sun/moon facts unchanged)
html=sub(r'A sunny Wednesday in the foothills\.','A mostly sunny Wednesday in the foothills.',html,label="almanac note")

# Retire FNRW feature (run Nov 21 – Dec 1; Giving Tuesday content dated Dec 1) — section + ticker item
html=sub(r'<a class="ticker-item" href="#fnrw">📻 The Fiddletown Neighborhood Radio Watch</a>','',html,label="fnrw ticker")
s0=html.find('<h2>📻 The Fiddletown Neighborhood Radio Watch</h2>')
if s0<0: raise SystemExit("fnrw h2 not found")
s1=html.find('<h2>🤓 Nerdy Stuff</h2>',s0)
if s1<0: raise SystemExit("nerdy h2 not found")
html=html[:s0]+html[s1:]

# Sierra Passes — FULL fresh rebuild (standing instruction through Sun Dec 6 Evening)
html=sub(r'<p>The desk re-read <b>all 21 crossings fresh this morning</b>.*?</p>','<p>The desk re-read <b>all 21 crossings fresh at midday</b> — and the morning&#8217;s one chain control has come off: <b>SR-88 over Carson Pass is open with no restrictions</b> (Caltrans, 12:30 PM today; see the Safety Wire), joining <b>SR-49 over Yuba Pass and I-80 over Donner Summit, both clear of chain control</b> — I-80&#8217;s only standing order is the westbound truck brake check west of Nyack. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road; SR-108&#8217;s open lower stretch still carries chain control (Long Barn to Strawberry); and the three Nevada-side passes stay marked Check before you go — NDOT could not be freshly read at midday, so those rows carry their last known status with its read time stated, never a silent carry. Eleven crossings read fully open, and no crossing carries a chain-control row at midday. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
rows=[
 (r'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td>.*?</td></tr>',
  '<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td><b>Open</b> — no restrictions at the pass (Caltrans, 12:30 PM today); one-way controlled traffic on SR-36&#8217;s coast stretch in Humboldt County (slide removal and emergency work)</td></tr>'),
 (r'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td>.*?</td></tr>',
  '<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td><b>Open</b> — no restrictions reported on SR-44 (Caltrans, 12:30 PM today)</td></tr>'),
 (r'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td>.*?</td></tr>',
  '<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td><b>Open</b> — no restrictions at the pass (Caltrans, 12:30 PM today); nighttime one-way controlled traffic on SR-70 near the Plumas/Lassen county line for utility work (7 PM–7 AM, through Dec 4)</td></tr>'),
 (r'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td>.*?</td></tr>',
  '<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td><b>Open</b> — no restrictions reported on SR-49 (Caltrans, 12:30 PM today)</td></tr>'),
 (r'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td><b>Open</b> — no restrictions reported on SR-89 north of Truckee (Caltrans, 12:30 PM today)</td></tr>'),
 (r'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Open</b> — no chain requirement posted at midday (Caltrans, 12:30 PM today); all westbound trucks are required to stop at the brake-check area 0.5 mi west of Nyack, to reduce the risk of brake fires</td></tr>'),
 (r'<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td><b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read at midday)</td></tr>'),
 (r'<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read at midday, Wed Dec 2; last known (Nov 30): no current condition report for SR-431 (segments last updated Nov 3–21), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td>.*?</td></tr>',
  '<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td><b>Open</b> — no restrictions reported on SR-267 (Caltrans, 12:30 PM today)</td></tr>'),
 (r'<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read at midday, Wed Dec 2; last known (Nov 30): no fresh NDOT report for the Nevada side; Caltrans lists no restrictions on US-50 at midday today (a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line)</td></tr>'),
 (r'<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read at midday, Wed Dec 2; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td>.*?</td></tr>',
  '<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td><b>Open</b> — no restrictions reported on US-50 at the pass (Caltrans, 12:30 PM today); a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line</td></tr>'),
 (r'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td><b>Open</b> — no restrictions reported on SR-89 (Caltrans, 12:30 PM today; the SR-89 report&#8217;s only closure is Monitor Pass, below)</td></tr>'),
 (r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td>.*?</td></tr>',
  '<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Open</b> — chain control LIFTED: Caltrans reports no restrictions on SR-88 at midday (12:30 PM today); the morning&#8217;s Kirkwood-to-Picketts Junction control is off</td></tr>'),
 (r'<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td><b>Closed</b> — for the winter, US 395 to SR-4 (Caltrans, 12:30 PM today)</td></tr>'),
 (r'<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, Mt. Reba turnoff to SR-89 (Caltrans, 12:30 PM today)</td></tr>'),
 (r'<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 12:30 PM today)</td></tr>'),
 (r'<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, 6 mi east of Strawberry to US 395 (Caltrans, 12:30 PM today)</td></tr>'),
 (r'<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 12:30 PM today); chain control on the open lower stretch — chains required on all vehicles except 4-wheel-drive with snow tires, 5 mi west of Long Barn to 6 mi east of Strawberry</td></tr>'),
 (r'<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td>.*?</td></tr>',
  '<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td><b>Open</b> — no restrictions reported on US-395 in the northern area, this summit&#8217;s stretch included (Caltrans, 12:30 PM today); chains or snow tires are required far south in Mono County, from 8 mi north of SR-203 to the SR-158 junction</td></tr>'),
 (r'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td>.*?</td></tr>',
  '<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td><b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 12:30 PM today)</td></tr>'),
]
for pat,repl in rows:
    html=sub(pat,repl,html,flags=re.S,label="pass row "+pat[12:40])
html=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Wed Dec 2, 2026, 6:01 AM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Wed Dec 2, 2026, 12:30 PM PT for this Midday Edition · CHP CAD Traffic — Stockton center, read 12:30 PM today (six incidents, none in the beat, no chain-control posting) · NDOT could not be freshly read at midday — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

open(p,"w",encoding="utf-8").write(html)
print("midday build ok",len(html))
