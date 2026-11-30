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

html=sub(r'<meta name="fg-edition" content="2026-11-30-morning">','<meta name="fg-edition" content="2026-11-30-midday">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Midday Edition — published 12:30 PM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition")
# Masthead fx — Christmas window: N = 3*3 + 1 = 10; 10 mod 5 = 0 -> fx-smoke
html=sub(r'<header class="masthead fx-[a-z]+">','<header class="masthead fx-smoke">',html,label="masthead fx")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ✅ Chain control LIFTED on SR-88 over Carson Pass — Caltrans reports no restrictions at midday; mostly cloudy in the foothills, high 56° falling to 53°, a chance of rain this afternoon (30%); tonight showers &amp; thunderstorms late, low 47°, rain likely (89%); SR-49, SR-124, SR-104 &amp; SR-26 clear; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Chain control lifted over Carson Pass at midday — the season&#8217;s first chains come off SR-88, Jackson stays lit through the clouds, and tonight&#8217;s rain arrives late with thunder <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> Midday brings the morning&#8217;s headline off the mountain: <b>chain control over Carson Pass has been lifted</b>. Caltrans&#8217; midday report for SR-88 (12:31 PM) lists <b>no traffic restrictions</b>, and the CHP CAD board&#8217;s own chain-control incident carries the update in its log — <b>&#8220;SR88 — NO CHAIN CONTROL,&#8221; posted 8:45 AM</b> — so the R2 control that opened the day (chains on all vehicles except four-wheel-drive with snow tires, Silver Lake to Picketts Junction) is done, and the season&#8217;s first chain control lasted a morning. Every other route the paper checks — <b>SR-49, SR-124, SR-104 and SR-26 — still reports no restrictions</b>, and <b>no National Weather Service alert is in effect</b> for the Fiddletown point. Down here the day stays damp and mild: <b>mostly cloudy, high near 56 falling to around 53, a chance of rain this afternoon (30%)</b>, then <b>tonight a chance of rain before 10 PM, showers and thunderstorms between 10 PM and 1 AM, then rain — chance of precipitation 89%, low near 47</b>. The day&#8217;s events, built only from the events database, are unchanged from the morning: <b>two in-beat events spanning today</b>, both of them Jackson lit for the season — the <b>Tunnel of Lights</b> and the <b>Great Christmas Light Show</b>, each running through Dec 31. Tomorrow is the week&#8217;s busy day — <b>Giving Tuesday</b>, with the Fiddletown Community Center&#8217;s porch donations at 1:30 PM (see The Week Ahead). The pass is open again; tonight, drive the wet roads easy. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

safety='''
    <div class="item"><p><b>Roads — CHAIN CONTROL LIFTED on SR-88 over Carson Pass.</b> The R2 control that led the morning edition is off. Caltrans&#8217; midday report for SR-88 (12:31 PM) reads <b>no traffic restrictions</b>, and the CHP CAD board&#8217;s chain-control incident (No. 0253) carries the lifting in its own detail log: <b>&#8220;SR88 — NO CHAIN CONTROL,&#8221; posted 8:45 AM</b> — the control had run from Martin Meadow to Red Lake Creek. The season&#8217;s first chain control lasted a morning; chains can come out of the trunk, though the desk would leave them in — tonight brings rain and late thunder, and the week is young. Every other route the paper checks is clear: <b>SR-49, SR-124, SR-104 and SR-26 all report no traffic restrictions</b> at midday — no closures and no one-way control.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-49, SR-124, SR-104 &amp; SR-26, checked 12:31 PM PT, Nov 30 · CHP CAD Traffic — Stockton center, read 12:31 PM PT, Nov 30</p></div>
    <div class="item"><p><b>Weather — no alert in effect; rain today, thunder late tonight.</b> At the midday check (12:30 PM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>This afternoon:</b> a chance of rain, mostly cloudy, high near 56 with temperatures falling to around 53 — chance of precipitation 30%, less than a tenth of an inch possible, on a light south wind. <b>Tonight:</b> a chance of rain before 10 PM, then <b>showers and thunderstorms between 10 PM and 1 AM</b>, then rain — low near 47 rising to around 49 overnight, chance of precipitation 89%. Sunday night&#8217;s storm has moved through and no storm totals are in hand; the desk does not invent them. The week dries out Tuesday and Wednesday before rain chances return Thursday.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 12:30 PM PT, Nov 30</p></div>
    <div class="item"><p><b>CHP board — one incident at the midday read, and it is the lifted chain control.</b> The Stockton center&#8217;s board, updated <b>12:31 PM</b>, holds <b>one incident</b>: the <b>SR-88 chain-control posting (Incident 0253)</b>, whose detail log records the control&#8217;s lifting at 8:45 AM (see Roads above). The morning&#8217;s three out-of-beat collisions — two on SR-4 and one on I-205 in Tracy — have all cleared the board. <b>No closure is posted anywhere on the board</b>, and no incident stands in the beat.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 12:31 PM PT, Nov 30</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the midday check.</b> No fire incident in the beat appears on the CHP board at midday. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 12:31 PM PT, Nov 30</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

# Today — intro refresh only; the two DB cards stand (feed re-verified at midday, unchanged)
s,e=block_span(html,"today-events"); blk=html[s:e]
blk2,n=re.subn(r'<p><b>A quiet Monday — two in-beat events, and both of them are Jackson lit for the season\.</b>.*?</p>','<p><b>A quiet Monday — two in-beat events, and both of them are Jackson lit for the season.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>two in-beat events span today</b>, listed below as cards, verified against the feed at midday and unchanged from the morning edition. No timed event stands in the beat today: the calendar takes its breath between the holiday weekend and tomorrow&#8217;s Giving Tuesday. What runs is the season itself — Jackson&#8217;s <b>Tunnel of Lights</b> on the foot bridge beside the National Hotel and the <b>Great Christmas Light Show</b> driving tour of decorated homes and businesses, each lit through Dec 31. Tonight&#8217;s rain arrives late, with thunder after 10 PM — the lights are at their best on a wet street anyway; take the drive easy.</p>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("today intro not found")
html=html[:s]+blk2+html[e:]

# Week Ahead — standing line after it: next at the Center (stale Sat Nov 28 concert is past)
html=sub(r'next there: Geoffrey Miller and the Rockin&#8217; Rousers, Sat Nov 28\.','next there: Giving Tuesday Porch Donations, Tue Dec 1 at 1:30 PM.',html,label="fcc next-there")

# Trading Post — morning wording at midday
html=sub(r'<b>The board is open — and empty this morning\.</b>','<b>The board is open — and empty at midday.</b>',html,label="trading post")

# Sierra Passes — FULL fresh rebuild (standing instruction through Sun Dec 6 Evening):
# every row re-read at midday against Caltrans; NDOT rows carry last-known with read time stated.
html=sub(r'<p>The desk re-checked the home crossing this morning.*?</p>','<p>The desk re-read <b>all 21 crossings fresh at midday</b> — and the morning&#8217;s headline has come off the home crossing: <b>SR-88 over Carson Pass is open with no restrictions</b> — Caltrans&#8217; midday report lists none, and the CHP CAD board&#8217;s chain-control log records &#8220;NO CHAIN CONTROL&#8221; at 8:45 AM (see the Safety Wire). The winter closures hold on SR-4 (Ebbetts and Pacific Grade), SR-108 (Sonora, with chain control on its open lower stretch), SR-120 (Tioga) and Monitor Pass; Donner Summit still screens trucks on I-80; Conway Summit still carries its high-wind prohibition for campers, trailers and permit loads; and the three Nevada-side passes are marked Check before you go — NDOT could not be freshly read at midday, so those rows carry their last known status with its read time stated, never a silent carry. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
rows=[
 (r'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td>.*?</td></tr>',
  '<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td><b>Open</b> — no restrictions at the pass (Caltrans, 12:31 PM today); one-way controlled traffic on SR-36&#8217;s coast stretch in Humboldt County (slide removal and emergency work)</td></tr>'),
 (r'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Chain controls</b> — trucks are screened at Applegate (eastbound) and at Mogul, west of Reno (westbound), and must have maximum chains in their possession to proceed; permit loads prohibited; no passenger-car chain requirement posted (Caltrans, 12:31 PM today)</td></tr>'),
 (r'<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read at midday, Mon Nov 30; last known: no current condition report for SR-431 (segments last updated Nov 3–21), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read at midday, Mon Nov 30; last known: no fresh NDOT report for the Nevada side; Caltrans lists no restrictions on US-50 at midday today (a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line)</td></tr>'),
 (r'<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read at midday, Mon Nov 30; last known: no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted; Caltrans lists no restrictions on SR-207 at midday today</td></tr>'),
 (r'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td>.*?</td></tr>',
  '<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td><b>Open</b> — no restrictions reported on US-50 at the pass (Caltrans, 12:31 PM today); a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line</td></tr>'),
 (r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td>.*?</td></tr>',
  '<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Open</b> — chain control LIFTED: Caltrans reports no restrictions on SR-88 at midday (12:31 PM today), and the CHP CAD chain-control log records &#8220;NO CHAIN CONTROL&#8221; at 8:45 AM today; the morning&#8217;s R2 control (Martin Meadow to Red Lake Creek) is off</td></tr>'),
 (r'<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td><b>Closed</b> — for the winter, US 395 to SR-4 (Caltrans, 12:31 PM today)</td></tr>'),
 (r'<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, Mt. Reba turnoff to SR-89 (Caltrans, 12:31 PM today)</td></tr>'),
 (r'<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 12:31 PM today)</td></tr>'),
 (r'<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, 6 mi east of Strawberry to US 395 (Caltrans, 12:31 PM today)</td></tr>'),
 (r'<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 12:31 PM today); chain control on the open lower stretch — chains required on all vehicles except 4-wheel-drive with snow tires, 5 mi west of Long Barn to 6 mi east of Strawberry</td></tr>'),
 (r'<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td>.*?</td></tr>',
  '<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td><b>Open</b> — high wind prohibition in effect from Lee Vining to Bridgeport: campers, trailers, and permit loads may not travel it; regular cars unaffected (Caltrans, 12:31 PM today)</td></tr>'),
 (r'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td>.*?</td></tr>',
  '<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td><b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 12:31 PM today)</td></tr>'),
]
for pat,repl in rows:
    html=sub(pat,repl,html,flags=re.S,label="pass row "+pat[12:40])
html=sub(r'<p class="meta">Sources: Caltrans road conditions, read Thu Nov 19.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Mon Nov 30, 2026, 12:31 PM PT for this Midday Edition · CHP CAD Traffic (SR-88 chain-control lifting, 8:45 AM today) · NDOT could not be freshly read at midday — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, refreshed from county/CHP reports. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

open(p,"w",encoding="utf-8").write(html)
print("midday build ok",len(html))
