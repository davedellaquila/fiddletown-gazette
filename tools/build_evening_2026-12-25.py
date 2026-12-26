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

html=sub(r'<meta name="fg-edition" content="2026-12-25-midday">','<meta name="fg-edition" content="2026-12-25-evening">',html,label="fg-edition")
html=sub(r'<header class="masthead fx-snow">','<header class="masthead fx-leaves">',html,label="fx class")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Evening Edition — published 5:30 PM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌨️ Chain control lifts across most of the crest by evening — only SR-88 over Carson Pass (R-2, Dew Drop to Picketts Jct) and US-395 over Conway Summit still carry a chain requirement; Christmas evening in the foothills mostly cloudy, low near 42, rain possible after 4 AM (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Christmas evening: the crest lets go — chain lines lift at Yuba, Brockway, Luther, Fredonyer and Morgan, SR-88 stays chained over Carson Pass, and the foothills settle into a mostly cloudy night with rain possible before dawn <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Christmas Day at evening, and the storm&#8217;s grip on the crest has loosened through the afternoon. Crossings that were chained at midday — Yuba, Brockway, Luther, Fredonyer, Morgan — read clear at the evening read. Two chain lines remain: the home crossing over Carson Pass, and Conway Summit on US-395. Down here, Christmas night is mostly cloudy and mild, with rain possible before dawn and a wet Saturday ahead.</p>
<ul class="lead-board">
<li><b>Roads —</b> Caltrans&#8217; 5:26 PM reports carry no restriction on SR-124, SR-104 or SR-26 in the beat, and SR-49&#8217;s northern stretch is clear again — but <b>SR-88 remains under chain control (R-2) from Dew Drop (Amador Co) to 5 mi west of Picketts Jct</b>, over Carson Pass.</li>
<li><b>Weather —</b> No alert stands for the Fiddletown point. Tonight mostly cloudy, low near 42 rising to about 48 overnight, a chance of rain after 4 AM, gusts to 29 mph. Saturday: rain, then showers and thunderstorms, high near 49, gusts to 36. On the crest, NWS Reno&#8217;s Winter Storm Warning for the Tahoe side runs through Saturday 10 PM with an Avalanche Watch alongside, and NWS Sacramento&#8217;s warning for the northern Sierra runs through Saturday 10 PM as well; the Sacramento west-slope warning carried at midday no longer stands in the active feed at the evening check.</li>
<li><b>CHP —</b> The Stockton board (updated 5:26 PM) lists just two incidents, including the board&#8217;s own <b>chain-control posting for SR-88 at Dew Drop</b> (Amador area, posted 5:52 AM). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Drytown or Volcano.</li>
<li><b>Chains —</b> Chain control now stands on <b>two crossings</b> — Carson Pass and Conway Summit — plus the open lower stretches of SR-4 and SR-108 below their winter closures. Yuba Pass, Brockway Summit, Luther Pass, Fredonyer Pass, Morgan Summit and Little Truckee Summit, all carrying chain lines earlier today, read clear of a chain requirement at the evening read.</li>
<li><b>Still ahead today —</b> From the events database below: Jackson&#8217;s Tunnel of Lights and Great Christmas Light Show and Sutter Creek&#8217;s Miracle on Main carry Christmas night, and Columbia&#8217;s Christmas Dinner at the City Hotel stands in Christmas in the Gold Country, below — that seasonal section&#8217;s last evening, as it retires with tomorrow&#8217;s Morning Edition.</li>
<li><b>Tonight —</b> The Moon is a waning gibbous, 95% lit, rising at 7:01 PM; Saturn rides high in the southwest early, but the night turns mostly cloudy — take the early gaps.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

safety='''
    <div class="item"><p><b>Winter Storm Warnings — still in force on the crest through Saturday 10 PM on the Tahoe and northern Sierra sides; no alert stands for the Fiddletown point, and the Sacramento west-slope warning carried at midday no longer stands in the active feed.</b> NWS Reno&#8217;s warning for the Greater Lake Tahoe Area (renewed <b>10:10 AM today</b>) runs through <b>Saturday Dec 26, 10:00 PM</b>, with an <b>Avalanche Watch</b> (issued 5:43 AM today) alongside it. NWS Sacramento&#8217;s warning for the northern Sierra — the Yuba-Sierra-Nevada-Placer Sierra and Lassen side (issued <b>12:08 PM today</b>) — likewise runs through <b>Saturday 10:00 PM</b>. At the evening check of the active NWS feed, <b>no watch, warning or advisory stands for the Fiddletown point itself</b>, and the west-slope warning the Midday Edition carried is no longer listed as active — the desk prints the feed as it stands tonight and does not carry the old warning forward on its own momentum. The foothill picture is a mostly cloudy Christmas night, low near 42, rain possible after 4 AM, and a wet Saturday. If the crest is in your night, go chained where the lines stand — at evening, that is Carson Pass and Conway Summit.</p><p class="meta">Source: National Weather Service — active alerts feed, checked 5:26 PM PT, Dec 25 (Reno Winter Storm Warning renewed 10:10 AM PT, Dec 25, through Sat Dec 26, 10:00 PM PT; Reno Avalanche Watch issued 5:43 AM PT, Dec 25; Sacramento Winter Storm Warning for the northern Sierra issued 12:08 PM PT, Dec 25, through Sat Dec 26, 10:00 PM PT) · NWS alerts for the Fiddletown point (grid STO 66,60), checked 5:26 PM PT, Dec 25 — no alert in effect for the point itself</p></div>
    <div class="item"><p><b>Roads — the crest lets go at evening: SR-88 stays chained over Carson Pass, and the chain lines at Yuba, Brockway, Luther, Fredonyer, Morgan and Little Truckee have lifted.</b> Caltrans&#8217; 5:26 PM reports: <b>SR-88</b> still requires chains on all vehicles except 4-wheel-drive vehicles with snow tires from <b>Dew Drop (Amador Co) to 5 mi west of Picketts Jct (Alpine Co)</b> — the R-2 requirement, over Carson Pass itself; the CHP board still carries its own chain-control posting for SR-88 at Dew Drop. <b>SR-49</b> reports no traffic restrictions in its northern area — Yuba Pass is clear — while a southern stretch far south of the beat, from the SR-41 junction to north of Oakhurst, carries chains; SR-49&#8217;s foothill stretch in the beat, and SR-124, SR-104 and SR-26, carry no restriction. <b>SR-44</b> and <b>SR-267</b> report no restrictions, so Fredonyer Pass and Brockway Summit are open; SR-36&#8217;s remaining chain lines are in Trinity County, clear of Morgan Summit; SR-89&#8217;s chain lines stand only from Markleeville to Woodfords and at Bliss State Park, clear of Luther Pass and Little Truckee Summit. <b>I-80</b> and <b>US-50</b> remain open over Donner and Echo. <b>US-395</b> still requires chains or snow tires over Conway Summit. SR-16&#8217;s dense-fog advisory stands on its northern stretch, west and north of the beat. The full 21-crossing table stands below: <b>seven crossings closed for the winter, two carrying chain control, nine fully open, Mount Rose open on its last fresh read, and two Nevada-side crossings marked check before you go</b>.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 5:26 PM PT, Dec 25 · CHP CAD Traffic — Stockton center, read 5:26 PM PT, Dec 25</p></div>
    <div class="item"><p><b>CHP board — two postings at the evening read; one is the SR-88 chain-control posting in the Amador area, and none stands in the beat&#8217;s towns.</b> The Stockton center&#8217;s board, updated <b>5:26:30 PM</b>, lists <b>two incidents</b>: the <b>chain-control posting on SR-88 at Dew Drop Bypass</b> (Amador area, 5:52 AM, at <a href="https://maps.apple.com/?ll=38.514220,-120.483054&amp;q=SR-88+%2F+Dew+Drop+Bypass">SR-88 / Dew Drop Bypass</a>) and a missing-elderly bulletin in the Sacramento area (3:39 PM), outside the beat. Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Drytown or Volcano, and nothing stands on SR-49, SR-124, SR-104 or SR-16 in the beat.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:26 PM PT, Dec 25 (board updated 5:26:30 PM, 2 incidents listed)</p></div>
    <div class="item"><p><b>Weather — no alert in effect for the Fiddletown point; a mostly cloudy Christmas night, low near 42, rain possible after 4 AM.</b> At the evening check (5:26 PM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b> — the crest warnings above cover the Sierra. <b>Tonight:</b> mostly cloudy, low near 42 rising to about 48 overnight, a chance of rain after 4 AM, east-southeast wind 2 to 15 mph gusting to 29. <b>Saturday:</b> rain, then showers and thunderstorms, high near 49, gusts to 36 — the wettest day of the holiday stretch. <b>Sunday:</b> patchy frost before 8 AM, then sunny, high near 56.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 5:26 PM PT, Dec 25</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the evening check.</b> No fire incident in the beat appears on the CHP board this evening. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 5:26 PM PT, Dec 25</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

# Today events intro (evening)
s0,e0=block_span(html,"today-events")
blk=html[s0:e0]
blk=sub(r'<p><b>Christmas Day in the foothills\.</b>.*?</p>','<p><b>Christmas Day in the foothills.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (546 published rows read this evening). Christmas Day is a quiet one on the calendar, as it should be: Saloon 1848 in Jackson has been pouring from noon, and what remains of the day is the evening run of the lights — Jackson&#8217;s Tunnel of Lights and Great Christmas Light Show, and Sutter Creek&#8217;s Miracle on Main, carrying Christmas night.</p>',blk,flags=re.S,label="today intro")
html=html[:s0]+blk+html[e0:]

# Week Ahead: starts tomorrow (Sat Dec 26), through Fri Jan 1
week='''
    <div class="item"><p><b>Sat Dec 26:</b> <b>Community Observatory Public Viewing Night</b>, Placerville, 7:30 PM · the season-long light displays run on.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 25</p></div>
    <div class="item"><p><b>Sun Dec 27:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 25</p></div>
    <div class="item"><p><b>Mon Dec 28:</b> no dated event in the beat stands in the database for the day yet — Jackson&#8217;s season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 25</p></div>
    <div class="item"><p><b>Tue Dec 29:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · the season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 25</p></div>
    <div class="item"><p><b>Wed Dec 30:</b> <b>Amador All Stars</b> at Feist Wines, Drytown, 5:00 PM · the season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 25</p></div>
    <div class="item"><p><b>Thu Dec 31:</b> <b>New Year&#8217;s Eve Dinner at Taste</b>, Plymouth · the season-long light displays close their season tonight.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 25</p></div>
    <div class="item"><p><b>Fri Jan 1:</b> no dated event in the beat stands in the database for New Year&#8217;s Day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 25</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the evening check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar this Christmas Day. The evening&#8217;s standing news is the loosening crest — chain lines lifted at Yuba, Brockway, Luther, Fredonyer and Morgan, SR-88 still chained over Carson Pass — and Christmas night itself, all covered above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 25</p></div>
  '''
html=replace_block(html,"community-wire",wire)

# Talk of the Table: Christmas Day Most Loved (desk's own five, honestly labeled — no favorites on record)
tot_item='<div class="item"><p><b>Most Loved at the Christmas Table — the desk&#8217;s own five.</b> No reader favorites for the Christmas round had reached the desk by this evening&#8217;s build, so — as the basket promised — here are the desk&#8217;s own five picks, labeled honestly as ours: <b>No. 27</b> (the first Christmas you remember clearly), <b>No. 30</b> (one kind thing, out loud, about the person to your left), <b>No. 1</b> (the childhood meal you&#8217;d bring back for one night), <b>No. 19</b> (oldest to youngest: one thing you know how to do that you want to pass on), and <b>No. 12</b> (one horse-sized duck, or twenty duck-sized horses — defend your answer). The basket retires with the Mon Dec 28 Morning Edition unless the season is extended.</p></div>\n  '
if '<div class="tot-drawbox">' not in html: raise SystemExit("tot drawbox not found")
html=html.replace('<div class="tot-drawbox">', tot_item+'<div class="tot-drawbox">',1)

# Star chart viewing note refresh
html=sub(r'Viewing note \(honest\):</b>.*?— take Saturn and the Moon in any early gap; after midnight the clouds and the rain chance close in\.',
 'Viewing note (honest):</b> Christmas night turns mostly cloudy, low near 42, with a chance of rain after 4 AM and gusts to 29 mph — take Saturn and the Moon in the early gaps; later, the clouds close in.',html,flags=re.S,label="star note")

# Almanac civic line update
html=sub(r'Ahead on the civic clock: the Winter Storm Warning over the Sierra runs through Sunday 10 AM, Saloon 1848 in Jackson pours from noon today, and New Year&#8217;s Eve falls Thursday, Dec 31\.',
 'Ahead on the civic clock: the crest Winter Storm Warnings run through Saturday 10 PM, Saloon 1848 in Jackson poured from noon today, and New Year&#8217;s Eve falls Thursday, Dec 31.',html,label="almanac civic")

# Passes
s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest reshuffles at midday.*?</p>','<p>The crest lets go at evening: <b>seven crossings are closed for the winter, two carry chain control, nine read fully open, Mount Rose stands open on its last fresh read, and two are marked check before you go</b>. <b>SR-88 over Carson Pass stays chained (R-2), from Dew Drop to 5 mi west of Picketts Jct</b> (Caltrans, 5:26 PM today), and <b>US-395 still requires chains or snow tires over Conway Summit</b>. The chain lines carried at midday on <b>SR-49 at Yuba Pass, SR-267 at Brockway Summit, SR-89 at Luther Pass and Little Truckee Summit, SR-44 at Fredonyer Pass and SR-36 at Morgan Summit have all lifted</b> — those routes report no chain requirement on the summit stretches at the evening read. <b>I-80 over Donner Summit, US-50 over Echo Summit and SR-70 at Beckwourth Pass remain open.</b> The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road, with chain control on the open lower stretches of SR-4 and SR-108 below their closures. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this evening. This evening table is refreshed from today&#8217;s 5:26 PM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")

def row(blk, name, new_status_cell):
    pat=r'(<tr><td><b>'+re.escape(name)+r'</b>.*?<td>[^<]*</td><td>)(.*?)(</td></tr>)'
    new,n=re.subn(pat, lambda m: m.group(1)+new_status_cell+m.group(3), blk, count=1, flags=re.S)
    if n==0: raise SystemExit(f"row not found {name}")
    return new

T="5:26 PM today"
blk=row(blk,"Morgan Summit",f"<b>Open</b> — SR-36 reports no chain requirement on the Mineral stretch at the evening read; its remaining chain lines are in Trinity County, clear of the summit (Caltrans, {T}); the midday chains-or-snow-tires line on the climb to the summit has lifted")
blk=row(blk,"Fredonyer Pass",f"<b>Open</b> — SR-44 reports no traffic restrictions at the evening read (Caltrans, {T}); the midday chains-or-snow-tires line from Shingletown to Viola has lifted")
blk=row(blk,"Beckwourth Pass",f"<b>Open</b> — SR-70 reports no traffic restrictions at the evening read (Caltrans, {T})")
blk=row(blk,"Yuba Pass",f"<b>Open</b> — SR-49 reports no traffic restrictions in its northern area at the evening read (Caltrans, {T}); the midday R-2 line from Bassetts to Yuba Pass Summit has lifted. (A southern SR-49 stretch far south of the beat, from the SR-41 junction to north of Oakhurst, carries chains tonight — not this pass.) SR-49&#8217;s foothill stretch in the beat remains clear")
blk=row(blk,"Little Truckee Summit",f"<b>Open</b> — SR-89 reports no chain requirement on the Truckee-to-Sierraville stretch over the summit at the evening read (Caltrans, {T}); SR-89&#8217;s remaining chain lines stand at Bliss State Park, on the Tahoe west shore, and from Markleeville to Woodfords")
blk=row(blk,"Donner Summit",f"<b>Open</b> — I-80 carries no chain requirement at the evening read (Caltrans, {T}); all westbound trucks still stop at the brake check 0.5 mi west of Nyack")
blk=row(blk,"Brockway Summit",f"<b>Open</b> — SR-267 reports no traffic restrictions at the evening read (Caltrans, {T}); the midday R-2 line from Kings Beach to the I-80 junction has lifted")
blk=row(blk,"Echo Summit",f"<b>Open</b> — US-50 reports no traffic restrictions at the evening read (Caltrans, {T})")
blk=row(blk,"Luther Pass",f"<b>Open</b> — SR-89 reports no chain requirement on the Picketts Jct stretch over the pass at the evening read (Caltrans, {T}); the midday R-2 line has lifted. SR-89&#8217;s remaining chain lines stand from Markleeville to Woodfords and at Bliss State Park")
blk=row(blk,"Carson Pass",f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-88 from Dew Drop (Amador Co) to 5 mi west of Picketts Jct (Alpine Co) (Caltrans, {T}); the CHP board still carries its own chain-control posting for SR-88 at Dew Drop Bypass (posted 5:52 AM today)")
blk=row(blk,"Ebbetts Pass",f"<b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction (Caltrans, {T}); chain control on the open stretch below — chains required except 4-wheel-drive with snow tires from Blue Lake Springs, in Arnold, to the Mt Reba Turnoff (Caltrans, {T})")
blk=row(blk,"Pacific Grade Summit",f"<b>Closed</b> — for the winter, same SR-4 closure (Caltrans, {T})")
blk=row(blk,"Devil&#8217;s Gate Pass",f"<b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 (Caltrans, {T}); below the closure, chains are required except 4-wheel-drive with snow tires from Pinecrest to 7.2 mi east of Strawberry, and on the Mono side chains or snow tires are required from 3.8 mi west of the US-395 junction to the junction itself (Caltrans, {T})")
blk=row(blk,"Sonora Pass",f"<b>Closed</b> — for the winter, same SR-108 closure (Caltrans, {T})")
blk=row(blk,"Conway Summit",f"<b>Chain control</b> — chains or snow tires are required on US-395 from 8 mi north of Lee Vining to 26 mi north of Conway Summit, the stretch over the summit (Caltrans, {T})")
blk=row(blk,"Tioga Pass",f"<b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, {T})")
blk=blk.replace('no fresher county read at midday','no fresher county read this evening')
blk=blk.replace('no fresh NDOT read could be obtained this morning, Fri Dec 25','no fresh NDOT read could be obtained this evening, Fri Dec 25')
blk=blk.replace('no fresh NDOT read could be obtained this morning','no fresh NDOT read could be obtained this evening')
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Fri Dec 25, 2026, 12:30–12:31 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Fri Dec 25, 2026, 5:26 PM PT for this Evening Edition · CHP CAD Traffic — Stockton center, read 5:26 PM today (two incidents, including the SR-88 chain-control posting at Dew Drop) · Nevada 511 could not be freshly read this evening — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

open(p,"w",encoding="utf-8").write(html)
print("evening build ok",len(html))
