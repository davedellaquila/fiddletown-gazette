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

html=sub(r'<meta name="fg-edition" content="2026-12-09-evening">','<meta name="fg-edition" content="2026-12-10-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Thursday, December 10, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ☀️ Sunny today, high near 59°; partly cloudy tonight, low 42°, patchy fog late; SR-88 over Carson Pass OPEN, no restrictions; no chain control on any open crossing; SR-124 &amp; SR-104 clear in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> A quiet board and a sunny Thursday — two public boards sit today, and tonight the wine pours in Plymouth while the music plays in Drytown <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The foothills wake to a clean sheet. The CHP Stockton board at the morning read (6:01 AM) holds <b>four incidents, none in the beat</b> — the nearest are collisions in the Tracy and Stockton areas — and Caltrans&#8217; 6:02 AM reports carry <b>no restrictions on SR-88 over Carson Pass</b> and <b>no chain control on any open crossing</b>; the one chain requirement on the crest stands on SR-4&#8217;s open lower stretch, below its winter closure. In the beat, <b>SR-49, SR-124, SR-104 and SR-26 carry no daytime restrictions</b> — with the standing night note: <b>SR-49 runs one-way controlled traffic from the SR-26 junction to Main Street in Mokelumne Hill, 7:00 PM to 6:00 AM, through Friday morning</b>. The National Weather Service calls for <b>sunny skies, high near 59</b>, and <b>partly cloudy tonight, low near 42, with patchy fog after 5 AM</b> — <b>no NWS alert is in effect</b> for the Fiddletown point, and the snow level sits around 7,200 feet, where snow would fall if any were falling. A cooler turn follows: patchy fog Friday morning, then areas of frost Friday night into the weekend. Today is a civic day: the <b>Amador Water Agency Board</b> sits at 9:00 AM in Sutter Creek and the <b>Plymouth City Council</b> at 6:30 PM (see the Community Wire). Tonight&#8217;s appointments both pour and play at 6:00 PM: <b>Open Mic — Second Thursdays</b> at Feist Wines in Drytown and <b>Thursdays @ The Bar</b> at Scott Harvey Wines in Plymouth, with Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> burning on. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;Let go, or be dragged.&#8221;</p>
      <p>For a Thursday with a clean board and a full civic calendar: the saying is plain counsel about the grip. Hold the day&#8217;s plans loosely — the boards will sit, the wine will pour, the music will play — and let the rest go before it drags.</p>
      <p class="meta">— Zen proverb · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Roads — no chain control on any open crossing; SR-88 over Carson Pass stands open with no restrictions reported.</b> Caltrans&#8217; morning reports (6:02 AM) read clean across the crest: <b>I-80</b> over Donner and <b>US-50</b> over Echo Summit stand open and unchained (I-80 keeps its standing westbound truck brake check west of Nyack, with dense-fog advisories far west at the Bay Bridge, in Solano County and at the Yolo Causeway), and SR-89&#8217;s northern stretches, SR-267, SR-44, SR-36, SR-70 and US-395 report no Sierra restriction. The crest&#8217;s one chain requirement stands where it stood: <b>SR-4 — chains required on all vehicles except four-wheel-drive with snow tires, from Cottage Springs to the Mt Reba Turnoff</b>, on the open stretch below the Ebbetts Pass winter closure. <b>The winter closures hold</b> on SR-4, SR-108, SR-120 and Monitor Pass. In the beat, <b>SR-124 and SR-104 carry no restrictions</b>, <b>SR-49 runs one-way controlled traffic from the SR-26 junction to Main Street in Mokelumne Hill, 7:00 PM to 6:00 AM each night through Friday Dec 11</b>, for construction, and SR-26&#8217;s one-way controlled traffic stands far west near SR-99 at night. The full 21-crossing table stands below.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-36, SR-44, SR-70, SR-267, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 6:02 AM PT, Dec 10 · CHP CAD Traffic — Stockton center, read 6:01 AM PT, Dec 10</p></div>
    <div class="item"><p><b>Weather — no alert in effect; sunny today, patchy fog late tonight, frost ahead.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> sunny, high near 59. <b>Tonight:</b> partly cloudy, low near 42, with patchy fog after 5 AM. <b>Friday:</b> patchy fog early, then mostly sunny, high near 51 — and the week turns colder behind it: areas of frost Friday night (low near 35) and a sunny, frosty Saturday (high near 49). The snow level sits around 7,200 feet today — where snow would fall, if any were falling.</p><p class="meta">Source: National Weather Service Sacramento — alerts, forecast &amp; grid data for the Fiddletown point, checked 6:00 AM PT, Dec 10</p></div>
    <div class="item"><p><b>CHP board — four incidents at the morning read; none stands in the beat.</b> The Stockton center&#8217;s board, updated <b>6:01 AM</b>, holds <b>four incidents</b>, all in the Tracy and Stockton areas: a no-injury collision involving a semi on westbound I-580 at the Corral Hollow Road on-ramp (5:46 AM), a collision of unknown injury on Thornton Road at Kile Road in Stockton (5:45 AM), a no-injury two-vehicle collision on Grant Line Road at 11th Street in Tracy (5:26 AM), and a no-injury collision on northbound I-5 at the SR-120 connector (5:21 AM). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Drytown, Ione or Volcano, and no chain-control posting stands on the board this morning.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:01 AM PT, Dec 10 (board updated 6:01:40 AM)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:01 AM PT, Dec 10</p></div>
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 10 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A Thursday that saves its appointments for the evening — and both of them are at six.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (511 published rows read this morning). <b>Open Mic — Second Thursdays</b> takes the room at Feist Wines in Drytown and <b>Thursdays @ The Bar</b> pours at Scott Harvey Wines in Plymouth; Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b>, both lit through Dec 31, stand below as the day&#8217;s season cards. Tomorrow&#8217;s look-ahead: a full Friday — trivia in Sutter Creek, Pizza Festa in Ione, Gill Landry in Drytown, and two stages lit in Jackson and Volcano (see The Week Ahead).</p>\n'
cards=today_intro
for slug in ["open-mic-second-thursdays-feist-2026-12-10","thursdays-at-the-bar-scott-harvey-2026-12-10","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Fri Dec 11:</b> <b>La Mesa &#8220;Big Brain&#8221; Trivia Night</b>, Sutter Creek, 5:00 PM · <b>Pizza Festa with the ACUSD High School Band</b> at Domenico Winery, Ione, 5:00 PM · <b>Gill Landry with Kiki Cavazos</b> at Feist Wines, Drytown · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM · <b>Winterdance — a Celtic Christmas</b>, Sutter Creek Theatre, 8:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 10</p></div>
    <div class="item"><p><b>Sat Dec 12:</b> <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Christmas at the Castle</b>, Preston Castle, Ione, 10:00 AM · <b>Vino Noceto Holiday Market</b>, Plymouth, 11:00 AM · <b>Di Arie Holiday Party</b>, Mt Aukum, 11:00 AM · <b>Drytown Cellars Annual Holiday Open House</b>, Drytown, 11:00 AM · <b>Carols &amp; Cookies</b> at the Fiddletown Community Center, 1:00 PM (see the Center&#8217;s own section below) · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>Sutter Creek Parade of Lights</b>, 6:00 PM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM · <b>Mark Mackay: Rockin&#8217; Country Christmas</b>, Sutter Creek Theatre, 8:00 PM · <b>Laura Benitez</b> at Feist Wines, Drytown.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 10</p></div>
    <div class="item"><p><b>Sun Dec 13:</b> <b>Scott Harvey Blend Experience</b>, Plymouth, 11:00 AM · <b>Plein Air Vineyards Holiday Lunch</b> at Taste, Plymouth, 12:30 PM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>On The Farce Day of Christmas — Sunday Matinee</b>, Volcano, 2:00 PM · the <b>Geminid Meteor Shower Night</b> at the Community Observatory, Placerville, from 10:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 10</p></div>
    <div class="item"><p><b>Mon Dec 14:</b> no timed events in the beat stand in the events database for Monday — the light displays run on, and the Geminids&#8217; peak night (Dec 13–14) closes the week&#8217;s sky.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 10</p></div>
    <div class="item"><p><b>Tue Dec 15:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · <b>The Deltaz</b> at Feist Wines, Drytown, 7:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 10</p></div>
    <div class="item"><p><b>Wed Dec 16:</b> <b>Amador All Stars</b> at Feist Wines, Drytown.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 10</p></div>
    <div class="item"><p><b>Thu Dec 17:</b> <b>Tamale Class with Chef Erik</b> at the Volcano Union Inn + Pub, Volcano, 4:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 10</p></div>
  '''
html=replace_block(html,"week-events",week)

html=sub(r'(carols-and-cookies-2026">events database</a> published feed · Checked Dec 9)','carols-and-cookies-2026">events database</a> published feed · Checked Dec 10',html,label="cc checked date")

s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Thu Dec 10 — a quiet Thursday on the circuit.</b> No meets stand today — the standing meets are Saturday affairs. The next meet morning is <b>Sat Dec 12</b> (Folsom / El Dorado Hills at El Dorado Hills Town Center, and Placerville), with <b>Amador Cars &amp; Coffee</b> back at Raley&#8217;s in Jackson on <b>Sat Dec 19</b>. No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

history='''
    <div class="hist-hl"><p>⭐ <b>Sutter Creek, 1867: a killing in the county chronology.</b> The desk dug the record back to 1848, as it does every morning, and today the local well is not dry — though what it holds is grim, and the paper tells it straight. The chronology of Mason&#8217;s <i>History of Amador County</i> (1881) records under <b>December 10, 1867</b> that Mrs. Foster, a widow at Sutter Creek, was killed by a man called &#8220;Eureka John,&#8221; by a blow from his fist. The county history gives the entry one line and no more — no trial, no aftermath stands in the chronology — and the desk prints it as the record carries it: a reminder that the Mother Lode&#8217;s December days were not all lamplight and carols.</p></div>
    <p><b>1849 — Chinese residents meet in San Francisco (Dec 10)</b> — some 300 Chinese residents gather at the Canton Restaurant, the first recorded meeting of its kind in California, reported in the <i>Alta California</i> that day. Chinese miners soon formed a large part of Fiddletown&#8217;s own population and built its Chinese section and the Chew Kee store.</p>
    <p><b>1948 — The Universal Declaration of Human Rights (Dec 10)</b> — the United Nations General Assembly adopts the Declaration in Paris; December 10 is kept as Human Rights Day.</p>
    <p><b>1901 — The first Nobel Prizes (Dec 10)</b> — the first Nobel Prize ceremony is held in Stockholm, on the fifth anniversary of Alfred Nobel&#8217;s death; the prizes are still presented on this date.</p>
    <p class="meta" style="margin-top:8px">Sources: Mason, <i>History of Amador County</i> (1881), chronology · Virtual Museum of San Francisco, Gold Rush Chronology · Wikipedia / on-this-day timelines (Dec 10) · Checked Dec 10, 2026 · Staged in history/2026-12-10.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 9</h2>','<h2>📜 This Day in History — Dec 10</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 25 · Thu Dec 10, 2026</p>
    <h3 style="margin:4px 0 6px">Humbug/North Bloomfield Cemetery — E Clampus Vitus marker</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;This hallowed place, &#8220;that resides with in the boundaries of the Malakoff State Historical Park represents a tapestry of humanity.&#8221; Those who dared to carve out a place for themselves in an unknown and untamed wilderness. They came seeking riches, changing the landscape they encountered for all of time, they left behind a legacy entwined with turmoil, destruction, invention and lives lived hard. In 1855, Isreal Joiner, who was shot for stealing gold from a sluice box, and George Carter who lived to be 80, were the first to be buried in Humbug Cemetery. In 1857 when the town got its post office, the name was changed to North Bloomfield. George Edwards, John Enders, John McNulty, and Louise Miller; they were the first to be buried under the new banner, North Bloomfield Cemetery. By the end of the nineteenth century, as the mining played out, this town was all but dead. However, in an almost bazaar manner this cemetery has continued to grow! As of 1984 there were 170 recorded buried here from Austria, Australia, Bavaria, Canada, China, Denmark, England, France, Germany, Holland, Ireland, Portugal, Prussia, Scotland and America. In March 2017, Debra Phanner, a long time park asst. was buried here. So, as you enter this portal into the past know that you are walking on hallowed ground with many untold stories waiting to be discovered! Erected 2017 by E Clampus Vitus Wm. Bull Meek / Wm. Morris Stewart Chapters.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=39.367683,-120.903933&amp;q=Humbug%2FNorth+Bloomfield+Cemetery">North Bloomfield Road, 0.3 miles west of Main Street, within Malakoff Diggins State Historic Park, North Bloomfield</a> — the marker and cemetery stand inside the park, on the right when traveling west.</p>
    <p>Humbug was the town before it was North Bloomfield: a hydraulic-mining camp whose diggins at Malakoff became the largest hydraulic mine in California, and whose cemetery — begun in 1855, still receiving burials in 2017 — holds miners from fourteen countries and more. The plaque&#8217;s spellings are its own and are printed as carved. The marker was erected in 2017 by E Clampus Vitus, Wm. Bull Meek / Wm. Morris Stewart Chapter No. 10. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/humbug-north-bloomfield-cemetery.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=249434">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-10.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the south at 8 PM, the thin crescent Moon setting just after sunset, Jupiter rising about 10 PM"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the south at 8 PM, up all evening. The Moon is a thin waxing crescent, about 3% lit, and it sets at 5:59 PM, shortly after sunset — the late sky is effectively moonless.</p>
    <p>🌒 <b>Moon:</b> waxing crescent — about 3% lit. It rose at 8:52 AM today and sets at 5:59 PM today; look west at dusk and you may catch the young crescent before it goes.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night. Jupiter rises about 10:00 PM and is brilliant before dawn. Venus is a pre-dawn object only, and Mercury is a low morning object before sunrise — neither is an evening target tonight.</p>
    <p><b>Notable — the Geminids are building:</b> the year&#8217;s most reliable meteor shower peaks the night of Dec 13–14, and under a moonless late sky like tonight&#8217;s, early Geminids are a real possibility late — if the fog holds off.</p>
    <p><b>Viewing note (honest):</b> tonight runs <b>partly cloudy, low near 42, with patchy fog after 5 AM</b> — Saturn should show well in the clear early evening; the late Geminid watch depends on the fog staying out of the hollows.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 10, 2026 · Staged in sky/2026-12-10.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:11 AM · Sunset 4:40 PM — a 9-hour-29-minute day, near the shortest of the year.</p>
    <p>Moon: waxing crescent — about 3% lit, two days past new. It rose at 8:52 AM today and sets at 5:59 PM today, shortly after sunset.</p>
    <p>📅 A sunny Thursday in the foothills. Today, Thu Dec 10, the foothills run on PST (standard time) until March. Ahead on the civic clock: the Amador Water Agency Board and the Plymouth City Council sit today, Carols &amp; Cookies at the Fiddletown Community Center on Sat Dec 12, and the Geminid meteor shower peaks the night of Dec 13–14.</p>
    <p>Day 344 of 2026 · 21 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b>Gabby Pahinui — <a href="https://music.apple.com/us/album/gabby/486203946"><i>Gabby</i></a> (1972)</b></p>
    <p>A Thursday record from Dave&#8217;s slack-key shelf — Gabby Pahinui, the godfather of slack key, on the 1972 &#8220;Brown Album&#8221; that helped spark the Hawaiian renaissance, with his sons Bla, Martin, Philip and Cyril playing alongside on &#8220;Hi&#8217;ilawe,&#8221; &#8220;He&#8217;eia&#8221; and &#8220;Ka Makani Ka&#8217;ili Aloha.&#8221; Warm, chiming guitar and that easy falsetto; the Quests will put the whole front porch in the room.</p>
    <p class="meta">Music Buddy's pick for Thursday, December 10, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    <p class="meta" style="margin-top:8px">Every pick so far stands in <a href="album-archive.html">The Album of the Day Archive</a>.</p>
  '''
html=replace_block(html,"album-of-the-day",album)

s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest holds its shape into Wednesday night:.*?</p>','<p>The crest holds its shape into Thursday: <b>eleven crossings read fully open, none of the open crossings carries chain control, seven are closed for the winter, and three are marked check before you go</b>. <b>SR-88 over Carson Pass stands open with no restrictions reported</b> (Caltrans, 6:02 AM today). I-80 and US-50 stand open and unchained, and SR-89 over Luther Pass reads open. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road, and SR-4&#8217;s open lower stretch carries the crest&#8217;s one chain requirement — chains on all vehicles except four-wheel-drive with snow tires, Cottage Springs to the Mt Reba Turnoff, below the closure. This morning&#8217;s table is refreshed from today&#8217;s Caltrans reads of every California crossing route (6:02 AM); the three Nevada-side rows carry their last known status with its read time stated, as they did last night. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
blk=blk.replace('(Caltrans, 5:27 PM today)','(Caltrans, 6:02 AM today)')
blk=blk.replace('NDOT could not be freshly read this morning, Wed Dec 9','NDOT could not be freshly read this morning, Thu Dec 10')
blk=blk.replace('on the California side this morning, US-50 carries no chain control','on the California side this morning, US-50 carries no chain control')
blk=blk.replace('the evening report lists no chain control on the open lower stretch','the morning report lists no chain control on the open lower stretch')
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Thu Dec 10, 2026, 6:02 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:01 AM today (four incidents, none in the beat, no chain-control posting for the Amador patch) · NDOT could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source line")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> Why does Santa go down the chimney on Christmas Eve\? …Because it soots him\.</p>','<p><b>Today’s joke:</b> What did one snowflake say to the other? …You’re one of a kind.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What is full of holes but still holds water\? — Answer: A sponge\.</b></p>','<p><b>Yesterday&#8217;s riddle: What runs but never walks, has a mouth but never talks, has a head but never weeps, has a bed but never sleeps? — Answer: A river.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What runs but never walks, has a mouth but never talks, has a head but never weeps, has a bed but never sleeps\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What gets wetter the more it dries?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
