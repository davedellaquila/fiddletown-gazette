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

html=sub(r'<meta name="fg-edition" content="2026-12-04-midday">','<meta name="fg-edition" content="2026-12-04-evening">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Evening Edition — published 5:30 PM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
# Masthead fx rotation: days=7, evening=2, N=23 -> fx-snow
html=sub(r'<header class="masthead fx-[a-z]+">','<header class="masthead fx-snow">',html,label="masthead fx")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌙 Clear and cold tonight, low 34°, areas of frost after 3 AM; chain control on SR-88 (east of Ham&#8217;s Station to Pickett&#8217;s Jct) &amp; Luther Pass — lifted on I-80 &amp; US-50; SR-49, SR-124 &amp; SR-104 clear in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> A clear, cold evening settles over the foothills — the crest loosens as chains lift on I-80 and US-50, frost waits after 3 AM, and Ione&#8217;s Christmas Friday is lit up tonight <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The day ends clear and turning cold. The National Weather Service&#8217;s evening forecast for the Fiddletown point calls tonight <b>clear, low near 34, with areas of frost after 3 AM</b> — and still <b>no NWS alert in effect</b>. Saturday opens with areas of frost before 9 AM, then turns sunny, high near 50. The crest loosened through the afternoon: <b>Caltrans&#8217; 5:26 PM reports carry no chain control on I-80 or US-50</b> — the chains that stood over Donner and Echo Summits at midday have lifted, leaving <b>chain control on SR-88 over Carson Pass</b> (4.5 miles east of Ham&#8217;s Station to Pickett&#8217;s Junction) <b>and on SR-89 over Luther Pass</b>, with the lower stretches below the SR-4 and SR-108 winter closures still chained. In the beat, <b>SR-49, SR-124, SR-104 and SR-26 all read clear</b>. The CHP Stockton board at 5:26 PM holds <b>four incidents, none in the beat</b>; the nearest is an ambulance-en-route collision on SR-4 at Horseshoe Lane near Copperopolis. Tonight belongs to Ione and the Christmas towns: <b>Hometown Christmas</b> is on Main Street until 8:00 PM, <b>Christmas in Ioneberry R.F.D.</b> is on stage at Cornerstone Church, the <b>Sutter Creek Christmas Open House</b> runs 6:00–9:00 PM, and Jackson and Volcano have their Christmas plays — <b>nine in-beat events</b> in all, every one built from the events database. Dress for frost if you are out late; the sky, at least, is clear for Saturn. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

safety='''
    <div class="item"><p><b>Roads — chains lift on I-80 and US-50; chain control holds on SR-88 over Carson Pass and SR-89 over Luther Pass.</b> Caltrans&#8217; evening reports (5:26 PM) require <b>chains on all vehicles except 4-wheel-drive with snow tires on SR-88 from 4.5 miles east of Ham&#8217;s Station (Amador Co) to Pickett&#8217;s Junction (Alpine Co)</b>, and the same over <b>Luther Pass on SR-89, from Pickett&#8217;s Junction to 2.7 miles south of the US-50 junction</b>. <b>I-80 and US-50 carry no chain control this evening</b> — I-80&#8217;s only standing item is the westbound truck brake check west of Nyack, and US-50 carries a dense fog advisory from Sacramento to the El Dorado County line. In the beat itself, <b>SR-49, SR-124, SR-104 and SR-26 carry no restrictions</b>. Across the crest: <b>SR-4</b> requires chains from Cottage Springs to the Mt. Reba turnoff below Ebbetts Pass&#8217;s winter closure, and <b>SR-108</b> requires chains from Pinecrest to 13 miles east of Strawberry below Sonora Pass&#8217;s winter closure; SR-36, SR-44, SR-70 and SR-267 all read clear at their passes, and US-395&#8217;s northern stretch north of Madeline reopened to normal traffic at 4:27 PM. The full 21-crossing table stands below, re-read fresh this evening.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-49, SR-124, SR-104, SR-26, SR-36, SR-44, SR-70, SR-89, SR-267, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 5:26 PM PT, Dec 4 · CHP CAD Traffic — Stockton center, read 5:26–5:27 PM PT, Dec 4</p></div>
    <div class="item"><p><b>Weather — no alert in effect; clear tonight, frost after 3 AM.</b> At the evening check (5:27 PM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Tonight:</b> clear, low near 34, with <b>areas of frost after 3 AM</b> and a light northeast wind. <b>Saturday:</b> areas of frost before 9 AM, then sunny, high near 50. <b>Saturday night:</b> mostly cloudy, low near 35, with areas of frost after 5 AM. The midday fog wording has given way to this fresher, colder read — tonight&#8217;s watch item is frost, and tender plants and pipes want their covers.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 5:27 PM PT, Dec 4</p></div>
    <div class="item"><p><b>CHP board — four incidents at the evening read; none stands in the beat.</b> The Stockton center&#8217;s board, updated <b>5:26 PM</b>, holds <b>four incidents</b> and <b>no chain-control or snow posting</b> — the chain picture above is Caltrans&#8217;. The nearest to the beat is an <b>ambulance-en-route collision on SR-4 at Horseshoe Ln, in Copperopolis</b> (Incident 0280, reported 5:14 PM, San Andreas area). The board&#8217;s other three stand west of the beat: a <b>report of fire at the I-5 south / SR-4 west off-ramp in Stockton</b> (Incident 0268, 4:48 PM), an <b>animal hazard on I-5 north at the Walnut Grove Rd off-ramp</b> (Incident 0232, 3:57 PM), and a <b>no-injury collision on SR-4 at Escalon Bellota Rd</b> (Incident 0227, 3:47 PM, Stockton area). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Volcano, Pine Grove or Martell, and nothing on SR-49, SR-88, SR-124, SR-104 or SR-26 — the midday SR-26 collision in the San Andreas area has cleared off the board.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:26–5:27 PM PT, Dec 4</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the evening check.</b> No fire incident in the beat appears on the CHP board this evening; the board&#8217;s only fire item is the report of fire at the I-5 / SR-4 off-ramp in Stockton, above. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 5:26–5:27 PM PT, Dec 4</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

# Today intro — evening form; nine DB cards stand (feed re-verified this evening, 491 rows, unchanged)
s,e=block_span(html,"today-events"); blk=html[s:e]
blk2,n=re.subn(r'<p><b>Ione&#8217;s big Friday — nine in-beat events today, the evening still ahead\.</b>.*?</p>','<p><b>Ione&#8217;s big Friday — nine in-beat events today, and the evening is on.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>nine in-beat events stand today</b>, listed below as cards in time order, verified against the feed this evening (491 published rows read) and unchanged from the midday edition. On now: <b>Ione Hometown Christmas</b> on Main Street until 8:00 PM, <b>Christmas in Ioneberry R.F.D.</b> at Cornerstone Church from 5:30 PM, and the <b>Sutter Creek Christmas Open House</b>, 6:00–9:00 PM. Still ahead tonight: <b>Tiny Tim&#8217;s Christmas Carol</b> in Jackson at 7:00 PM and <b>On The Farce Day of Christmas</b> in Volcano at 7:30 PM; the <b>Amador City Holiday Market</b> runs its day, the <b>CE Barrel Racing Cowboy Christmas Tree Race</b> is at the Ed Hughes Arena in Ione, and Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> light up tonight. Tomorrow&#8217;s look-ahead: the season&#8217;s biggest Saturday — <b>Plymouth&#8217;s Christmas Market</b>, the <b>Start on Steiner Holiday Open House</b>, <b>Mistletoe on Main Street</b> in Amador City, the <b>Las Posadas Candlelight Walk</b> in Sutter Creek, and <b>Amador Cars &amp; Coffee</b> in Jackson.</p>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("today intro not found")
html=html[:s]+blk2+html[e:]

# Star Chart viewing note refresh for evening conditions (box otherwise carried forward)
html=sub(r'<p><b>Viewing note \(honest\):</b> this afternoon is <b>sunny, high near 54 falling to around 51</b>.*?</p>','<p><b>Viewing note (honest):</b> tonight is <b>clear, low near 34, with areas of frost after 3 AM</b> — the best sky of the week, and the evening is moonless. Saturn is up in the south at 8 PM; look early and dress for frost, and give the building Geminids a look late before the cold settles in. Saturday night turns mostly cloudy, so tonight is the window.</p>',html,flags=re.S,label="star viewing note")

# Almanac civic note refresh (sun/moon facts unchanged)
html=sub(r'A clear, cold Friday in the foothills\.','A clear, cold Friday in the foothills, closing clear tonight with frost after 3 AM.',html,label="almanac note")

# Sierra Passes — FULL fresh rebuild (standing instruction through Sun Dec 6 Evening)
html=sub(r'<p>The desk re-read <b>all 21 crossings fresh at midday</b>.*?</p>','<p>The desk re-read <b>all 21 crossings fresh this evening</b> — and the crest loosened again: <b>nine crossings read fully open, four carry chain control, seven are closed for the winter, and one is marked check before you go</b>. The midday chains have <b>lifted on I-80 over Donner Summit and US-50 over Echo Summit</b>. Chain control stands on <b>SR-88 over Carson Pass</b> (4.5 mi east of Ham&#8217;s Station to Pickett&#8217;s Junction) and <b>SR-89 over Luther Pass</b>, and — on this morning&#8217;s fresh Nevada reads — <b>SR-431 over Mount Rose Summit and US-50 over Spooner Summit</b>. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road; SR-4&#8217;s and SR-108&#8217;s open lower stretches also carry chain control below their closures. The three Nevada-side rows carry this morning&#8217;s fresh NDOT reads (Dec 4) with their read times stated — NDOT was not re-read this evening — and Daggett Pass (SR-207) carries its last known status with its read time stated, never a silent carry. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
T="(Caltrans, 5:26 PM today)"
rows=[
 (r'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td>.*?</td></tr>',
  f'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td><b>Open</b> — no restrictions at the pass {T}; SR-36&#8217;s only controls are one-way traffic on its far-western Humboldt County stretches (slide removal, delays up to 60 minutes)</td></tr>'),
 (r'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td>.*?</td></tr>',
  f'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td><b>Open</b> — no restrictions reported on SR-44 {T}</td></tr>'),
 (r'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td>.*?</td></tr>',
  f'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td><b>Open</b> — no restrictions reported on SR-70 {T}</td></tr>'),
 (r'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td>.*?</td></tr>',
  f'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td><b>Open</b> — no restrictions reported on SR-49 in either its central or northern area {T}, and SR-49&#8217;s foothill stretch in the beat is likewise clear</td></tr>'),
 (r'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td>.*?</td></tr>',
  f'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td><b>Open</b> — SR-89&#8217;s northern-area report carries no restriction north of Truckee {T}; the road&#8217;s only chain control is over Luther Pass, far south</td></tr>'),
 (r'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td>.*?</td></tr>',
  f'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Open</b> — no chain control reported on I-80 {T} — the midday chains over the summit have lifted; all westbound trucks must still stop at the brake-check area 0.5 mi west of Nyack</td></tr>'),
 (r'<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td><b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this evening)</td></tr>'),
 (r'<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 (Nev.)</td><td><b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive with snow tires on the summit stretches, including Diamond Peak to the Incline Lake Recreation Area (NDOT via Nevada 511, fresh read this morning, Fri Dec 4, about 9:55–10:22 AM — not re-read this evening)</td></tr>'),
 (r'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td>.*?</td></tr>',
  f'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td><b>Open</b> — no restrictions reported on SR-267 {T}</td></tr>'),
 (r'<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 (Nev.)</td><td><b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive with snow tires from Glenbrook to Carson City, through the SR-28 junction over the summit (NDOT, as summarized Fri Dec 4 at 8:15 AM — a fresh read today, not re-read this evening); on the California side this evening Caltrans carries no chain control on US-50, only a dense fog advisory from Sacramento to the El Dorado County line</td></tr>'),
 (r'<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this evening, Fri Dec 4; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td>.*?</td></tr>',
  f'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td><b>Open</b> — no chain control reported on US-50 {T} — the midday chains over the summit have lifted; a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line, well west of the summit</td></tr>'),
 (r'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td>.*?</td></tr>',
  f'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td><b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires from Pickett&#8217;s Junction to 2.7 mi south of the US-50 junction, across the pass {T}</td></tr>'),
 (r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td>.*?</td></tr>',
  '<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires from 4.5 mi east of Ham&#8217;s Station to Pickett&#8217;s Junction, across the pass (Caltrans, 5:26 PM today)</td></tr>'),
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
  '<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td><b>Open</b> — no restriction reported on this summit&#8217;s stretch (Caltrans, 5:26 PM today); US-395 north of Madeline in Lassen County reopened to normal traffic at 4:27 PM today</td></tr>'),
 (r'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td>.*?</td></tr>',
  '<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td><b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 5:26 PM today)</td></tr>'),
]
for pat,repl in rows:
    html=sub(pat,repl,html,flags=re.S,label="pass row "+pat[12:40])
html=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Fri Dec 4, 2026, 12:18–12:31 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Fri Dec 4, 2026, 5:26 PM PT for this Evening Edition · CHP CAD Traffic — Stockton center, read 5:26–5:27 PM today (four incidents, none in the beat, no chain-control posting on the board) · Nevada side: Mount Rose and Spooner rows from fresh NDOT reads this morning (Nevada 511, about 9:55–10:22 AM; NDOT summary at 8:15 AM), not re-read this evening and stated so in their rows · Daggett Pass could not be freshly read — its row carries its last known status with its read time stated · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

open(p,"w",encoding="utf-8").write(html)
print("evening build ok",len(html))
