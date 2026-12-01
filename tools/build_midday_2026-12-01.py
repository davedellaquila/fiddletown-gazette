#!/usr/bin/env python3
import re, json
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

html=sub(r'<meta name="fg-edition" content="2026-12-01-morning">','<meta name="fg-edition" content="2026-12-01-midday">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Midday Edition — published 12:30 PM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
# Masthead fx — revised rotation (Dec 1): N = 3*4 + 1 = 13; 13 mod 2 = 1 -> fx-snow
html=sub(r'<header class="masthead fx-[a-z]+">','<header class="masthead fx-snow">',html,label="masthead fx")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ✅ Chain control LIFTED on SR-88 over Carson Pass (CHP log, 11:24 AM) and on SR-49 over Yuba Pass; partly sunny in the foothills this afternoon, high 56° falling to 53°, slight chance of rain before 1 PM (20%); tonight partly cloudy, low 43°; SR-49, SR-124, SR-104 &amp; SR-26 clear in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Chains off the passes by midday — Carson and Yuba both clear, Donner down to truck screening, and Giving Tuesday gets going on the Community Center porch <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The morning&#8217;s winter headline has come off the mountains. <b>Chain control on SR-88 over Carson Pass was lifted at 11:24 AM</b> — the CHP CAD board&#8217;s chain-control log (Incident 0026) posts &#8220;SR88 NO CHAIN CONTROL&#8221; at 11:24, and Caltrans&#8217; midday report (12:30 PM) lists <b>no traffic restrictions on SR-88</b>. The same clearing ran across the crest: <b>SR-49 over Yuba Pass is clear</b> (no restrictions at midday, after the morning&#8217;s Bassetts-to-Sattley control), and on <b>I-80 over Donner Summit the passenger-car chain requirement is gone</b> — trucks are still screened at Applegate and Mogul and must carry maximum chains. Down here the rain is finishing: <b>a slight chance of rain before 1 PM (20%), then partly sunny, high near 56 falling to around 53</b>, and <b>tonight partly cloudy, low near 43</b> — and <b>no National Weather Service alert is in effect</b>. The morning&#8217;s one beat collision, the 5:38 AM deer strike on SR-88 at SR-104, has cleared the CHP board; its midday board holds three incidents, none in the beat. Giving Tuesday is the afternoon&#8217;s story: <b>donations and hot chocolate on the Fiddletown Community Center porch at 1:30 PM</b> (the Amador Community Foundation matches a percentage of today&#8217;s gifts), <b>Tapas Tuesday at Krissie Vineyards at 3:00 PM</b>, and the <b>Fiddletown Neighborhood Radio Watch at Amador Giving Tuesday in Martell at 4:00 PM</b> — three of the day&#8217;s <b>six in-beat events</b> from the events database still ahead, with Jackson&#8217;s two season-long light displays lit tonight under a clearing sky. Wednesday is sunny; Thursday&#8217;s rain is a certainty (100%) — enjoy the dry afternoon. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

safety='''
    <div class="item"><p><b>Roads — CHAIN CONTROL LIFTED on SR-88 over Carson Pass and SR-49 over Yuba Pass.</b> The R2 controls that led the morning edition are off both crossings. The CHP CAD board&#8217;s chain-control incident (No. 0026, posted 3:31 AM) carries the lifting in its own log — <b>&#8220;SR88 NO CHAIN CONTROL,&#8221; posted 11:24 AM</b> — and Caltrans&#8217; midday reports (12:30 PM) list <b>no traffic restrictions on SR-88 or on SR-49</b> anywhere. On I-80, the passenger-car chain requirement over Donner Summit is also gone; trucks are still screened at Applegate (eastbound) and Mogul, west of Reno (westbound), and must have maximum chains in their possession. Every other route the paper checks in the beat is clear: <b>SR-124 and SR-104 report no restrictions</b>; SR-26&#8217;s only control remains nighttime construction far west in San Joaquin County (8 PM–5 AM, through Dec 4).</p><p class="meta">Source: Caltrans road reports for SR-88, SR-49, SR-124, SR-104 &amp; SR-26, checked 12:30 PM PT, Dec 1 · CHP CAD Traffic — Stockton center, read 12:31 PM PT, Dec 1</p></div>
    <div class="item"><p><b>Weather — no alert in effect; the rain finishes early this afternoon, tonight partly cloudy.</b> At the midday check (12:30 PM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>This afternoon:</b> a slight chance of rain before 1 PM (20%), then partly sunny, high near 56 with temperatures falling to around 53, on a light north-northwest wind. <b>Tonight:</b> partly cloudy, low near 43 rising to around 45 overnight. Wednesday is sunny (high near 57); Thursday brings rain after 10 AM with a 100% chance of precipitation.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 12:30 PM PT, Dec 1</p></div>
    <div class="item"><p><b>CHP board — three incidents at the midday read; none in the beat, and the morning&#8217;s deer strike has cleared.</b> The Stockton center&#8217;s board, updated <b>12:31 PM</b>, holds <b>three incidents</b>. In the beat&#8217;s orbit: the <b>SR-88 chain-control posting</b> (Incident 0026; see Roads above — its log records the 11:24 AM lifting). The morning&#8217;s no-injury deer collision on SR-88 at SR-104 is no longer on the board. The other two are outside the beat, both reported 12:07 PM: a <b>traffic hazard on SR-4 at Stanley Rd</b> in the Stockton area (Incident 0126 — a jackknifed semi blocking lanes, tow en route) and an <b>unknown-injury collision on SR-120 at Sutliff Rd</b> (Incident 0125 — a vehicle off the roadway). No closure is posted in the beat.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 12:31 PM PT, Dec 1</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the midday check.</b> No fire incident in the beat appears on the CHP board at midday. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 12:31 PM PT, Dec 1</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

# Today — intro refresh only; the six DB cards stand (feed re-verified at midday, unchanged)
s,e=block_span(html,"today-events"); blk=html[s:e]
blk2,n=re.subn(r'<p><b>Giving Tuesday — six in-beat events today\.</b>.*?</p>','<p><b>Giving Tuesday — six in-beat events today, three still ahead at midday.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>six in-beat events stand today</b>, listed below as cards in time order, verified against the feed at midday and unchanged from the morning edition. The morning&#8217;s <b>Coffee &amp; Conversations</b> in Jackson (8:00 AM) is done; still ahead: donations and hot chocolate on the <b>Fiddletown Community Center</b> porch at 1:30 PM (the Amador Community Foundation matches a percentage of today&#8217;s gifts), <b>Tapas Tuesday at Krissie Vineyards</b> in Shenandoah Valley at 3:00 PM, and the <b>Fiddletown Neighborhood Radio Watch</b> at the county Giving Tuesday gathering in Martell at 4:00 PM. Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> run through Dec 31 — at their best tonight, under a clearing, partly cloudy sky.</p>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("today intro not found")
blk2=blk2.replace("Checked Dec 1","Checked Dec 1")
html=html[:s]+blk2+html[e:]

# Sierra Passes — FULL fresh rebuild (standing instruction through Sun Dec 6 Evening)
html=sub(r'<p>The desk re-read <b>all 21 crossings fresh this morning</b>.*?</p>','<p>The desk re-read <b>all 21 crossings fresh at midday</b> — and the morning&#8217;s chain controls have come off the crest: <b>SR-88 over Carson Pass is open with no restrictions</b> (Caltrans, 12:30 PM today; the CHP CAD log records the lifting at 11:24 AM — see the Safety Wire), <b>SR-49 over Yuba Pass is clear</b>, and <b>I-80 over Donner Summit carries no passenger-car chain requirement</b> — trucks are still screened at Applegate and Mogul and must carry maximum chains. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road; SR-108&#8217;s open lower stretch still carries chain control (Long Barn to Strawberry); US-395&#8217;s high-wind advisory has lifted (no restrictions on Conway Summit&#8217;s stretch at midday); and the three Nevada-side passes stay marked Check before you go — NDOT could not be freshly read at midday, so those rows carry their last known status with its read time stated, never a silent carry. Ten crossings read fully open. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
rows=[
 (r'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td>.*?</td></tr>',
  '<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td><b>Open</b> — no restrictions at the pass (Caltrans, 12:30 PM today); one-way controlled traffic on SR-36&#8217;s coast stretch in Humboldt County (slide removal and emergency work)</td></tr>'),
 (r'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td>.*?</td></tr>',
  '<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td><b>Open</b> — no restrictions reported on SR-44 (Caltrans, 12:30 PM today)</td></tr>'),
 (r'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td>.*?</td></tr>',
  '<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td><b>Open</b> — no restrictions reported on SR-70 (Caltrans, 12:30 PM today)</td></tr>'),
 (r'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td>.*?</td></tr>',
  '<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td><b>Open</b> — chain control LIFTED: no restrictions reported on SR-49 at midday (Caltrans, 12:30 PM today); the morning&#8217;s Bassetts-to-Sattley control is off</td></tr>'),
 (r'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td><b>Open</b> — no restrictions reported on SR-89 north of Truckee (Caltrans, 12:30 PM today)</td></tr>'),
 (r'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Chain controls — trucks only</b> — no passenger-car chain requirement posted at midday; trucks are screened at Applegate (eastbound) and at Mogul, west of Reno (westbound), and must have maximum chains in their possession to proceed; permit loads prohibited (Caltrans, 12:31 PM today)</td></tr>'),
 (r'<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td><b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read at midday)</td></tr>'),
 (r'<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read at midday, Tue Dec 1; last known (Nov 30): no current condition report for SR-431 (segments last updated Nov 3–21), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td>.*?</td></tr>',
  '<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td><b>Open</b> — no restrictions reported on SR-267 (Caltrans, 12:30 PM today)</td></tr>'),
 (r'<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read at midday, Tue Dec 1; last known (Nov 30): no fresh NDOT report for the Nevada side; Caltrans lists no restrictions on US-50 at midday today (a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line)</td></tr>'),
 (r'<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read at midday, Tue Dec 1; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td>.*?</td></tr>',
  '<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td><b>Open</b> — no restrictions reported on US-50 at the pass (Caltrans, 12:30 PM today); a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line</td></tr>'),
 (r'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td><b>Open</b> — no restrictions reported on SR-89 (Caltrans, 12:30 PM today; the SR-89 report&#8217;s only closure is Monitor Pass, below)</td></tr>'),
 (r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td>.*?</td></tr>',
  '<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Open</b> — chain control LIFTED: Caltrans reports no restrictions on SR-88 at midday (12:30 PM today), and the CHP CAD chain-control log records &#8220;NO CHAIN CONTROL&#8221; at 11:24 AM today; the morning&#8217;s R2 control is off</td></tr>'),
 (r'<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td><b>Closed</b> — for the winter, US 395 to SR-4 (Caltrans, 12:30 PM today)</td></tr>'),
 (r'<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, Mt. Reba turnoff to SR-89 (Caltrans, 12:31 PM today); no chain control is posted on the open stretch below the closure at midday</td></tr>'),
 (r'<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 12:31 PM today)</td></tr>'),
 (r'<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, 6 mi east of Strawberry to US 395 (Caltrans, 12:31 PM today)</td></tr>'),
 (r'<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 12:31 PM today); chain control on the open lower stretch — chains required on all vehicles except 4-wheel-drive with snow tires, 5 mi west of Long Barn to 6 mi east of Strawberry</td></tr>'),
 (r'<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td>.*?</td></tr>',
  '<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td><b>Open</b> — no restrictions reported on US-395 in the northern/central Sierra at midday (Caltrans, 12:30 PM today); the morning&#8217;s high-wind advisory on the Bishop-to-Nevada stretch no longer appears in the report</td></tr>'),
 (r'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td>.*?</td></tr>',
  '<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td><b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 12:30 PM today)</td></tr>'),
]
for pat,repl in rows:
    html=sub(pat,repl,html,flags=re.S,label="pass row "+pat[12:40])
html=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Tue Dec 1, 2026, 6:02–6:04 AM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Tue Dec 1, 2026, 12:30–12:31 PM PT for this Midday Edition · CHP CAD Traffic (SR-88 chain-control lifting, 11:24 AM today) · NDOT could not be freshly read at midday — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

open(p,"w",encoding="utf-8").write(html)
print("midday build ok",len(html))
