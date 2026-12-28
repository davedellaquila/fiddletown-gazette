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

html=sub(r'<meta name="fg-edition" content="2026-12-28-morning">','<meta name="fg-edition" content="2026-12-28-midday">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Midday Edition — published 12:30 PM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌧️ Rain due after 2 PM in the foothills, high near 59 falling to about 49 — SR-88 is open with no restrictions over Carson Pass, chain control stands at three crossings, and the High Wind Watch is now a WARNING for Tue 1 PM–Wed 7 PM, with the Flood Watch standing through Fri night (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Midday: the High Wind Watch is now a Warning for Tuesday — rain arrives after 2 PM today, the crest stays open with chains at three crossings, and the light displays carry tonight <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Monday at midday, and the week&#8217;s weather has stepped up a grade: the High Wind Watch that stood this morning is now a <b>High Wind Warning</b> for Tuesday afternoon through Wednesday evening, and today&#8217;s rain is on its way — due after 2 PM, with half to three-quarters of an inch possible by tonight and as much again overnight.</p>
<ul class="lead-board">
<li><b>Wind —</b> NWS Sacramento issued the <b>High Wind Warning at 11:11 AM today</b>, in effect <b>Tue 1 PM – Wed 7 PM</b>: <b>south winds 20 to 30 mph with gusts 50 to 60 mph expected</b>, strongest Tuesday night into early Wednesday morning. On saturated soils, damaging winds raise the risk of downed trees and power lines; widespread outages are possible, and unsecured holiday decorations are at risk. The <b>Flood Watch</b> (reissued 10:26 AM today) stands Tue afternoon through late Fri night.</li>
<li><b>Weather —</b> <b>This afternoon:</b> rain after 2 PM, mostly cloudy, high near 59 falling to about 49, south wind 7 to 10 mph gusting to 26, precipitation chance 100%. <b>Tonight:</b> rain, low near 41 rising to about 44 overnight. <b>Tuesday:</b> rain, high near 49, gusts to 40 — and Tuesday night brings the warning&#8217;s strongest winds, gusts to 47, with 1 to 2 inches of rain possible.</li>
<li><b>Roads —</b> Caltrans&#8217; 12:30 PM reports carry no restriction on SR-88, SR-49&#8217;s beat stretch, SR-124, SR-104 or SR-26. Chain control stands at <b>three crossings</b> — Fredonyer Pass, Little Truckee Summit and Conway Summit — plus SR-28 along Tahoe&#8217;s north shore; US-50 carries one-way controlled traffic at W Johnson Pass Rd, east of Echo Summit, due to snow. SR-16&#8217;s dense-fog advisory stands on its northern stretch, west and north of the beat.</li>
<li><b>CHP —</b> The Stockton board (updated 12:30:59 PM) lists two postings — an <b>animal hazard on SR-88 just east of Kettleman</b> in the Stockton area (12:22 PM) and a <b>hit-and-run with no injuries on I-5</b> in Stockton (11:09 AM). Nothing stands in the beat&#8217;s towns.</li>
<li><b>Still ahead today —</b> From the events database below: no timed event stands in the beat today — Jackson&#8217;s Tunnel of Lights and Great Christmas Light Show and Sutter Creek&#8217;s Miracle on Main carry the night, running through New Year&#8217;s Eve. Tomorrow: Tapas Tuesday at Krissie Vineyards, 3:00 PM.</li>
<li><b>Tonight —</b> The Moon is a waning gibbous, 71% lit, rising at 10:42 PM; Saturn rides high in the southwest at 8 PM and Jupiter rises about 9 PM — but tonight&#8217;s rain makes it a poor viewing night; the chart shows what would be up.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

safety='''
    <div class="item"><p><b>The High Wind Watch is now a WARNING for Tuesday afternoon through Wednesday evening — and the Flood Watch stands through Friday night.</b> NWS Sacramento issued a <b>High Wind Warning at 11:11 AM today</b>, in effect from <b>1 PM Tuesday, Dec 29, through 7 PM Wednesday, Dec 30</b>: <b>south winds 20 to 30 mph with gusts 50 to 60 mph expected</b>, strongest Tuesday night into early Wednesday morning. Damaging winds on saturated soils will increase the risk for downed trees and power lines; widespread power outages are possible; strong winds will affect unsecured items such as holiday decorations, and travel will be difficult, especially for high-profile vehicles. The <b>Flood Watch</b> (reissued <b>10:26 AM today</b>) stands from <b>Tuesday afternoon through late Friday night, ending Sat Jan 2 at 4:00 AM</b>: a prolonged period of moderate to heavy rainfall is expected, and excessive runoff may flood rivers, creeks, streams and low-lying and flood-prone locations; creeks and streams may rise out of their banks, low-water crossings may be flooded, and storm drains and ditches may clog with debris. The safety banner at the top of this page carries both in full. The desk updates this item every edition while the warning and watch develop.</p><p class="meta">Source: National Weather Service Sacramento — High Wind Warning issued 11:11 AM PT, Dec 28 (Tue Dec 29, 1:00 PM – Wed Dec 30, 7:00 PM PT) · Flood Watch reissued 10:26 AM PT, Dec 28 (Tue Dec 29 afternoon – Sat Jan 2, 4:00 AM PT) · NWS alerts for the Fiddletown point (grid STO 66,60), checked 12:30 PM PT, Dec 28</p></div>
    <div class="item"><p><b>Roads — SR-88 is open with no restrictions over Carson Pass, and every foothill route in the beat reads clear at midday.</b> Caltrans&#8217; 12:30 PM reports carry no traffic restrictions for SR-88, SR-49, SR-124, SR-104 or SR-26. US-50 over Echo Summit reads open, with <b>one-way controlled traffic at W Johnson Pass Rd (El Dorado Co) due to snow</b>; I-80 over Donner Summit is open with no chain control (westbound trucks still stop at the Nyack brake check). Chain control remains at three crossings — Fredonyer Pass, Little Truckee Summit and Conway Summit — plus SR-28 along Tahoe&#8217;s north shore (R-2, Tahoe City to the Nevada line) and the Mono-side stretch of SR-108 below its winter closure. SR-16&#8217;s dense-fog advisory stands from the Colusa/Yolo county line to the Yolo/Sacramento county line, west and north of the beat. The full 21-crossing table stands below: <b>eight crossings closed, three carrying chain control, eight open, and two Nevada-side crossings marked check before you go</b>.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 12:30–12:31 PM PT, Dec 28 · CHP CAD Traffic — Stockton center, read 12:31 PM PT, Dec 28</p></div>
    <div class="item"><p><b>CHP board — two postings at the midday read; none stands in the beat&#8217;s towns.</b> The Stockton center&#8217;s board, updated <b>12:30:59 PM</b>, lists <b>two incidents</b>: an <b>animal hazard on SR-88 just east of Kettleman</b> in the Stockton area (12:22 PM) and a <b>hit-and-run with no injuries on northbound I-5</b> in Stockton (11:09 AM). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Drytown or Volcano, and nothing stands on SR-49, SR-16, SR-26, SR-104 or SR-124 in the beat.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 12:31 PM PT, Dec 28 (board updated 12:30:59 PM, 2 incidents listed)</p></div>
    <div class="item"><p><b>Weather — rain arrives after 2 PM today, and a wet, windy week follows.</b> At the midday check (12:30 PM), the National Weather Service alert feed for the Fiddletown point carries the <b>High Wind Warning</b> and the <b>Flood Watch</b> detailed above — both begin Tuesday. <b>This afternoon:</b> rain after 2 PM, mostly cloudy, high near 59 falling to about 49, south wind 7 to 10 mph gusting to 26, precipitation chance 100%, with a half to three-quarters of an inch possible. <b>Tonight:</b> rain, low near 41 rising to about 44 overnight, gusts to 18, another half to three-quarters of an inch possible. <b>Tuesday:</b> rain, high near 49, gusts to 40. <b>Tuesday night:</b> rain, then showers and thunderstorms, gusts to 47, with 1 to 2 inches possible — the warning&#8217;s peak.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 12:30 PM PT, Dec 28</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the midday check.</b> No fire incident in the beat appears on the CHP board at midday. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 12:31 PM PT, Dec 28</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

# Today events: intro refresh only (cards unchanged — feed verified identical for today)
s0,e0=block_span(html,"today-events")
blk=html[s0:e0]
blk=sub(r'<p><b>Monday in the foothills\.</b>.*?</p>','<p><b>Monday in the foothills.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (547 published rows read at midday). The cards stand as this morning&#8217;s did — no timed event stands in the beat today, and the season-long light displays carry the day and the night, running through New Year&#8217;s Eve.</p>',blk,flags=re.S,label="today intro")
html=html[:s0]+blk+html[e0:]

# Community wire: quiet at midday
wire='''
    <div class="item"><p><b>The wire is quiet at the midday check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar this morning. The midday&#8217;s standing news is the weather stepping up — the High Wind Warning posted for Tuesday afternoon onward and the Flood Watch standing through Friday night — covered above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 28</p></div>
  '''
html=replace_block(html,"community-wire",wire)

# Passes
s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest holds its evening release this morning:.*?</p>','<p>The crest holds at midday: <b>eight crossings are closed, three carry chain control, eight read open, and two are marked check before you go</b>. <b>SR-88 over Carson Pass carries no traffic restrictions</b> (Caltrans, 12:31 PM today), <b>US-50 over Echo Summit reads open</b> with one-way controlled traffic at W Johnson Pass Rd due to snow, and I-80 over Donner Summit, SR-267 over Brockway Summit, SR-49 over Yuba Pass, SR-89 over Luther Pass and SR-36 over Morgan Summit all read open. Chain control stands at Fredonyer Pass (SR-36/SR-44), Little Truckee Summit (SR-89) and Conway Summit (US-395), plus SR-28 along Tahoe&#8217;s north shore and the Mono-side stretch of SR-108 below its winter closure. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road, and SR-70&#8217;s rock-slide closure stands west of Beckwourth Pass. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained at midday. This midday table is refreshed from today&#8217;s 12:30–12:31 PM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")

def row(blk, name, new_status_cell):
    pat=r'(<tr><td><b>'+re.escape(name)+r'</b>.*?<td>[^<]*</td><td>)(.*?)(</td></tr>)'
    new,n=re.subn(pat, lambda m: m.group(1)+new_status_cell+m.group(3), blk, count=1, flags=re.S)
    if n==0: raise SystemExit(f"row not found {name}")
    return new

T="12:30 PM today"
blk=row(blk,"Morgan Summit",f"<b>Open</b> — SR-36 carries no chain line on the Mineral climb at the midday read (Caltrans, {T}); its chain lines stand east toward Susanville, on the Fredonyer approach, and west of Platina")
blk=row(blk,"Fredonyer Pass",f"<b>Chain control</b> — chains or snow tires are required on SR-36 from 5.1 mi west of Susanville to 3 mi west of the US-395 junction, over the summit stretch (Caltrans, {T}); on SR-44, chains or snow tires are required from Viola to 8 mi west of Old Station, over Eskimo Hill on the approach")
blk=row(blk,"Beckwourth Pass",f"<b>Closed west of the pass</b> — SR-70 remains CLOSED from Jarbo Gap to the Greenville Wye due to a rock slide (Caltrans, {T}); no chain line stands over the pass itself in the midday report")
blk=row(blk,"Yuba Pass",f"<b>Open</b> — SR-49 reports no traffic restrictions in either its central or northern area at the midday read (Caltrans, {T})")
blk=row(blk,"Little Truckee Summit",f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-89 from Bliss State Park to Sierraville, from 2 mi north of Truckee to 12.2 mi north of Truckee, over the summit, and from Sierraville to Sattley (R-2) (Caltrans, {T}); SR-28 along Tahoe&#8217;s north shore also carries R-2, Tahoe City to the Nevada line")
blk=row(blk,"Donner Summit",f"<b>Open</b> — I-80 carries no chain control over the summit at the midday read (Caltrans, {T}); all westbound trucks stop at the brake check 0.5 mi west of Nyack")
blk=row(blk,"Donner Pass","<b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read at midday)")
blk=row(blk,"Mount Rose Summit","<b>Open</b> — last fresh read Fri Dec 11, 12:11 PM (Nevada 511): open, no chain control on SR-431; no fresher NDOT read could be obtained at midday, so the row carries that read with its time stated")
blk=row(blk,"Brockway Summit",f"<b>Open</b> — SR-267 reports no traffic restrictions at the midday read (Caltrans, {T}); SR-28 along the north shore carries chain control (R-2) from Tahoe City to the Nevada line")
blk=row(blk,"Spooner Summit","<b>Check before you go</b> — no fresh NDOT read could be obtained at midday, Mon Dec 28; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit")
blk=row(blk,"Daggett Pass","<b>Check before you go</b> — no fresh NDOT read could be obtained at midday, Mon Dec 28; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted")
blk=row(blk,"Echo Summit",f"<b>Open</b> — US-50 carries no chain control over the summit at the midday read (Caltrans, {T}); one-way controlled traffic stands at W Johnson Pass Rd (El Dorado Co) due to snow, east of the summit")
blk=row(blk,"Luther Pass",f"<b>Open</b> — SR-89&#8217;s central report lists no traffic restrictions at the midday read (Caltrans, {T})")
blk=row(blk,"Carson Pass",f"<b>Open</b> — SR-88 reports no traffic restrictions at the midday read (Caltrans, 12:31 PM today); the Carson Spur is open")
blk=row(blk,"Monitor Pass","<b>Closed</b> — for the winter (seasonal closure, carried with its basis stated: today&#8217;s SR-89 central report prints no line for the pass segment, and the pass stands in its winter closure between the SR-4 and US-395 junctions)")
blk=row(blk,"Ebbetts Pass",f"<b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction (Caltrans, {T}); no chain line stands on the open stretch below at midday")
blk=row(blk,"Pacific Grade Summit",f"<b>Closed</b> — for the winter, same SR-4 closure (Caltrans, {T})")
blk=row(blk,"Devil&#8217;s Gate Pass",f"<b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 (Caltrans, {T}); below the closure on the Mono side, chains or snow tires are required from 3.8 mi west of the US-395 junction to the junction")
blk=row(blk,"Sonora Pass",f"<b>Closed</b> — for the winter, same SR-108 closure (Caltrans, {T})")
blk=row(blk,"Conway Summit",f"<b>Chain control</b> — chains or snow tires are required on US-395 from north of Bridgeport to 26 mi south of the Nevada State line and from 20 mi south of the Nevada State line to 3 mi south of the SR-108 junction, the stretches over and north of the summit, and from 8 mi north of the SR-203 junction through the SR-158 junctions (Caltrans, {T}); a high wind advisory stands on US-395 from Bishop to the Nevada State line — travel is not recommended for campers, trailers, or permit loads")
blk=row(blk,"Tioga Pass",f"<b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, {T})")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Mon Dec 28, 2026, 5:28.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Mon Dec 28, 2026, 12:30–12:31 PM PT for this Midday Edition · CHP CAD Traffic — Stockton center, read 12:31 PM today (two incidents, neither in the beat) · Nevada 511 could not be freshly read at midday — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

open(p,"w",encoding="utf-8").write(html)
print("midday build ok",len(html))
