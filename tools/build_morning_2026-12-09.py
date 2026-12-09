#!/usr/bin/env python3
import re, json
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

html=sub(r'<meta name="fg-edition" content="2026-12-08-evening">','<meta name="fg-edition" content="2026-12-09-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Wednesday, December 9, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ☀️ Sunny today, high near 59°; mostly clear tonight, low 43°; SR-88 over Carson Pass OPEN, no restrictions in effect; no chain control anywhere on the crest; SR-124 &amp; SR-104 clear in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> A sunny Wednesday with the crest unchained and last night&#8217;s brush fire off the board — All Stars in Drytown, a wine dinner in Plymouth, and Victorian Christmas up the road <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The clear pattern holds another day, and the one live wire of last night has gone quiet. The brush fire the CHP logged at <b>Highway 16 and Forest Home Road</b> at 8:15 PM Tuesday no longer stands on the Stockton board — the morning read (6:03 AM) holds <b>one incident in all, none in the beat</b>, a no-injury collision on SR-99 in Stockton. Caltrans&#8217; 6:02 AM reports carry <b>no restrictions in effect on SR-88</b> — yesterday&#8217;s maintenance windows have run their hours — and <b>no chain control anywhere on the crest</b>: Carson Pass, I-80 and US-50 stand open and unchained, and the winter closures (SR-4, SR-108, SR-120, Monitor Pass) are the only closed crossings. One foothill note: <b>SR-49 carries one-way controlled traffic at night in Mokelumne Hill</b> (7:00 PM–6:00 AM, through Friday morning) for construction. The National Weather Service calls for <b>sunny skies, high near 59</b>, and <b>mostly clear tonight, low near 43</b> — <b>no NWS alert is in effect</b> for the Fiddletown point, and the snow level sits around 7,700 feet, where snow would fall if any were falling. Today&#8217;s calendar is an evening one: <b>Amador All Stars</b> at Feist Wines in Drytown and the <b>Di Arie wine dinner</b> at Taste in Plymouth at 6:00 PM, with Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> burning on, and <b>Nevada City&#8217;s Victorian Christmas</b> lighting its gas-lit streets tonight in the wider ring. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

# Safety banner: brush fire cleared from the board -> empty the banner
s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;Move and the way will open.&#8221;</p>
      <p>For a Wednesday whose appointments all sit in the evening: the saying is a nudge against waiting for the day to arrange itself. Step toward Drytown, toward Plymouth, toward the lights — the way has a habit of opening for the ones already moving.</p>
      <p class="meta">— Zen proverb · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Roads — no chain control anywhere on the crest; SR-88 over Carson Pass stands open with no restrictions in effect.</b> Caltrans&#8217; morning reports (6:02 AM) carry yesterday&#8217;s SR-88 maintenance listings (2.2 mi east of Kirkwood and at the Nevada State Line, 7:00 AM–4:00 PM Tue Dec 8) as the day&#8217;s record — those windows have run their hours and nothing new stands in their place. <b>I-80</b> and <b>US-50</b> read open with no chain control (I-80 keeps its standing westbound truck brake check west of Nyack and a dense-fog advisory at the Bay Bridge). <b>Monitor Pass stays closed for the winter</b>, as do SR-4, SR-108 and SR-120; SR-4&#8217;s open lower stretch still requires chains below its closure. In the beat, <b>SR-124 and SR-104 carry no restrictions</b>, and SR-26&#8217;s one-way controlled traffic stands far west near SR-99 (nights through Dec 11). One foothill note: <b>SR-49 — one-way controlled traffic from the SR-26 junction to Main Street in Mokelumne Hill, 7:00 PM to 6:00 AM each night Tuesday through Friday (through Dec 11)</b>, for construction — plan the evening run home accordingly. The full 21-crossing table stands below.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-36, SR-44, SR-70, SR-267, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 6:02 AM PT, Dec 9 · CHP CAD Traffic — Stockton center, read 6:03 AM PT, Dec 9</p></div>
    <div class="item"><p><b>Weather — no alert in effect; sunny today, mostly clear tonight.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> sunny, high near 59. <b>Tonight:</b> mostly clear, low near 43. <b>Thursday:</b> sunny, high near 61 — then the week&#8217;s first change edges in: a slight chance of light rain late Thursday night into Friday morning, with patchy fog, before a cooler, frosty weekend. The snow level sits around 7,700 feet today — where snow would fall, if any were falling.</p><p class="meta">Source: National Weather Service Sacramento — alerts, forecast &amp; grid data for the Fiddletown point, checked 6:00 AM PT, Dec 9</p></div>
    <div class="item"><p><b>CHP board — one incident at the morning read; none stands in the beat, and last night&#8217;s brush fire has cleared the board.</b> The Stockton center&#8217;s board, updated <b>6:03 AM</b>, holds <b>one incident</b>: a no-injury collision on southbound SR-99 at the Hammer Lane off-ramp in Stockton (5:28 AM). The <b>brush fire at Highway 16 / Forest Home Road</b> (logged 8:15 PM Tuesday, incident 0327, transferred to CAL FIRE Camino) <b>no longer appears on the live board or among the morning&#8217;s filed incidents</b> — the desk reads that as cleared from the board; no size, closure, or evacuation was ever reported with it. Two filed overnight items stand outside the beat: animal hazards on SR-26 in the San Andreas area (11:53 and 11:59 PM). No chain-control posting stands on the board this morning.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:03 AM PT, Dec 9 (board updated 6:03:43 AM)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning, and last night&#8217;s Highway 16 brush fire has cleared the board (see above). Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:03 AM PT, Dec 9</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('/tmp/events_all.json')) if e.get('slug')}
def esc(t):
    return (t or '').replace('&','&amp;').replace('’','&#8217;').replace('‘','&#8216;').replace('“','&#8220;').replace('”','&#8221;').replace('–','&#8211;')
def fmt_time(t):
    if not t: return "All day"
    h=int(t[:2]); m=t[3:5]; ap="AM" if h<12 else "PM"; h12=h%12 or 12
    return f"{h12}:{m} {ap}"
def card(e):
    slug=e.get('slug'); name=esc(e['name']); venue=esc(e['location']); host=esc(e.get('host_org') or 'host not named in the record')
    desc=esc((e.get('short_description') or e.get('description') or '').strip())
    if len(desc)>260: desc=desc[:257].rsplit(' ',1)[0]+'…'
    time=fmt_time(e.get('start_time'))
    mq=venue.replace(' ','+').replace(',','%2C').replace('&','%26')
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 9 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A Wednesday that saves its appointments for the evening.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (498 published rows read this morning). The <b>Di Arie wine dinner</b> at Taste in Plymouth pours at 6:00 PM and <b>Amador All Stars</b> takes the room at Feist Wines in Drytown; Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b>, both lit through Dec 31, stand below as the day&#8217;s season cards. Up the road in the wider ring, <b>Nevada City&#8217;s Victorian Christmas</b> lights its streets tonight (see Christmas in the Gold Country, below). Tomorrow&#8217;s look-ahead: a quiet Thursday in the beat — the season&#8217;s light displays carry the day, and the calendar builds toward a full Friday.</p>\n'
cards=today_intro
for slug in ["taste-di-arie-wine-dinner-2026","amador-all-stars-2026-12-09","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Thu Dec 10:</b> no timed events in the beat stand in the events database for Thursday — the season&#8217;s light displays carry the day, and the calendar builds toward Friday.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 9</p></div>
    <div class="item"><p><b>Fri Dec 11:</b> <b>La Mesa &#8220;Big Brain&#8221; Trivia Night</b>, Sutter Creek, 5:00 PM · <b>Pizza Festa with the ACUSD High School Band</b> at Domenico Winery, Ione, 5:00 PM · <b>Gill Landry with Kiki Cavazos</b> at Feist Wines, Drytown · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM · <b>Winterdance — a Celtic Christmas</b>, Sutter Creek Theatre, 8:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 9</p></div>
    <div class="item"><p><b>Sat Dec 12:</b> <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Christmas at the Castle</b>, Preston Castle, Ione, 10:00 AM · <b>Vino Noceto Holiday Market</b>, Plymouth, 11:00 AM · <b>Di Arie Holiday Party</b>, Mt Aukum, 11:00 AM · <b>Drytown Cellars Annual Holiday Open House</b>, Drytown, 11:00 AM · <b>Carols &amp; Cookies</b> at the Fiddletown Community Center, 1:00 PM (see the Center&#8217;s own section below) · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>Sutter Creek Parade of Lights</b>, 6:00 PM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM · <b>Laura Benitez</b> at Feist Wines, Drytown.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 9</p></div>
    <div class="item"><p><b>Sun Dec 13:</b> <b>Scott Harvey Blend Experience</b>, Plymouth, 11:00 AM · <b>Plein Air Vineyards Holiday Lunch</b> at Taste, Plymouth, 12:30 PM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>On The Farce Day of Christmas — Sunday Matinee</b>, Volcano, 2:00 PM · the <b>Geminid Meteor Shower Night</b> at the Community Observatory, Placerville, from 10:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 9</p></div>
    <div class="item"><p><b>Mon Dec 14:</b> no timed events in the beat stand in the events database for Monday — the light displays run on, and the Geminids&#8217; peak night (Dec 13–14) closes the week&#8217;s sky.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 9</p></div>
    <div class="item"><p><b>Tue Dec 15:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 9</p></div>
    <div class="item"><p><b>Wed Dec 16:</b> <b>Amador All Stars</b> at Feist Wines, Drytown.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 9</p></div>
  '''
html=replace_block(html,"week-events",week)

# DAILY QUESTION CLOSED (Dave's ruling, Tue Dec 8, 2026): remove style + dq-intro (with box) + script entire
def remove_element(html, pattern_start, tag):
    m=re.search(pattern_start, html)
    if not m: raise SystemExit(f"element not found: {pattern_start}")
    start=m.start(); depth=0
    pat=re.compile(r'</?%s\b[^>]*>'%tag)
    for mm in pat.finditer(html, start):
        if mm.group(0).startswith('</'):
            depth-=1
            if depth==0: return html[:start]+html[mm.end():]
        elif not mm.group(0).endswith('/>'): depth+=1
    raise SystemExit("unbalanced element")
html=remove_element(html, r'<style id="daily-q-style">', "style")
html=remove_element(html, r'<div class="card" id="dq-intro">', "div")
html=remove_element(html, r'<script id="daily-q-script">', "script")
assert 'id="daily-q"' not in html and 'id="dq-intro"' not in html, "daily question remnants remain"

html=sub(r'(carols-and-cookies-2026">events database</a> published feed · Checked Dec 8)','carols-and-cookies-2026">events database</a> published feed · Checked Dec 9',html,label="cc checked date")

s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Wed Dec 9 — a quiet Wednesday on the circuit.</b> No meets stand today — the standing meets are Saturday affairs. The next meet morning is <b>Sat Dec 12</b> (Folsom / El Dorado Hills at El Dorado Hills Town Center, and Placerville), with <b>Amador Cars &amp; Coffee</b> back at Raley&#8217;s in Jackson on <b>Sat Dec 19</b>. No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

history='''
    <div class="hist-hl"><p>⭐ <b>The Mother of All Demos — 1968: computing&#8217;s future, shown live in San Francisco.</b> The desk dug the record back to 1848, as it does every morning, and reports honestly: no in-beat item for December 9 stands in the local record it could verify. The day&#8217;s gold panel goes to California instead: on <b>December 9, 1968</b>, Douglas Engelbart of the Stanford Research Institute sat down in San Francisco and, in one sitting, demonstrated the computer mouse, hypertext, video conferencing, and real-time collaborative editing — a sketch, drawn live, of the personal-computing age the foothills now live in. They called it the Mother of All Demos, and the name has held.</p></div>
    <p><b>1979 — Smallpox, finished (Dec 9)</b> — a World Health Organization commission certifies the global eradication of smallpox — the first human disease driven to extinction.</p>
    <p><b>1965 — A Charlie Brown Christmas (Dec 9)</b> — the first Peanuts television special debuts on CBS; the little tree and the Linus speech become a season&#8217;s fixture.</p>
    <p><b>1948 — The Genocide Convention (Dec 9)</b> — the United Nations General Assembly adopts the Convention on the Prevention and Punishment of the Crime of Genocide, giving the crime its legal definition.</p>
    <p class="meta" style="margin-top:8px">Sources: Wikipedia / on-this-day timelines (Dec 9) · WHO (smallpox certification, Dec 9, 1979) · Checked Dec 9, 2026 · Staged in history/2026-12-09.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 8</h2>','<h2>📜 This Day in History — Dec 9</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 24 · Wed Dec 9, 2026</p>
    <h3 style="margin:4px 0 6px">Jewels of the High Country — E Clampus Vitus marker</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Fred Leighton first entered this emigrant wilderness basin in 1895 to tend cattle with his uncle Alvah Shaw. Thanks to his vision to build check dams, first one in 1920, on the stream flows in the area. The water was reserved for fish propagation and to pool for wildlife during drought periods. Fred Leighton and others built a total of 18 check dams before the &#8220;1964 Wilderness Act&#8221;. Yellow Hammer (1920), Red Can, Leighton Big Emigrant, Lower Buck, Emigrant Meadow, Bigelow, Bear, Y Meadow, Horse Meadow, Huckleberry, Snow, Copper Meadow, Whiteside Meadow, Little Emigrant, High Emigrant. Erected 2001 by E Clampus Vitus, Matuca Chapter No. 1849.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.311,-119.7459&amp;q=Jewels+of+the+High+Country">On Kennedy Meadows Road — the marker stands at the Kennedy Meadows Resort, at the end of Kennedy Meadows Road</a>, in the high country above Sonora Pass.</p>
    <p>High in the Emigrant Wilderness, the meadows the plaque names — Yellow Hammer, Huckleberry, Snow, Copper Meadow and their kin — are the &#8220;jewels&#8221; of the title, strung along the headwaters where Fred Leighton ran cattle from 1895 and, from 1920, built check dams to hold water back for fish and wildlife through the dry months. Eighteen dams went in before the Wilderness Act of 1964 closed the era. The marker was erected in 2001 by E Clampus Vitus, Matuca Chapter No. 1849. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/jewels-of-the-high-country.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=49886">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-09.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the south at 8 PM, the hair-thin crescent Moon setting just after sunset, Jupiter rising about 10 PM"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the south at 8 PM, up all evening. The Moon is a hair-thin waxing crescent, a day past new, and it sets at 5:03 PM, just after sunset — the evening sky is effectively moonless.</p>
    <p>🌒 <b>Moon:</b> waxing crescent — about 1% lit. It rose at 8:05 AM today and sets at 5:03 PM today; look west at dusk and you may catch the thinnest sliver before it goes.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night. Jupiter rises about 10:00 PM and is brilliant before dawn. Venus is a pre-dawn object only. Mercury is not an evening target tonight.</p>
    <p><b>Notable — the Geminids are building:</b> the year&#8217;s most reliable meteor shower peaks the night of Dec 13–14, and under a moonless sky like tonight&#8217;s, early Geminids are a real possibility late.</p>
    <p><b>Viewing note (honest):</b> tonight runs <b>mostly clear, low near 43</b> — another fine viewing night: Saturn clear in the south all evening, and the late, moonless Geminid watch has a fair chance under these skies.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 9, 2026 · Staged in sky/2026-12-09.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:09 AM · Sunset 4:42 PM — a 9-hour-33-minute day, near the shortest of the year.</p>
    <p>Moon: waxing crescent — about 1% lit, a day past new. It rose at 8:05 AM today and sets at 5:03 PM today, just after sunset.</p>
    <p>📅 A sunny Wednesday in the foothills. Today, Wed Dec 9, the foothills run on PST (standard time) until March. Ahead on the civic clock: the Di Arie wine dinner at Taste in Plymouth tonight, Carols &amp; Cookies at the Fiddletown Community Center on Sat Dec 12, and the Geminid meteor shower peaks the night of Dec 13–14.</p>
    <p>Day 343 of 2026 · 22 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/bonobo/416281071">Bonobo</a> — <a href="https://music.apple.com/us/album/migration/1169245868"><i>Migration</i></a> (2017)</b></p>
    <p>A Wednesday record from Dave&#8217;s flow-jazz shelf — Bonobo&#8217;s Simon Green weaving field recordings and global samples into one unhurried ride, with &#8220;Kerala,&#8221; &#8220;Break Apart&#8221; with Rhye and &#8220;Outlier.&#8221; Contemplative and colourful, made for deep listening; the Quests will float the detail while the sub carries the pulse underneath.</p>
    <p class="meta">Music Buddy's pick for Wednesday, December 9, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    <p class="meta" style="margin-top:8px">Every pick so far stands in <a href="album-archive.html">The Album of the Day Archive</a>.</p>
  '''
html=replace_block(html,"album-of-the-day",album)

# Sierra Passes — standard refresh from this morning's Caltrans reads (full-read week expired Sun Dec 6)
s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest holds its shape into the night:.*?</p>','<p>The crest holds its shape into Wednesday: <b>eleven crossings read fully open, none carries chain control, seven are closed for the winter, and three are marked check before you go</b>. <b>SR-88 over Carson Pass stands open with no restrictions in effect</b> (Caltrans, 6:02 AM today) — yesterday&#8217;s one-way maintenance windows east of Kirkwood and at the Nevada State Line have run their hours. I-80 and US-50 stand open and unchained, and SR-89 over Luther Pass reads open. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road, and SR-4&#8217;s open lower stretch still carries chain control below its closure. This morning&#8217;s table is refreshed from today&#8217;s Caltrans reads of every California crossing route (6:02 AM); the three Nevada-side rows carry their last known status with its read time stated, as they did last night. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
blk=blk.replace('(Caltrans, 5:26 PM today)','(Caltrans, 6:02 AM today)')
blk=blk.replace('SR-89&#8217;s evening reports carry no restriction north of Truckee','SR-89&#8217;s morning reports carry no restriction north of Truckee')
blk=blk.replace('no fresher county read this evening','no fresher county read this morning')
blk=blk.replace('NDOT could not be freshly read this evening, Tue Dec 8','NDOT could not be freshly read this morning, Wed Dec 9')
blk=blk.replace('on the California side this evening, US-50 carries no chain control','on the California side this morning, US-50 carries no chain control')
blk=blk.replace('<b>Open</b> — the pass itself carries no restriction; SR-88&#8217;s one-way controlled traffic at two maintenance points today (Tue Dec 8) ran 7:00 AM to 4:00 PM — 2.2 mi east of Kirkwood and at the Nevada State Line — and those windows have closed (Caltrans&#8217; evening report still carries the day&#8217;s listings)','<b>Open</b> — no restriction in effect; SR-88&#8217;s one-way controlled traffic at two maintenance points yesterday (Tue Dec 8) ran 7:00 AM to 4:00 PM — 2.2 mi east of Kirkwood and at the Nevada State Line — and those windows have closed (Caltrans&#8217; morning report still carries yesterday&#8217;s listings)')
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Wed Dec 9, 2026, 6:02 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:03 AM today (one incident, none in the beat, no chain-control posting for the Amador patch) · NDOT could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source line")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> Why did the Christmas tree go to the barber\? …It needed a trim\.</p>','<p><b>Today’s joke:</b> What do you call a snowman with a six-pack? …An abdominal snowman.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What can fill a room but takes up no space\? — Answer: Light\.</b></p>','<p><b>Yesterday&#8217;s riddle: What is full of holes but still holds water? — Answer: A sponge.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What is full of holes but still holds water\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> The more of me you take, the more you leave behind. What am I?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
