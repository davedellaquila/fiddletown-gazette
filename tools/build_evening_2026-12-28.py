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

html=sub(r'<meta name="fg-edition" content="2026-12-28-midday">','<meta name="fg-edition" content="2026-12-28-evening">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Evening Edition — published 5:30 PM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌧️ Rain tonight in the foothills, low near 41 — SR-70&#8217;s rock-slide closure west of Beckwourth Pass is LIFTED, SR-88 is open with no restrictions, chain control stands at three crossings (Morgan Summit newly chained, Fredonyer clear), and the High Wind Warning stands Tue 1 PM–Wed 7 PM with the Flood Watch through Fri night (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Evening: SR-70 reopens west of Beckwourth Pass, the crest reshuffles its chains, and tonight&#8217;s rain sets up Tuesday&#8217;s wind warning <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Monday evening, and the day&#8217;s rain is the opening act for the week&#8217;s storm: rain tonight, with a half to three-quarters of an inch possible, ahead of Tuesday&#8217;s <b>High Wind Warning</b> (Tue 1 PM – Wed 7 PM, gusts 50 to 60 mph) and the <b>Flood Watch</b> standing through Friday night. The crest reshuffled at the evening read — SR-70&#8217;s rock-slide closure west of Beckwourth Pass has lifted, Fredonyer Pass and Tahoe&#8217;s north shore have cleared, and Morgan Summit has picked up chain control in their place. The Safety Wire below carries the warning, the road reports and the CHP board in full; the season&#8217;s light displays carry tonight, and the Star Chart shows the sky the rain will hide.</p>
<!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

safety='''
    <div class="item"><p><b>Roads — SR-70&#8217;s rock-slide closure west of Beckwourth Pass is LIFTED, and the crest reshuffles its chains at the evening read.</b> Caltrans&#8217; 5:26 PM report for SR-70 lists <b>no traffic restrictions</b> — the closure from Jarbo Gap to the Greenville Wye that stood this morning and at midday is gone, and Beckwourth Pass reads open. Elsewhere the chains moved: <b>SR-36 now requires chains or snow tires from 4.3 mi west of Mineral to 9 mi east of Mineral, over Morgan Summit</b>, while the Fredonyer Pass lines on SR-36 and SR-44 have lifted and Fredonyer reads open; <b>SR-28 along Tahoe&#8217;s north shore reports no restrictions</b> — its R-2 is lifted; and <b>US-50 reopened to normal traffic east of Kyburz at 2:49 PM today</b>, clearing the W Johnson Pass Rd one-way control, with Echo Summit open. Chain control stands at <b>three crossings</b> — Morgan Summit, Little Truckee Summit (SR-89, R-2 Bliss State Park to Sugar Pine and north of Truckee, with SR-89 also closed Emerald Bay to Bliss Park due to snow) and Conway Summit (US-395, chains or snow tires from Bridgeport to 3 mi north of Bridgeport, with a high wind advisory from the Nevada State line to Johnstonville). I-80 over Donner Summit carries no passenger chain line, but trucks are screened both ways — eastbound at Applegate, westbound at Mogul — and must have maximum chains in their possession. In the beat, SR-88, SR-49, SR-124, SR-104 and SR-26 carry no restriction; SR-16&#8217;s dense-fog advisory stands on its northern stretch. The full 21-crossing table stands below: <b>seven crossings closed, three carrying chain control, nine open, and two Nevada-side crossings marked check before you go</b>.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 5:26 PM PT, Dec 28 · CHP CAD Traffic — Stockton center, read 5:26 PM PT, Dec 28</p></div>
    <div class="item"><p><b>The High Wind Warning stands for Tuesday afternoon through Wednesday evening, and the Flood Watch through Friday night.</b> NWS Sacramento&#8217;s <b>High Wind Warning</b> (issued 11:11 AM today) runs from <b>1 PM Tuesday, Dec 29, through 7 PM Wednesday, Dec 30</b>: <b>south winds 20 to 30 mph with gusts 50 to 60 mph expected</b>, strongest Tuesday night into early Wednesday morning — damaging winds on saturated soils raise the risk of downed trees and power lines, widespread outages are possible, and unsecured holiday decorations are at risk. The <b>Flood Watch</b> (reissued 10:26 AM today) stands from <b>Tuesday afternoon through late Friday night, ending Sat Jan 2 at 4:00 AM</b>: a prolonged period of moderate to heavy rainfall may flood rivers, creeks, streams and low-lying spots, with low-water crossings flooded and storm drains clogged with debris. The safety banner at the top of this page carries both in full. Tonight&#8217;s rain is the storm&#8217;s front edge, not its peak.</p><p class="meta">Source: National Weather Service Sacramento — High Wind Warning issued 11:11 AM PT, Dec 28 (Tue Dec 29, 1:00 PM – Wed Dec 30, 7:00 PM PT) · Flood Watch reissued 10:26 AM PT, Dec 28 (Tue Dec 29 afternoon – Sat Jan 2, 4:00 AM PT) · NWS alerts for the Fiddletown point (grid STO 66,60), checked 5:26 PM PT, Dec 28</p></div>
    <div class="item"><p><b>CHP board — one posting at the evening read; it does not stand in the beat.</b> The Stockton center&#8217;s board, updated <b>5:26:35 PM</b>, lists <b>one incident</b>: a <b>traffic collision with unknown injuries at 15000–15749 E River Rd</b> in the Stockton area (5:23 PM). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Drytown or Volcano, and nothing stands on SR-88, SR-49, SR-124, SR-104 or SR-16 in the beat.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:26 PM PT, Dec 28 (board updated 5:26:35 PM, 1 incident listed)</p></div>
    <div class="item"><p><b>Weather — rain tonight, and the wet, windy week follows.</b> At the evening check (5:26 PM), the only alerts for the Fiddletown point are the High Wind Warning and Flood Watch above, both beginning Tuesday. <b>Tonight:</b> rain, low near 41 rising to about 44 overnight, gusts to 18, with a half to three-quarters of an inch possible — on top of this afternoon&#8217;s half to three-quarters possible. <b>Tuesday:</b> rain, high near 49, gusts to 40. <b>Tuesday night:</b> rain, then showers and thunderstorms, gusts to 47, with 1 to 2 inches possible — the warning&#8217;s peak and the flood-relevant night. No measured rain total for today is claimed — the paper prints totals only from a sourced read.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 5:26 PM PT, Dec 28</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the evening check.</b> No fire incident in the beat appears on the CHP board this evening. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 5:26 PM PT, Dec 28</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

s0,e0=block_span(html,"today-events")
blk=html[s0:e0]
blk=sub(r'<p><b>Monday in the foothills\.</b>.*?</p>','<p><b>Monday in the foothills.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (547 published rows read this evening). What remains of the day is the night itself: no timed event stands in the beat, and the season-long light displays — Jackson&#8217;s Tunnel of Lights and Great Christmas Light Show and Sutter Creek&#8217;s Miracle on Main — carry the evening, running through New Year&#8217;s Eve. Tomorrow brings Tapas Tuesday at Krissie Vineyards, 3:00 PM.</p>',blk,flags=re.S,label="today intro")
html=html[:s0]+blk+html[e0:]

wire='''
    <div class="item"><p><b>The wire is quiet at the evening check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar today. The evening&#8217;s standing news is tonight&#8217;s rain, the High Wind Warning and Flood Watch posted for Tuesday onward, and SR-70&#8217;s reopening west of Beckwourth Pass — covered above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 28</p></div>
  '''
html=replace_block(html,"community-wire",wire)

html=sub(r'Ahead on the civic clock: rain returns this afternoon, the High Wind and Flood Watches run Tuesday afternoon onward \(the Flood Watch through late Friday night\), Tapas Tuesday pours at Krissie Vineyards tomorrow, and New Year&#8217;s Eve falls Thursday, Dec 31\.',
 'Ahead on the civic clock: the High Wind Warning runs Tuesday 1 PM through Wednesday 7 PM and the Flood Watch Tuesday afternoon through late Friday night, Tapas Tuesday pours at Krissie Vineyards tomorrow, and New Year&#8217;s Eve falls Thursday, Dec 31.',html,label="almanac civic")

# Passes
s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest holds at midday:.*?</p>','<p>The crest reshuffles at evening: <b>seven crossings are closed, three carry chain control, nine read open, and two are marked check before you go</b>. <b>SR-70 west of Beckwourth Pass is OPEN again</b> — Caltrans&#8217; 5:26 PM report lists no restrictions, the rock-slide closure lifted — and <b>Fredonyer Pass reads open</b>, its SR-36/SR-44 chain lines gone, while <b>Morgan Summit picks up chain control</b> (chains or snow tires, 4.3 mi west of Mineral to 9 mi east of Mineral). <b>SR-88 over Carson Pass carries no traffic restrictions</b>, US-50 over Echo Summit is open (reopened to normal traffic east of Kyburz at 2:49 PM today), SR-28&#8217;s north-shore chain control is lifted, and I-80 over Donner Summit, SR-267 over Brockway Summit, SR-49 over Yuba Pass and SR-89 over Luther Pass all read open — I-80 trucks are screened both ways and must carry maximum chains. Chain control stands at Morgan Summit, Little Truckee Summit (SR-89, with the Emerald Bay–Bliss Park stretch closed for snow) and Conway Summit (US-395 at Bridgeport, with a high wind advisory north to the Nevada line), plus the Mono-side stretch of SR-108 below its winter closure. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this evening. This evening table is refreshed from today&#8217;s 5:26 PM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")

def row(blk, name, new_status_cell):
    pat=r'(<tr><td><b>'+re.escape(name)+r'</b>.*?<td>[^<]*</td><td>)(.*?)(</td></tr>)'
    new,n=re.subn(pat, lambda m: m.group(1)+new_status_cell+m.group(3), blk, count=1, flags=re.S)
    if n==0: raise SystemExit(f"row not found {name}")
    return new

T="5:26 PM today"
blk=row(blk,"Morgan Summit",f"<b>Chain control</b> — chains or snow tires are required on SR-36 from 4.3 mi west of Mineral to 9 mi east of Mineral, over the summit (Caltrans, {T}) — newly chained at the evening read; SR-36&#8217;s other one-way controls tonight are slide work in Humboldt Co, west of the crest")
blk=row(blk,"Fredonyer Pass",f"<b>Open</b> — SR-36&#8217;s Susanville chain line and SR-44&#8217;s Eskimo Hill line have both lifted at the evening read; SR-44 reports no traffic restrictions (Caltrans, {T})")
blk=row(blk,"Beckwourth Pass",f"<b>Open</b> — SR-70 reports <b>no traffic restrictions</b> at the evening read (Caltrans, {T}) — the rock-slide closure from Jarbo Gap to the Greenville Wye, west of the pass, is LIFTED")
blk=row(blk,"Yuba Pass",f"<b>Open</b> — SR-49 reports no traffic restrictions in either its central or northern area at the evening read (Caltrans, {T})")
blk=row(blk,"Little Truckee Summit",f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-89 from Bliss State Park to Sugar Pine, from 2 mi north of Truckee to 12.2 mi north of Truckee, and from Sierraville to Sattley (R-2) (Caltrans, {T}); SR-89 is also closed from Emerald Bay to Bliss Park due to snow, and SR-28 along the north shore now reports no restrictions")
blk=row(blk,"Donner Summit",f"<b>Open</b> — I-80 carries no passenger chain line over the summit at the evening read (Caltrans, {T}); eastbound trucks are screened at Applegate and westbound trucks at Mogul, both required to have maximum chains in their possession, permit loads are prohibited, and all westbound trucks stop at the brake check 0.5 mi west of Nyack")
blk=row(blk,"Donner Pass","<b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this evening)")
blk=row(blk,"Mount Rose Summit","<b>Open</b> — last fresh read Fri Dec 11, 12:11 PM (Nevada 511): open, no chain control on SR-431; no fresher NDOT read could be obtained this evening, so the row carries that read with its time stated")
blk=row(blk,"Brockway Summit",f"<b>Open</b> — SR-267 reports no traffic restrictions at the evening read (Caltrans, {T}); SR-28 along the north shore likewise reports no restrictions — its chain control has lifted")
blk=row(blk,"Spooner Summit","<b>Check before you go</b> — no fresh NDOT read could be obtained this evening, Mon Dec 28; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit")
blk=row(blk,"Daggett Pass","<b>Check before you go</b> — no fresh NDOT read could be obtained this evening, Mon Dec 28; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted")
blk=row(blk,"Echo Summit",f"<b>Open</b> — US-50 reopened to normal traffic at 1.6 mi east of Kyburz at 2:49 PM today (Caltrans, {T}); no chain control stands over the summit and the W Johnson Pass Rd one-way control has cleared")
blk=row(blk,"Luther Pass",f"<b>Open</b> — SR-89&#8217;s central report lists no traffic restrictions at the evening read (Caltrans, {T})")
blk=row(blk,"Carson Pass",f"<b>Open</b> — SR-88 reports no traffic restrictions at the evening read (Caltrans, {T}); the Carson Spur is open")
blk=row(blk,"Monitor Pass","<b>Closed</b> — for the winter (seasonal closure, carried with its basis stated: today&#8217;s SR-89 central report prints no line for the pass segment, and the pass stands in its winter closure between the SR-4 and US-395 junctions)")
blk=row(blk,"Ebbetts Pass",f"<b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction (Caltrans, {T}); a dense fog advisory stands on SR-4&#8217;s Bay Area stretch, west of the beat")
blk=row(blk,"Pacific Grade Summit",f"<b>Closed</b> — for the winter, same SR-4 closure (Caltrans, {T})")
blk=row(blk,"Devil&#8217;s Gate Pass",f"<b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 (Caltrans, {T}); below the closure on the Mono side, chains or snow tires are required from 3.8 mi west of the US-395 junction to the junction")
blk=row(blk,"Sonora Pass",f"<b>Closed</b> — for the winter, same SR-108 closure (Caltrans, {T})")
blk=row(blk,"Conway Summit",f"<b>Chain control</b> — chains or snow tires are required on US-395 from Bridgeport to 3 mi north of Bridgeport, on the climb toward the summit (Caltrans, {T}); a high wind advisory stands on US-395 from the Nevada State line to Johnstonville — travel is not recommended for campers, trailers, or permit loads")
blk=row(blk,"Tioga Pass",f"<b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, {T})")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Mon Dec 28, 2026, 12:30–12:31 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Mon Dec 28, 2026, 5:26 PM PT for this Evening Edition · CHP CAD Traffic — Stockton center, read 5:26 PM today (one incident, in the Stockton area, none in the beat) · Nevada 511 could not be freshly read this evening — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

open(p,"w",encoding="utf-8").write(html)
print("evening build ok",len(html))
