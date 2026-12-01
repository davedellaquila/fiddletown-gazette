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

html=sub(r'<meta name="fg-edition" content="2026-11-30-midday">','<meta name="fg-edition" content="2026-11-30-evening">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Evening Edition — published 5:30 PM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition")
# Masthead fx — Christmas window: N = 3*3 + 2 = 11; 11 mod 5 = 1 -> fx-twinkle
html=sub(r'<header class="masthead fx-[a-z]+">','<header class="masthead fx-twinkle">',html,label="masthead fx")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ✅ SR-88 over Carson Pass open, no chain control at the evening read; mostly cloudy in the foothills, high 56° today; tonight a chance of rain before 10 PM, then showers &amp; thunderstorms 10 PM–1 AM, low 47°, rain likely (89%); SR-49, SR-124, SR-104 &amp; SR-26 clear; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> The pass stays open into the evening — no chain control on SR-88 at the last read, Jackson&#8217;s lights burn on under the clouds, and tonight&#8217;s rain and thunder arrive after 10 PM <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The evening read closes the day the morning opened: <b>SR-88 over Carson Pass is open with no chain control</b>. Caltrans&#8217; evening report (5:27 PM) lists <b>no traffic restrictions on SR-88</b>, and the CHP CAD board&#8217;s chain-control posting for the highway carries the same standing line it has held since 8:45 AM — <b>&#8220;SR88 — NO CHAIN CONTROL&#8221;</b> — so the season&#8217;s first chain control, the R2 that opened the day, stayed a morning story. Every other route the paper checks — <b>SR-49, SR-124, SR-104 and SR-26 — reports no restrictions</b> at the evening read, <b>no National Weather Service alert is in effect</b> for the Fiddletown point, and <b>no closure is posted anywhere on the CHP board</b>; its only other item is a car fire on I-5 in Stockton, outside the beat. The day stayed damp and mild — <b>mostly cloudy, high near 56</b> — and tonight is the weather story: <b>a chance of rain before 10 PM, then showers and thunderstorms between 10 PM and 1 AM, then rain, low near 47, chance of precipitation 89%</b>, with a quarter to half an inch possible. The day&#8217;s events, built only from the events database, close as they ran all day: <b>two in-beat events spanning today</b>, both of them Jackson lit for the season — the <b>Tunnel of Lights</b> and the <b>Great Christmas Light Show</b>, each running through Dec 31, and at their best tonight on wet streets. Tomorrow is the week&#8217;s busy day — <b>Giving Tuesday</b>, opening with Coffee &amp; Conversations in Jackson at 8:00 AM and the Fiddletown Community Center&#8217;s porch donations at 1:30 PM (see The Week Ahead). Drive the late rain easy. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

safety='''
    <div class="item"><p><b>Roads — SR-88 over Carson Pass open, no chain control at the evening read.</b> The day ends as the midday edition left it: Caltrans&#8217; evening report for SR-88 (5:27 PM) reads <b>no traffic restrictions</b>, and the CHP CAD board&#8217;s chain-control posting (Incident 0253, Amador and Calaveras counties) carries the standing line <b>&#8220;SR88 — NO CHAIN CONTROL&#8221;</b> in its detail log — the morning&#8217;s R2 control (Martin Meadow to Red Lake Creek) never returned. Every other route the paper checks is clear at the evening read: <b>SR-49, SR-124, SR-104 and SR-26 all report no traffic restrictions</b> — no closures and no one-way control. Tonight&#8217;s rain (see Weather below) will wet every one of them after 10 PM.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-49, SR-124, SR-104 &amp; SR-26, checked 5:26–5:27 PM PT, Nov 30 · CHP CAD Traffic — Stockton center, read 5:27 PM PT, Nov 30</p></div>
    <div class="item"><p><b>Weather — no alert in effect; rain tonight, thunder after 10 PM.</b> At the evening check (5:27 PM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Tonight:</b> a chance of rain before 10 PM, then <b>showers and thunderstorms between 10 PM and 1 AM</b>, then rain — low near 47 rising to around 49 overnight, chance of precipitation 89%, a quarter to half an inch of rain possible. Today closed mostly cloudy with a high near 56. No storm totals are in hand for Sunday night&#8217;s system and the desk does not invent them. Tuesday turns partly sunny and Wednesday sunny before rain chances return Thursday.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 5:27 PM PT, Nov 30</p></div>
    <div class="item"><p><b>CHP board — two incidents at the evening read, none of them a closure.</b> The Stockton center&#8217;s board, updated <b>5:27 PM</b>, holds <b>two incidents</b>: the <b>SR-88 chain-control posting (Incident 0253)</b>, whose log&#8217;s standing line is the no-chain-control line above, and a <b>car fire on the Downing Ave off-ramp at I-5 in Stockton (Incident 0217, 5:04 PM)</b> — outside the beat, a unit at scene. <b>No closure is posted anywhere on the board</b>, and no collision stands in the beat.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:27 PM PT, Nov 30</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the evening check.</b> No fire incident in the beat appears on the CHP board this evening; the board&#8217;s one fire item is the Stockton car fire above. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 5:27 PM PT, Nov 30</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

# Today — intro refresh only; the two DB cards stand (feed re-verified this evening, 490 published rows, unchanged for today)
s,e=block_span(html,"today-events"); blk=html[s:e]
blk2,n=re.subn(r'<p><b>A quiet Monday — two in-beat events, and both of them are Jackson lit for the season\.</b>.*?</p>','<p><b>A quiet Monday closes — two in-beat events, and both of them are Jackson lit for the season.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>two in-beat events span today</b>, listed below as cards, verified against the feed this evening and unchanged all day. No timed event stood in the beat today: the calendar took its breath between the holiday weekend and tomorrow&#8217;s Giving Tuesday. What runs into the night is the season itself — Jackson&#8217;s <b>Tunnel of Lights</b> on the foot bridge beside the National Hotel and the <b>Great Christmas Light Show</b> driving tour of decorated homes and businesses, each lit through Dec 31. Tonight&#8217;s rain arrives after 10 PM, with thunder — the lights are at their best on a wet street; take the drive easy.</p>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("today intro not found")
html=html[:s]+blk2+html[e:]

# Week Ahead — checked stamps to evening (feed re-verified; lines unchanged, feed matches)
html=html.replace('events database</a> published feed · Checked Nov 30','events database</a> published feed · Checked Nov 30 (evening)')

# Trading Post — midday wording at evening
html=sub(r'<b>The board is open — and empty at midday\.</b>','<b>The board is open — and empty this evening.</b>',html,label="trading post")

# Star Chart — refresh the viewing note with the evening's actual sky conditions (box otherwise carried forward)
html=sub(r'<p><b>Viewing note \(honest\):</b>.*?</p>','<p><b>Viewing note (honest):</b> tonight brings <b>a chance of rain before 10 PM, then showers and thunderstorms between 10 PM and 1 AM — chance of precipitation 89%, low near 47</b>, per the evening forecast. The sky is covered; there is no viewing to sell tonight. The chart above shows where everything would be, for the next clear night.</p>',html,flags=re.S,label="star note")

# Sierra Passes — FULL fresh rebuild (standing instruction through Sun Dec 6 Evening):
# every California row re-read 5:26–5:27 PM against Caltrans; NDOT rows carry last-known with read time stated.
html=sub(r'<p>The desk re-read <b>all 21 crossings fresh at midday</b>.*?</p>','<p>The desk re-read <b>all 21 crossings fresh this evening</b> — and the day closes with the home crossing open: <b>SR-88 over Carson Pass carries no restrictions and no chain control</b> at the evening read (Caltrans, 5:27 PM; the CHP CAD log&#8217;s standing line is &#8220;NO CHAIN CONTROL&#8221; — see the Safety Wire). The winter closures hold on SR-4 (Ebbetts and Pacific Grade), SR-108 (Sonora, with chain control still on its open lower stretch), SR-120 (Tioga) and Monitor Pass; Donner Summit still screens trucks on I-80; US-395&#8217;s high-wind advisory now runs from Bishop to the Nevada line — travel not recommended for campers, trailers and permit loads, Conway Summit&#8217;s stretch included; and the three Nevada-side passes stay marked Check before you go — NDOT could not be freshly read this evening, so those rows carry their last known status with its read time stated, never a silent carry. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
rows=[
 (r'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td>.*?</td></tr>',
  '<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td><b>Open</b> — no restrictions at the pass (Caltrans, 5:26 PM today); one-way controlled traffic on SR-36&#8217;s coast stretch in Humboldt County (slide removal and emergency work)</td></tr>'),
 (r'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Chain controls</b> — trucks are screened at Applegate (eastbound) and at Mogul, west of Reno (westbound), and must have maximum chains in their possession to proceed; permit loads prohibited; no passenger-car chain requirement posted (Caltrans, 5:26 PM today)</td></tr>'),
 (r'<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this evening, Mon Nov 30; last known: no current condition report for SR-431 (segments last updated Nov 3–21), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this evening, Mon Nov 30; last known: no fresh NDOT report for the Nevada side; Caltrans lists no restrictions on US-50 this evening (a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line)</td></tr>'),
 (r'<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this evening, Mon Nov 30; last known: no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted; Caltrans lists no restrictions on SR-207 this evening</td></tr>'),
 (r'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td>.*?</td></tr>',
  '<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td><b>Open</b> — no restrictions reported on US-50 at the pass (Caltrans, 5:26 PM today); a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line</td></tr>'),
 (r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td>.*?</td></tr>',
  '<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Open</b> — no restrictions on SR-88 at the evening read (Caltrans, 5:27 PM today), and the CHP CAD chain-control log&#8217;s standing line reads &#8220;NO CHAIN CONTROL&#8221;; the morning&#8217;s R2 control (Martin Meadow to Red Lake Creek) stayed off all day</td></tr>'),
 (r'<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td><b>Closed</b> — for the winter, US 395 to SR-4 (Caltrans, 5:26 PM today)</td></tr>'),
 (r'<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, Mt. Reba turnoff to SR-89 (Caltrans, 5:27 PM today)</td></tr>'),
 (r'<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 5:27 PM today)</td></tr>'),
 (r'<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, 6 mi east of Strawberry to US 395 (Caltrans, 5:27 PM today)</td></tr>'),
 (r'<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 5:27 PM today); chain control on the open lower stretch — chains required on all vehicles except 4-wheel-drive with snow tires, 5 mi west of Long Barn to 6 mi east of Strawberry</td></tr>'),
 (r'<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td>.*?</td></tr>',
  '<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td><b>Open</b> — a high wind advisory is in effect on US-395 from Bishop to the Nevada State Line, this summit&#8217;s stretch included: travel is not recommended for campers, trailers, or permit loads; regular cars unaffected (Caltrans, 5:27 PM today)</td></tr>'),
 (r'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td>.*?</td></tr>',
  '<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td><b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 5:27 PM today)</td></tr>'),
]
for pat,repl in rows:
    html=sub(pat,repl,html,flags=re.S,label="pass row "+pat[12:40])
html=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Mon Nov 30, 2026, 12:31 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Mon Nov 30, 2026, 5:26–5:27 PM PT for this Evening Edition · CHP CAD Traffic (SR-88 chain-control standing line, read 5:27 PM today) · NDOT could not be freshly read this evening — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, refreshed from county/CHP reports. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

open(p,"w",encoding="utf-8").write(html)
print("evening build ok",len(html))
