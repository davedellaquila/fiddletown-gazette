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

html=sub(r'<meta name="fg-edition" content="2026-12-05-midday">','<meta name="fg-edition" content="2026-12-05-evening">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Evening Edition — published 5:30 PM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<header class="masthead fx-[a-z]+">','<header class="masthead fx-snow">',html,label="masthead fx")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌙 Mostly cloudy tonight, low 36°; Sunday frost early, then mostly sunny, high 51°; SR-88 over Carson Pass stays OPEN with no restrictions — Luther Pass (SR-89) is the crest&#8217;s only chain control; SR-49, SR-124 &amp; SR-104 clear in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> The crest stays open into the night — Carson Pass unchained, Luther Pass the only chained crossing — as the season&#8217;s biggest Saturday turns to its evening: Las Posadas at 6, two stages at 7 <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The day closes the way midday left it — open at the crest. Caltrans&#8217; 5:26 PM reports still carry <b>no traffic restrictions at all on SR-88</b>, so <b>Carson Pass stays open and unchained</b>, and <b>I-80 over Donner Summit and US-50 over Echo Summit likewise carry no chain control</b>, leaving <b>SR-89 over Luther Pass as the only chained crossing</b> on the whole table (the winter closures and the chained lower stretches of SR-4 and SR-108 aside). In the beat, <b>SR-49, SR-124, SR-104 and SR-26 all read clear</b>, and the midday traffic-control posting on SR-88 at Church Street has <b>cleared off the CHP board</b>. The National Weather Service calls tonight <b>mostly cloudy, low near 36 with temperatures rising to around 38 overnight</b>, Sunday <b>areas of frost between 7 and 8 AM, then mostly sunny, high near 51</b>, and <b>no NWS alert is in effect</b> for the Fiddletown point. The CHP Stockton board holds <b>two incidents</b> at the evening read, <b>none in the beat</b>. The evening itself is on: the <b>Sutter Creek Christmas Open House</b> runs its second night, the <b>Las Posadas Candlelight Walk</b> steps off at 6:00 PM, <b>Stealing the Covers</b> at Feist Wines and <b>Sha Na Now</b> at the Sutter Creek Theatre start at 7:00 PM, and <b>On The Farce Day of Christmas</b> takes the Volcano stage at 7:30 PM — <b>nineteen in-beat events</b> in all today, every one built from the events database. Catch Saturn early tonight before the clouds build. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

