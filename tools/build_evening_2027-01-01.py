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

html=sub(r'<meta name="fg-edition" content="2027-01-01-midday">','<meta name="fg-edition" content="2027-01-01-evening">',html,label="fg-edition")
html=sub(r'<header class="masthead fx-leaves">','<header class="masthead fx-snow">',html,label="fx rotation")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Evening Edition — published 5:45 PM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌧️ Friday evening in the foothills — the Flood Watch stands through late tonight, ending 4:00 AM; a slight chance of rain before 7 PM, then patchy fog and patchy frost, low near 34; SR-88 is CLOSED west of Silver Lake, on the Carson Spur and to westbound traffic at the SR-89 east junction, with chains required from Cooks Station to Peddler Hill (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Friday evening, New Year&#8217;s Day: the Flood Watch runs its last night, SR-88&#8217;s closures stand unchanged, the crest holds at nine closed and nine chained — and the year&#8217;s first pouring weekend opens tomorrow in Plymouth <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Friday evening in the foothills, the first day of 2027 closing quiet and wet: the Flood Watch stands through late tonight, ending at 4:00 AM, and after a slight chance of rain before 7 PM the night turns to patchy fog and patchy frost, low near 34. SR-88&#8217;s closures stand unchanged at the evening read — the banner above has the headline and the Safety Wire has the full road report. The crest holds where midday left it: nine crossings closed, nine carrying chain control, one open, and two Nevada-side crossings marked check before you go. The CHP board at the evening read carries three postings, none of them in the beat&#8217;s towns, and the day&#8217;s fire checks stayed quiet. The calendar stayed quiet today — no dated event in the beat stood in the events database for New Year&#8217;s Day — and tomorrow the year&#8217;s first pouring weekend begins in Plymouth, when Fraser Family Vineyards opens its First Weekends for January. Rain returns Saturday night and Sunday. The Moon is a waning crescent, 30% lit; tonight&#8217;s fog is expected to hide the sky the Star Chart draws.</p>
<!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

banner='''<div class="banner" role="alert"><p><b>🚧 SR-88 — CLOSED WEST OF SILVER LAKE, ON THE CARSON SPUR AND TO WESTBOUND TRAFFIC AT THE SR-89 EAST JUNCTION; CHAINS COOKS STATION TO PEDDLER HILL.</b> A closure applies regardless of vehicle or chains — do not travel SR-88 into the closed high-country segments while they are closed. The full road report is in the Safety Wire below. Sources: <a href="https://roads.dot.ca.gov/roadscell.php?roadnumber=88">Caltrans road report — SR-88</a> · <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>.</p><p><b>🌧️ FLOOD WATCH CONTINUES THROUGH LATE TONIGHT — NWS Sacramento.</b> The <b>Flood Watch remains in effect through late tonight, ending Sat Jan 2 at 4:00 AM</b> — reissued 12:11 PM Fri Jan 1 — for the Motherlode, including the Fiddletown area. It is the only alert in force for the Fiddletown point this evening; its full text is in the Safety Wire below. Source: <a href="https://api.weather.gov/alerts/active?point=38.5035,-120.7574">NWS alerts — Fiddletown point</a>.</p><p class="meta">Updated 5:45 PM PT, Fri Jan 1, 2027</p></div>'''
html=replace_block(html,"safety-banner",banner)

safety='''
    <div class="item"><p><b>The Flood Watch runs its last night — in effect through late tonight, ending 4:00 AM, and still the only alert in force.</b> NWS Sacramento&#8217;s <b>Flood Watch</b> (reissued <b>12:11 PM today</b>) runs <b>through late tonight, ending Sat Jan 2 at 4:00 AM</b>: flooding caused by excessive rainfall remains possible — excessive runoff may flood rivers, creeks, streams and low-lying and flood-prone locations, creeks and streams may rise out of their banks, low-water crossings may be flooded, and storm drains and ditches may clog with debris. No Flood Warning, Flood Advisory, Winter Storm or Red Flag alert stands for the Fiddletown point this evening. Tonight&#8217;s rain chance, fog and frost are in the forecast panel at the top of the page; the watch above is the evening&#8217;s weather story, and rain returns Saturday night into Sunday.</p><p class="meta">Source: National Weather Service Sacramento — Flood Watch reissued 12:11 PM PT, Jan 1 (in effect through Sat Jan 2, 4:00 AM) · NWS alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 5:26 PM PT, Jan 1</p></div>
    <div class="item"><p><b>Roads — SR-88 is CLOSED west of Silver Lake, on the Carson Spur and to westbound traffic at the SR-89 east junction; the foothill routes in the beat are otherwise clear.</b> Caltrans&#8217; <b>5:26 PM</b> report lists SR-88 <b>closed 0.2 mi west of Silver Lake (Amador Co) due to snow</b>, <b>closed from 3.5 mi east of Silver Lake to Kirkwood (the Carson Spur) due to avalanche control</b>, and <b>closed to westbound traffic at the East Jct of SR 89 (Alpine Co) due to a traffic collision</b>, with <b>chains required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from Cooks Station to Peddler Hill</b> on the open stretch — unchanged from midday. <b>SR-49 carries no traffic restrictions in its central stretch</b> — its snow closures stand far north, in Yuba and Sierra counties, outside the beat — and <b>SR-26, SR-124 and SR-104 carry no restrictions</b>. Over the crest, the 21-crossing table below was re-read fresh this evening: <b>nine crossings closed, nine carrying chain control, one open, and two Nevada-side crossings marked check before you go</b> — the tally stands where midday left it.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-49, SR-26, SR-124 &amp; SR-104 and every Sierra crossing route, checked 5:26 PM PT, Jan 1 · CHP CAD Traffic — Stockton center, read 5:27 PM PT, Jan 1</p></div>
    <div class="item"><p><b>CHP board — three postings at the evening read, none of them in the beat&#8217;s towns.</b> The Stockton center&#8217;s board, updated <b>5:27:06 PM</b>, lists <b>three incidents</b>: the standing <b>chain control posting for Amador/Calaveras</b> (5:48 AM — the SR-88 chain requirement in the Caltrans report above), an <b>animal hazard on SR-99 at SR-4 in Stockton</b> (5:04 PM), and <b>roadway flooding at N Johnson Rd and E Acampo Rd</b> in the Stockton area (1:05 PM). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek or Ione, and there are no fire or evacuation items. The two no-injury collisions from the afternoon board have cleared.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:27 PM PT, Jan 1 (board updated 5:27:06 PM, 3 incidents listed)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the evening check.</b> CAL FIRE&#8217;s incident list returned no active incident in Amador County at the 5:20 PM safety poll, Watch Duty&#8217;s area view showed no active fire or evacuation over the beat (prescribed burns excluded), and no fire incident in the beat appears on the CHP board. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CAL FIRE active incidents + Watch Duty area view, checked 5:20–5:21 PM PT, Jan 1 (safety poll) · CHP CAD Traffic — Stockton center, read 5:27 PM PT, Jan 1</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

today_intro='<p><b>Friday in the foothills — New Year&#8217;s Day, at evening.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (675 published rows read this evening). No dated event in the beat stands in the database for today — the feed&#8217;s one entry dated Jan 1, Poor Red&#8217;s New Year&#8217;s Brunch in El Dorado, sits outside this paper&#8217;s beat — so the day closes quiet, and the year&#8217;s first events stand in The Week Ahead below, starting with Plymouth&#8217;s First Weekends pouring tomorrow.</p>\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",today_intro)

# Week Ahead: add Tapas Tuesday Jan 5
html=sub(r'<div class="item"><p><b>Tue Jan 5:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed\.</p>','<div class="item"><p><b>Tue Jan 5:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM — the Shenandoah Road winery&#8217;s Tuesday tapas pouring.</p>',html,label="week jan5")

# Tasting Room: add Tapas Tuesday after Fraser item
html=sub(r'(<div class="item"><p><b>First Weekends at Fraser Family Vineyards, Plymouth — Sat Jan 2–Sun Jan 3, 11:00 AM:</b> the Bell Road winery opens its first-weekend pouring for the year\. \(In The Week Ahead, above\.\)</p><p class="meta">Source: <a href="https://events\.fiddletowngazette\.com/">events database</a> published feed · Checked Jan 1</p></div>)',r'\1\n    <div class="item"><p><b>Tapas Tuesday at Krissie Vineyards, Plymouth — Tue Jan 5, 3:00 PM:</b> the Shenandoah Road winery&#8217;s Tuesday tapas pouring. (In The Week Ahead, above.)</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Jan 1</p></div>',html,label="tasting tapas")

wire='''
    <div class="item"><p><b>The wire is quiet at the evening check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar today. The evening&#8217;s standing news is the weather itself — the Flood Watch through late tonight — and SR-88&#8217;s closures in the high country, all covered above; tomorrow&#8217;s look-ahead is Plymouth&#8217;s First Weekends pouring, in The Week Ahead.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Jan 1</p></div>
  '''
html=replace_block(html,"community-wire",wire)

# Star Chart viewing note refresh
html=sub(r'<p><b>Viewing note \(honest\):</b> tonight brings <b>a chance of rain before 8 PM, then patchy fog, low near 36</b> \(NWS\) — clouds and fog are expected to hide the sky; no reliable viewing\. The chart shows what would be up; the sky will not show it\.</p>','<p><b>Viewing note (honest):</b> tonight brings <b>a slight chance of rain before 7 PM, then patchy fog and patchy frost, low near 34</b> (NWS, evening forecast) — clouds and fog are expected to hide the sky; no reliable viewing. The chart shows what would be up; the sky will not show it.</p>',html,label="star note")

# Sierra passes — fresh Caltrans reads 5:26 PM today
s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest.*?</p>','<p>The crest holds at evening where midday left it: <b>nine crossings are closed, nine carry chain control, one reads open, and two are marked check before you go</b>. Each crossing&#8217;s own status stands in its row below. The rows were refreshed from today&#8217;s 5:26 PM Caltrans reads of every California crossing route; rows whose source could not be freshly read carry their last known status with its read time stated. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
T="5:26 PM today"
rows={
"Donner Summit":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on I-80 from Nyack to the Nevada State line in both directions (Caltrans, {T}); tractor-semitrailer combinations remain closed out from Applegate to the Nevada State line for traction concerns, trucks are screened and must carry maximum chains, and permit loads are prohibited",
"Carson Pass":"<b>Closed</b> — SR-88&#8217;s closures stand this evening; the full SR-88 report is in the Safety Wire above (Caltrans, 5:26 PM today)",
}
for name,status in rows.items():
    pat=r'(<tr><td><b>'+re.escape(name)+r'</b>.*?<td>[^<]*</td><td>)(.*?)(</td></tr>)'
    blk,n=re.subn(pat, lambda m: m.group(1)+status+m.group(3), blk, count=1, flags=re.S)
    if n==0: raise SystemExit(f"pass row not found: {name}")
# bump all remaining midday read-time stamps in the passes block to the evening read
blk=blk.replace("Caltrans, 12:30 PM today","Caltrans, 5:26 PM today")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Fri Jan 1, 2027, 5:26 PM PT for this Evening Edition · CHP CAD Traffic — Stockton center, read 5:27 PM today (three incidents, none in the beat&#8217;s towns) · Nevada 511 could not be freshly read this evening — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

open(p,"w",encoding="utf-8").write(html)
print("evening build ok",len(html))
