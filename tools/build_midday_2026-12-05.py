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

html=sub(r'<meta name="fg-edition" content="2026-12-05-morning">','<meta name="fg-edition" content="2026-12-05-midday">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Midday Edition — published 12:30 PM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<header class="masthead fx-[a-z]+">','<header class="masthead fx-snow">',html,label="masthead fx")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ☀️ Sunny this afternoon, high near 50° falling to 45°; mostly cloudy tonight, low 36°; chains have LIFTED on SR-88 over Carson Pass — Luther Pass (SR-89) is the crest&#8217;s only chain control; SR-49, SR-124 &amp; SR-104 clear in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> The crest opens up at midday — chains lift on SR-88 over Carson Pass, and only Luther Pass still chains — as the season&#8217;s biggest Saturday rolls into its evening: Mistletoe on Main and Las Posadas still ahead <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The midday story is the crest letting go. Caltrans&#8217; 12:30 PM reports carry <b>no traffic restrictions at all on SR-88</b> — the chain control over <b>Carson Pass</b> that stood this morning has <b>lifted</b> — and <b>I-80 over Donner Summit and US-50 over Echo Summit stay open with no chain control</b>, leaving <b>SR-89 over Luther Pass as the only chained crossing</b> on the whole table (the winter closures and the chained lower stretches of SR-4 and SR-108 aside). In the beat, <b>SR-49, SR-124, SR-104 and SR-26 all read clear</b>. The National Weather Service calls this afternoon <b>sunny, high near 50 with temperatures falling to around 45</b>, tonight <b>mostly cloudy, low near 36</b>, and <b>no NWS alert is in effect</b> for the Fiddletown point. The CHP Stockton board holds <b>three incidents</b> at midday; one stands in the beat — a <b>traffic-control posting on SR-88 at Church Street</b> in the Jackson area, on the board since 9:52 AM with a unit at scene and no details posted. The day&#8217;s biggest hours are still ahead: <b>Mistletoe on Main Street</b> lights Amador City at 5:00 PM, the <b>Las Posadas Candlelight Walk</b> steps off in Sutter Creek at 6:00 PM, and Plymouth&#8217;s <b>Christmas Market</b> and the <b>Start on Steiner Holiday Open House</b> run their afternoon — <b>nineteen in-beat events</b> in all, every one built from the events database. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