safety='''
    <div class="item"><p><b>Roads — SR-88 over Carson Pass stays open with no restrictions; Luther Pass is the crest&#8217;s only chain control.</b> Caltrans&#8217; evening reports (5:26 PM) carry <b>no traffic restrictions on SR-88</b>, on <b>I-80</b> or on <b>US-50</b>. <b>SR-89 over Luther Pass still requires chains</b> on all vehicles except 4-wheel-drive with snow tires, from Pickett&#8217;s Junction to 2.7 miles south of the US-50 junction, and <b>Monitor Pass stays closed for the winter</b>. I-80&#8217;s standing items are the westbound truck brake check west of Nyack and a dense fog advisory at the Bay Bridge; US-50 carries a dense fog advisory from Sacramento to the El Dorado County line. In the beat itself, <b>SR-49, SR-124, SR-104 and SR-26 carry no restrictions</b>. The winter closures hold on SR-4, SR-108 and SR-120, and the open lower stretches of SR-4 (Cottage Springs to the Mt. Reba turnoff) and SR-108 (Pinecrest to 13 miles east of Strawberry) still require chains below their closures. The full 21-crossing table stands below, re-read fresh this evening.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-36, SR-44, SR-70, SR-267, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 5:26 PM PT, Dec 5 · CHP CAD Traffic — Stockton center, read 5:26 PM PT, Dec 5</p></div>
    <div class="item"><p><b>Weather — no alert in effect; mostly cloudy tonight, frost early Sunday.</b> At the evening check (5:26 PM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Tonight:</b> mostly cloudy, low near 36, with temperatures rising to around 38 overnight on a light east-southeast wind. <b>Sunday:</b> areas of frost between 7 and 8 AM, then mostly sunny, high near 51. <b>Sunday night:</b> mostly clear, low near 35, with areas of frost after 3 AM. No weather event ran today — the frost-and-fog morning cleared to a sunny afternoon — so there are no storm totals to close out; tonight&#8217;s watch item is the cloud build over the star chart, below.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 5:26 PM PT, Dec 5</p></div>
    <div class="item"><p><b>CHP board — two incidents at the evening read; none stands in the beat.</b> The Stockton center&#8217;s board, updated <b>5:26 PM</b>, holds <b>two incidents</b>, both west of the beat: a <b>no-injury hit-and-run on I-80 west at the Greenback Lane off-ramp</b> (Incident 0230, reported 4:42 PM, North Sacramento area) and an <b>animal hazard on SR-120 east at the Main Street on-ramp</b> (Incident 0145, reported 12:49 PM, Stockton area). The midday posting in the beat — traffic control on SR-88 at Church Street in the Jackson area — has <b>cleared off the board</b>. <b>No chain-control posting stands on the board this evening</b> — the chain picture above is Caltrans&#8217;. Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Volcano, Pine Grove or Martell, and nothing on SR-49, SR-88, SR-124, SR-104 or SR-26.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:26 PM PT, Dec 5 (board updated 5:26:38 PM)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the evening check.</b> No fire incident in the beat appears on the CHP board this evening. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 5:26 PM PT, Dec 5</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

s,e=block_span(html,"today-events"); blk=html[s:e]
blk2,n=re.subn(r'<p><b>The season&#8217;s biggest Saturday — nineteen in-beat events today, the evening still ahead\.</b>.*?</p>','<p><b>The season&#8217;s biggest Saturday — nineteen in-beat events today, and the evening is on.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>nineteen in-beat events stand today</b>, listed below as cards in time order, verified against the feed this evening (491 published rows read) and unchanged from the midday edition. On now: the <b>Sutter Creek Christmas Open House</b> second night and <b>Christmas in Ioneberry R.F.D.</b> in Ione from 5:30 PM. Still ahead tonight: the <b>Las Posadas Candlelight Walk</b> in Sutter Creek at 6:00 PM, <b>Cash Blast</b> at Acorn Ridge Casino at 6:00 PM, <b>Stealing the Covers</b> at Feist Wines, <b>Sha Na Now</b> at the Sutter Creek Theatre and the <b>Summer Night City ABBA tribute</b> in Jackson at 7:00 PM, and <b>On The Farce Day of Christmas</b> in Volcano at 7:30 PM; Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> light up tonight. Tomorrow&#8217;s look-ahead: the <b>Start on Steiner</b> second day, the <b>Volcano Farmers Market</b>, the <b>Holiday Extravaganza</b> in Pine Grove at 3:00 PM, and <b>Game Day</b> at the Fiddletown Community Center at 3:00 PM.</p>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("today intro not found")
html=html[:s]+blk2+html[e:]

# Community Wire freshness: Plymouth Christmas Market item's dated event (Sat Dec 5, 11 AM-4 PM) concluded this afternoon — retire it; gingerbread (Dec 12) rides on.
html=sub(r'<div class="item"><p><b>Save the date — Plymouth&#8217;s Christmas Market, Sat Dec 5\.</b>.*?</div>','',html,flags=re.S,label="cw plymouth retire")

# Star Chart viewing note — evening refresh (box otherwise carried forward)
html=sub(r'<p><b>Viewing note \(honest\):</b> this afternoon runs <b>sunny, high near 50 falling to around 45</b>.*?</p>','<p><b>Viewing note (honest):</b> tonight turns <b>mostly cloudy, low near 36</b> — so catch Saturn early in the evening before the clouds build; the late Geminid watch may be clouded out. Sunday night turns mostly clear, so a clouded-out watch tonight gets a second chance tomorrow.</p>',html,flags=re.S,label="star viewing note")

# Almanac civic note refresh
html=sub(r'A sunny Saturday in the foothills after frost\.','A sunny Saturday in the foothills after frost, closing mostly cloudy tonight.',html,label="almanac note")

# Sierra Passes — FULL fresh rebuild (standing instruction through Sun Dec 6 Evening)
html=sub(r'<p>The desk re-read <b>all 21 crossings fresh at midday</b>.*?</p>','<p>The desk re-read <b>all 21 crossings fresh this evening</b> — and the crest holds its midday shape into the night: <b>ten crossings read fully open, one carries chain control, seven are closed for the winter, and three are marked check before you go</b>. <b>SR-88 over Carson Pass stays open with no restrictions</b>, joining I-80 and US-50, which stay open and unchained. <b>SR-89 over Luther Pass remains the only chained crossing</b>; the winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road, and SR-4&#8217;s and SR-108&#8217;s open lower stretches still carry chain control below their closures. The three Nevada-side rows could not be freshly read this evening, so each carries its last known status with its read time stated. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
T='(Caltrans, 5:26 PM today)'
rows=[
 (r'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td>.*?</td></tr>',
  f'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td><b>Open</b> — no restrictions at the pass {T}; SR-36&#8217;s only controls are one-way traffic far west in Humboldt County (slide removal, delays up to 60 minutes, and bridge construction)</td></tr>'),
 (r'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td>.*?</td></tr>',
  f'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td><b>Open</b> — no restrictions reported on SR-44 {T}</td></tr>'),
 (r'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td>.*?</td></tr>',
  f'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td><b>Open</b> — no restrictions reported on SR-70 {T}</td></tr>'),
 (r'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td>.*?</td></tr>',
  f'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td><b>Open</b> — no restrictions reported on SR-49 in either its central or northern area {T}; SR-49&#8217;s foothill stretch in the beat is likewise clear</td></tr>'),
 (r'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td>.*?</td></tr>',
  f'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td><b>Open</b> — SR-89&#8217;s evening reports carry no restriction north of Truckee {T}; the road&#8217;s controls stand at Luther Pass and the Monitor Pass closure, below</td></tr>'),
 (r'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td>.*?</td></tr>',
  f'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Open</b> — no chain control reported on I-80 {T}; all westbound trucks are required to stop at the brake-check area 0.5 mi west of Nyack</td></tr>'),
 (r'<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td><b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this evening)</td></tr>'),
 (r'<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this evening, Sat Dec 5; last known (Fri Dec 4 morning, Nevada 511): chain control on the summit stretches — chains required on all vehicles except 4-wheel-drive with snow tires</td></tr>'),
 (r'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td>.*?</td></tr>',
  f'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td><b>Open</b> — no restrictions reported on SR-267 {T}</td></tr>'),
 (r'<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this evening, Sat Dec 5; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit; on the California side this evening, US-50 carries no chain control</td></tr>'),
 (r'<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this evening, Sat Dec 5; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td>.*?</td></tr>',
  f'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td><b>Open</b> — no chain control reported on US-50 {T}; a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line</td></tr>'),
 (r'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td>.*?</td></tr>',
  f'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td><b>Chain control</b> — chains or snow tires are required, and chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels, from Pickett&#8217;s Junction to 2.7 mi south of the US-50 junction, across the pass {T}</td></tr>'),
 (r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td>.*?</td></tr>',
  f'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Open</b> — no traffic restrictions reported on SR-88 {T} — the chain control that stood over the pass this morning lifted at midday and stays lifted</td></tr>'),
 (r'<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td>.*?</td></tr>',
  f'<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td><b>Closed</b> — for the winter, from the US 395 junction to the SR-4 junction {T}</td></tr>'),
 (r'<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td>.*?</td></tr>',
  f'<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction {T}; chain control on the open stretch below — chains required except 4-wheel-drive with snow tires from Cottage Springs to the Mt. Reba turnoff</td></tr>'),
 (r'<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td>.*?</td></tr>',
  f'<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, same SR-4 closure {T}</td></tr>'),
 (r'<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td>.*?</td></tr>',
  f'<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 {T}</td></tr>'),
 (r'<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td>.*?</td></tr>',
  f'<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, same SR-108 closure {T}; chain control on the open lower stretch — chains required on all vehicles except 4-wheel-drive with snow tires, from Pinecrest to 13 mi east of Strawberry</td></tr>'),
 (r'<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td>.*?</td></tr>',
  '<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td><b>Open</b> — no restrictions reported on US-395 in the northern area, this summit&#8217;s stretch included (Caltrans, 5:26 PM today)</td></tr>'),
 (r'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td>.*?</td></tr>',
  f'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td><b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 {T}</td></tr>'),
]
for pat,repl in rows:
    html=sub(pat,repl,html,flags=re.S,label="pass row "+pat[12:40])
html=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Sat Dec 5, 2026, 12:30–12:31 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Sat Dec 5, 2026, 5:26 PM PT for this Evening Edition · CHP CAD Traffic — Stockton center, read 5:26 PM today (two incidents, none in the beat, no chain-control posting on the board) · NDOT could not be freshly read this evening — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

open(p,"w",encoding="utf-8").write(html)
print("evening build ok",len(html))
