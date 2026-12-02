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

html=sub(r'<meta name="fg-edition" content="2026-12-01-midday">','<meta name="fg-edition" content="2026-12-01-evening">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Evening Edition — published 5:30 PM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
# Masthead fx rotation (Dec 1 revised): N = 3*4 + 2 = 14; 14 mod 2 = 0 -> fx-leaves
html=sub(r'<header class="masthead fx-[a-z]+">','<header class="masthead fx-leaves">',html,label="masthead fx")
# Evening watermark = dusk shot (CSS rule only)
html=sub(r"\.masthead \.mast-wm\{position:absolute;inset:0;background:url\('media/giant-fiddle-closeup-masthead\.jpg'\)", ".masthead .mast-wm{position:absolute;inset:0;background:url('media/giant-fiddle-dusk-masthead.jpg')", html, label="dusk watermark")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ✅ No chain control on SR-88 or SR-49 tonight; partly cloudy this evening, low 43°; no NWS alert in effect; SR-49, SR-124, SR-104 &amp; SR-26 clear in the beat; lines down across Little John Rd near San Andreas after a no-injury pole strike — see the Safety Wire (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Giving Tuesday winds down under a clearing sky — the passes stay open tonight, Jackson&#8217;s lights are lit, and Thursday&#8217;s rain is the next thing coming <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The day ends the way the mountains left it at midday: <b>no chain control anywhere on the crest tonight</b> — the full report is in the Safety Wire. Giving Tuesday has run its course in the foothills: the Community Center&#8217;s porch donations and cocoa, Tapas Tuesday at Krissie Vineyards, and the Radio Watch&#8217;s evening at the county gathering in Martell made up the afternoon of the day&#8217;s <b>six in-beat events</b> from the events database, and tonight the season takes over — <b>Jackson&#8217;s Tunnel of Lights and Great Christmas Light Show are lit until Dec 31</b>, at their best under this evening&#8217;s <b>partly cloudy sky, low near 43</b>, with <b>no National Weather Service alert in effect</b>. One caution for the drive home: a vehicle struck a power pole near San Andreas this afternoon and lines are across the roadway there — details in the Safety Wire. Tomorrow is <b>sunny, high near 57</b>; <b>Thursday&#8217;s rain is a certainty (100%), arriving after 10 AM</b> — the dry day is tomorrow, so plan the outdoor work for Wednesday. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

safety='''
    <div class="item"><p><b>Roads — no chain control on the crest tonight; every beat route clear.</b> The CHP CAD chain-control posting (Incident 0026) still ends at its 11:24 AM entries — <b>&#8220;SR88 NO CHAIN CONTROL&#8221; and &#8220;SR4 NO CHAIN CONTROL&#8221;</b> — and Caltrans&#8217; evening reports (5:27 PM) list <b>no traffic restrictions on SR-88, SR-49, SR-124, or SR-104</b>. SR-26&#8217;s only control remains nighttime construction far west in San Joaquin County (8 PM–5 AM, through Dec 4). On I-80 over Donner Summit there is still <b>no passenger-car chain requirement</b>; trucks are screened at Applegate (eastbound) and Mogul, west of Reno (westbound), and must carry maximum chains.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-49, SR-124, SR-104 &amp; SR-26, checked 5:27 PM PT, Dec 1 · CHP CAD Traffic — Stockton center, read 5:28 PM PT, Dec 1</p></div>
    <div class="item"><p><b>Weather — no alert in effect; tonight partly cloudy, and Thursday&#8217;s rain is certain.</b> At the evening check (5:27 PM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Tonight:</b> partly cloudy, low near 43, rising to around 45 overnight, on a light northeast wind. <b>Wednesday:</b> sunny, high near 57. <b>Thursday:</b> rain after 10 AM, high near 50, chance of precipitation 100% — the week&#8217;s wet day, after a dry Wednesday to get ready in.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 5:27 PM PT, Dec 1</p></div>
    <div class="item"><p><b>CHP board — four incidents at the evening read; none in the Amador beat, one next door in Calaveras County.</b> The Stockton center&#8217;s board, updated <b>5:28 PM</b>, holds <b>four incidents</b>. Closest to home: a <b>vehicle into a power pole on Little John Rd at Quiver St, near San Andreas</b> (Incident 0218, reported 5:16 PM) — the CHP log downgraded it to <b>no injury</b> at 5:26 PM and reports <b>power lines across the roadway</b>, with PG&amp;E given a 30-minute ETA at 5:19 PM; treat that stretch as blocked and give it a wide berth tonight. The board&#8217;s other two live incidents are both on the I-5 / SR-4 connector in Stockton (Incidents 0015 and 0215, reported 5:13–5:16 PM), well outside the beat, and the fourth is the SR-88 chain-control posting above. No incident stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Volcano, Pine Grove, or Martell.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:28 PM PT, Dec 1</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the evening check.</b> No fire incident in the beat appears on the CHP board this evening. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 5:28 PM PT, Dec 1</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

# Today intro — evening form; the six DB cards stand (feed re-verified this evening, unchanged)
s,e=block_span(html,"today-events"); blk=html[s:e]
blk2,n=re.subn(r'<p><b>Giving Tuesday — six in-beat events today, three still ahead at midday\.</b>.*?</p>','<p><b>Giving Tuesday — six in-beat events today, and tonight belongs to the lights.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>six in-beat events stood today</b>, listed below as cards in time order, re-verified against the feed this evening and unchanged. The day&#8217;s timed events are done — <b>Coffee &amp; Conversations</b> in Jackson, the <b>Community Center porch donations</b>, <b>Tapas Tuesday at Krissie Vineyards</b>, and the <b>Radio Watch at Amador Giving Tuesday</b> in Martell — and what remains tonight is the season: Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b>, running through Dec 31, lit tonight under a clearing, partly cloudy sky.</p>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("today intro not found")
html=html[:s]+blk2+html[e:]

# Community Center pointer after Week Ahead — next FCC event is now Thu Dec 3
html=sub(r'next there: Giving Tuesday Porch Donations, Tue Dec 1 at 1:30 PM\.','next there: the FCC Annual Meeting, Thu Dec 3 (board meeting 4:30 PM, membership meeting 5:30 PM).',html,label="fcc pointer")

# Star Chart viewing note — evening refresh (permitted)
html=sub(r'<p><b>Viewing note \(honest\):</b> today brings <b>rain likely before 4 PM \(60%\)</b>, but tonight turns <b>partly cloudy, low near 43</b> — the rain clears out this afternoon, so by 8 PM Saturn should show between clouds, and the moonless dark is the real prize after midnight\.</p>','<p><b>Viewing note (honest):</b> the day&#8217;s rain is done, and tonight is <b>partly cloudy, low near 43</b> (NWS, evening check) — by 8 PM Saturn should show between the clouds, and the moonless dark after midnight is the real prize.</p>',html,label="star note")

# Sierra Passes — FULL fresh rebuild (standing instruction through Sun Dec 6 Evening); reads 5:27 PM
html=sub(r'<p>The desk re-read <b>all 21 crossings fresh at midday</b>.*?</p>','<p>The desk re-read <b>all 21 crossings fresh this evening</b> — and the crest holds its midday state into the night: <b>SR-88 over Carson Pass is open with no restrictions</b> (Caltrans, 5:27 PM today; the CHP CAD log&#8217;s last word on the crossing is still its 11:24 AM &#8220;NO CHAIN CONTROL&#8221; — see the Safety Wire), <b>SR-49 over Yuba Pass is clear</b>, and <b>I-80 over Donner Summit carries no passenger-car chain requirement</b> — trucks are still screened at Applegate and Mogul and must carry maximum chains. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road; SR-108&#8217;s open lower stretch still carries chain control (Long Barn to Strawberry); and the three Nevada-side passes stay marked Check before you go — NDOT could not be freshly read this evening, so those rows carry their last known status with its read time stated, never a silent carry. Ten crossings read fully open. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
T="5:27 PM today"
rows=[
 (r'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td>.*?</td></tr>',
  '<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td><b>Open</b> — no restrictions at the pass (Caltrans, '+T+'); one-way controlled traffic on SR-36&#8217;s coast stretch in Humboldt County (slide removal and emergency work)</td></tr>'),
 (r'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td>.*?</td></tr>',
  '<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td><b>Open</b> — no restrictions reported on SR-44 (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td>.*?</td></tr>',
  '<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td><b>Open</b> — no restrictions reported on SR-70 (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td>.*?</td></tr>',
  '<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td><b>Open</b> — no restrictions reported on SR-49 this evening (Caltrans, '+T+'); the morning&#8217;s Bassetts-to-Sattley chain control was lifted at midday</td></tr>'),
 (r'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td><b>Open</b> — no restrictions reported on SR-89 north of Truckee (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Chain controls — trucks only</b> — no passenger-car chain requirement posted this evening; trucks are screened at Applegate (eastbound) and at Mogul, west of Reno (westbound), and must have maximum chains in their possession to proceed; permit loads prohibited (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td><b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this evening)</td></tr>'),
 (r'<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this evening, Tue Dec 1; last known (Nov 30): no current condition report for SR-431 (segments last updated Nov 3–21), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td>.*?</td></tr>',
  '<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td><b>Open</b> — no restrictions reported on SR-267 (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this evening, Tue Dec 1; last known (Nov 30): no fresh NDOT report for the Nevada side; Caltrans lists no restrictions on US-50 this evening (a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line)</td></tr>'),
 (r'<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this evening, Tue Dec 1; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td>.*?</td></tr>',
  '<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td><b>Open</b> — no restrictions reported on US-50 at the pass (Caltrans, '+T+'); a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line</td></tr>'),
 (r'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td><b>Open</b> — no restrictions reported on SR-89 (Caltrans, '+T+'; the SR-89 report&#8217;s only closure is Monitor Pass, below)</td></tr>'),
 (r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td>.*?</td></tr>',
  '<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Open</b> — Caltrans reports no restrictions on SR-88 this evening ('+T+'), and the CHP CAD chain-control log&#8217;s last entry still reads &#8220;NO CHAIN CONTROL&#8221; (11:24 AM today); the morning&#8217;s R2 control is off</td></tr>'),
 (r'<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td><b>Closed</b> — for the winter, US 395 to SR-4 (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, Mt. Reba turnoff to SR-89 (Caltrans, '+T+'); no chain control is posted on the open stretch below the closure this evening</td></tr>'),
 (r'<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, same SR-4 closure (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, 6 mi east of Strawberry to US 395 (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, same SR-108 closure (Caltrans, '+T+'); chain control on the open lower stretch — chains required on all vehicles except 4-wheel-drive with snow tires, 5 mi west of Long Barn to 6 mi east of Strawberry</td></tr>'),
 (r'<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td>.*?</td></tr>',
  '<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td><b>Open</b> — no restrictions reported on US-395 in the northern/central Sierra this evening (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td>.*?</td></tr>',
  '<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td><b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, '+T+')</td></tr>'),
]
for pat,repl in rows:
    html=sub(pat,repl,html,flags=re.S,label="pass row "+pat[12:40])
html=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Tue Dec 1, 2026, 12:30–12:31 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Tue Dec 1, 2026, 5:27 PM PT for this Evening Edition · CHP CAD Traffic (SR-88 chain-control log, last entry 11:24 AM today) · NDOT could not be freshly read this evening — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

open(p,"w",encoding="utf-8").write(html)
print("evening build ok",len(html))