safety='''
    <div class="item"><p><b>Roads — the chains have lifted on SR-88 over Carson Pass; Luther Pass is the crest&#8217;s only chain control.</b> Caltrans&#8217; midday report for SR-88 (12:30 PM) carries <b>no traffic restrictions</b> — the chain control that stood over Carson Pass this morning is gone. <b>SR-89 over Luther Pass still requires chains</b> on all vehicles except 4-wheel-drive with snow tires, from Pickett&#8217;s Junction to 2.7 miles south of the US-50 junction, and <b>Monitor Pass stays closed for the winter</b>. <b>I-80</b> carries no chain control (westbound trucks still stop at the brake-check area west of Nyack, and a dense fog advisory stands at the Bay Bridge); <b>US-50</b> carries no chain control over Echo Summit, with a dense fog advisory from Sacramento to the El Dorado County line. In the beat itself, <b>SR-49, SR-124, SR-104 and SR-26 carry no restrictions</b>. The winter closures hold on SR-4, SR-108 and SR-120, and the open lower stretches of SR-4 (Cottage Springs to the Mt. Reba turnoff) and SR-108 (Pinecrest to 13 miles east of Strawberry) still require chains below their closures. The full 21-crossing table stands below, re-read fresh at midday.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-36, SR-44, SR-70, SR-267, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 12:30–12:31 PM PT, Dec 5 · CHP CAD Traffic — Stockton center, read 12:30 PM PT, Dec 5</p></div>
    <div class="item"><p><b>Weather — no alert in effect; sunny this afternoon, mostly cloudy tonight.</b> At the midday check (12:30 PM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>This afternoon:</b> sunny, high near 50 with temperatures falling to around 45, on a light southwest wind; chance of precipitation 0%. <b>Tonight:</b> mostly cloudy, low near 36, temperatures rising to around 38 overnight. <b>Sunday:</b> areas of frost between 7 and 8 AM, then mostly sunny, high near 51. The frost-and-fog morning has fully cleared — the afternoon is the day&#8217;s fair window, and tonight&#8217;s cloud build is the star chart&#8217;s caveat, below.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 12:30 PM PT, Dec 5</p></div>
    <div class="item"><p><b>CHP board — three incidents at the midday read; one stands in the beat, on SR-88 at Church Street.</b> The Stockton center&#8217;s board, updated <b>12:30 PM</b>, holds <b>three incidents</b>. The one in the beat: <b>Incident 0083, &#8220;Provide Traffic Control&#8221; at <a href="https://maps.apple.com/?ll=38.41312,-120.657981&amp;q=SR-88%20%2F%20Church%20St">SR-88 / Church St</a></b> (Amador area, reported 9:52 AM) — a unit has been at scene since 9:52 AM and the board posts no details; the desk prints the location exactly as the board gives it, pinned to the board&#8217;s own coordinates. Drivers on SR-88 through Jackson should expect a crew or a controlled stretch at Church Street and slow for it. The board&#8217;s other two stand west of the beat: a traffic hazard on SR-12 at N. Clements Rd near Stockton (county roads responding, a unit at scene at 12:29 PM) and foggy conditions on SR-99 northbound at the Mariposa Rd off-ramp in Stockton. <b>No chain-control posting stands on the board at midday</b> — the chain picture above is Caltrans&#8217;. Nothing else stands in Fiddletown, Plymouth, Sutter Creek, Ione, Volcano, Pine Grove or Martell, and nothing on SR-49, SR-124 or SR-104.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 12:30 PM PT, Dec 5 (board updated 12:30:39 PM)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the midday check.</b> No fire incident in the beat appears on the CHP board at midday. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 12:30 PM PT, Dec 5</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

s,e=block_span(html,"today-events"); blk=html[s:e]
blk2,n=re.subn(r'<p><b>The season&#8217;s biggest Saturday — nineteen in-beat events today\.</b>.*?</p>','<p><b>The season&#8217;s biggest Saturday — nineteen in-beat events today, the evening still ahead.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>nineteen in-beat events stand today</b>, listed below as cards in time order, verified against the feed at midday (491 published rows read) and unchanged from the morning edition. Still ahead: <b>Mistletoe on Main Street</b> in Amador City at 5:00 PM, <b>Christmas in Ioneberry R.F.D.</b> in Ione at 5:30 PM, the <b>Sutter Creek Christmas Open House</b> second night with the <b>Las Posadas Candlelight Walk</b> at 6:00 PM, <b>Stealing the Covers</b> at Feist Wines and <b>Sha Na Now</b> at the Sutter Creek Theatre at 7:00 PM, and <b>On The Farce Day of Christmas</b> in Volcano at 7:30 PM; Plymouth&#8217;s <b>Christmas Market</b> and the <b>Start on Steiner Holiday Open House</b> run their afternoon, and Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> light up tonight. Tomorrow&#8217;s look-ahead: the <b>Start on Steiner</b> second day, the <b>Volcano Farmers Market</b>, the <b>Holiday Extravaganza</b> in Pine Grove at 3:00 PM, and <b>Game Day</b> at the Fiddletown Community Center at 3:00 PM.</p>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("today intro not found")
html=html[:s]+blk2+html[e:]

html=sub(r'<p><b>Viewing note \(honest\):</b> today runs <b>sunny after morning frost and patchy fog, high near 50</b>.*?</p>','<p><b>Viewing note (honest):</b> this afternoon runs <b>sunny, high near 50 falling to around 45</b>, but tonight turns <b>mostly cloudy, low near 36</b> — so catch Saturn early in the evening before the clouds build; the late Geminid watch may be clouded out.</p>',html,flags=re.S,label="star viewing note")

html=sub(r'<p>The desk re-read <b>all 21 crossings fresh this morning</b>.*?</p>','<p>The desk re-read <b>all 21 crossings fresh at midday</b> — and the crest has opened further: <b>ten crossings read fully open, one carries chain control, seven are closed for the winter, and three are marked check before you go</b>. The morning&#8217;s chain control on <b>SR-88 over Carson Pass has lifted</b> — Caltrans reports no restrictions on SR-88 at all — joining I-80 and US-50, which stay open and unchained. <b>SR-89 over Luther Pass is now the only chained crossing</b>; the winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road, and SR-4&#8217;s and SR-108&#8217;s open lower stretches still carry chain control below their closures. The three Nevada-side rows could not be freshly read at midday, so each carries its last known status with its read time stated. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
T='(Caltrans, 12:30 PM today)'
rows=[
 (r'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td>.*?</td></tr>',
  f'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td><b>Open</b> — no restrictions at the pass {T}; SR-36&#8217;s only controls are one-way traffic far west in Humboldt County (slide removal, delays up to 60 minutes, and bridge construction)</td></tr>'),
 (r'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td>.*?</td></tr>',
  f'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td><b>Open</b> — no restrictions reported on SR-44 (Caltrans, 12:31 PM today)</td></tr>'),
 (r'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td>.*?</td></tr>',
  f'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td><b>Open</b> — no restrictions reported on SR-70 (Caltrans, 12:31 PM today)</td></tr>'),
 (r'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td>.*?</td></tr>',
  f'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td><b>Open</b> — no restrictions reported on SR-49 in either its central or northern area {T}; SR-49&#8217;s foothill stretch in the beat is likewise clear</td></tr>'),
 (r'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td>.*?</td></tr>',
  f'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td><b>Open</b> — SR-89&#8217;s midday reports carry no restriction north of Truckee {T}; the road&#8217;s controls stand at Luther Pass and the Monitor Pass closure, below</td></tr>'),
 (r'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td>.*?</td></tr>',
  f'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Open</b> — no chain control reported on I-80 {T}; all westbound trucks are required to stop at the brake-check area 0.5 mi west of Nyack</td></tr>'),
 (r'<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td><b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read at midday)</td></tr>'),
 (r'<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read at midday, Sat Dec 5; last known (Fri Dec 4 morning, Nevada 511): chain control on the summit stretches — chains required on all vehicles except 4-wheel-drive with snow tires</td></tr>'),
 (r'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td>.*?</td></tr>',
  '<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td><b>Open</b> — no restrictions reported on SR-267 (Caltrans, 12:31 PM today)</td></tr>'),
 (r'<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read at midday, Sat Dec 5; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit; on the California side at midday, US-50 carries no chain control</td></tr>'),
 (r'<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read at midday, Sat Dec 5; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td>.*?</td></tr>',
  f'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td><b>Open</b> — no chain control reported on US-50 {T}; a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line</td></tr>'),
 (r'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td>.*?</td></tr>',
  f'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td><b>Chain control</b> — chains or snow tires are required, and chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels, from Pickett&#8217;s Junction to 2.7 mi south of the US-50 junction, across the pass {T}</td></tr>'),
 (r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td>.*?</td></tr>',
  f'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Open</b> — no traffic restrictions reported on SR-88 {T} — the chain control that stood over the pass this morning has lifted</td></tr>'),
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
  '<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td><b>Open</b> — no restrictions reported on US-395 in the northern area, this summit&#8217;s stretch included (Caltrans, 12:31 PM today)</td></tr>'),
 (r'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td>.*?</td></tr>',
  f'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td><b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 {T}</td></tr>'),
]
for pat,repl in rows:
    html=sub(pat,repl,html,flags=re.S,label="pass row "+pat[12:40])
html=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Sat Dec 5, 2026, 6:01 AM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Sat Dec 5, 2026, 12:30–12:31 PM PT for this Midday Edition · CHP CAD Traffic — Stockton center, read 12:30 PM today (three incidents, one in the beat — traffic control on SR-88 at Church St — and no chain-control posting on the board) · NDOT could not be freshly read at midday — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

open(p,"w",encoding="utf-8").write(html)
print("midday build ok",len(html))
