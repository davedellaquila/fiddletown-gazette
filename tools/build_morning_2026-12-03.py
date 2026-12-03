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

html=sub(r'<meta name="fg-edition" content="2026-12-02-evening">','<meta name="fg-edition" content="2026-12-03-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Thursday, December 3, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌧 Rain today, high near 50°, showers &amp; thunderstorms this afternoon (99%); rain likely tonight, low 38°; SR-88, SR-49, SR-124 &amp; SR-104 clear — no chain control anywhere; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> The wet Thursday arrives — rain all day with afternoon thunderstorms possible, the passes open with no chain control, and the Community Center&#8217;s Annual Meeting tonight <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The dry window has closed. The National Weather Service calls today <b>rain, high near 50, with showers and thunderstorms this afternoon</b> — the chance of precipitation is <b>99%</b> — then <b>rain likely tonight, low near 38</b>, and <b>no NWS alert is in effect</b> for the Fiddletown point. Friday turns mostly sunny again. The mountains are calm about it: <b>Caltrans&#8217; 6:05 AM reports list no restrictions on SR-88</b> — the chain control that stood over Carson Pass yesterday morning is gone — and <b>SR-49, SR-124 and SR-104 are clear</b> in the beat. The CHP Stockton board holds four incidents, but only one stands in the beat: a <b>SNOW information posting on SR-88 at Panther Creek Rd</b> (5:45 AM, units at scene) — a snow-crew note, not a closure; Caltrans lists no restriction on the highway. The day&#8217;s events, built only from the events database, run to <b>five in-beat events</b>: the <b>Amador City Holiday Market</b> opens its four-day run, the <b>Fiddletown Community Center holds its Annual Meeting</b> — board at 4:30 PM, membership meeting and elections at 5:30 PM — <b>Christmas in Ioneberry R.F.D.</b> is on stage in Ione at 5:30 PM, and Jackson&#8217;s two season-long light displays stay lit through the rain. Carry the umbrella today; the crest can wait until Friday&#8217;s sun. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;When you realize nothing is lacking, the whole world belongs to you.&#8221;</p>
      <p>For a rainy Thursday with a short list and a long sky: the saying points at the difference between what the day brings and what we insist it still owes us. Rain on the roof, a meeting tonight, lights lit across the county — nothing lacking in any of it, if we let the day be the size it is.</p>
      <p class="meta">— Zen tradition · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Roads — no restrictions in the beat; SR-88 over Carson Pass open, chain control off.</b> Caltrans&#8217; morning reports (6:05 AM) list <b>no traffic restrictions on SR-88, SR-49, SR-124 or SR-104</b> — the chain control that stood over Carson Pass yesterday morning has lifted. SR-26&#8217;s only control is one-way traffic for nighttime construction from the SR-99 junction east 10.7 miles in San Joaquin County (8 PM–5 AM, through Dec 4), well west of the beat. On I-80 over Donner Summit there is <b>no chain requirement</b> this morning; trucks are being screened at Applegate (eastbound) and at Mogul, west of Reno (westbound) and must carry maximum chains, and all westbound trucks must still stop at the brake-check area west of Nyack. On SR-108&#8217;s open lower stretch, chains are still required from 5 miles west of Long Barn to 6 miles east of Strawberry. The CHP board carries one snow note on SR-88 — see the CHP item below.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-49, SR-124, SR-104, SR-26, I-80 &amp; SR-108, checked 6:05 AM PT, Dec 3 · CHP CAD Traffic — Stockton center, read 6:06 AM PT, Dec 3</p></div>
    <div class="item"><p><b>Weather — no alert in effect; rain today, thunderstorms possible this afternoon.</b> At the morning check (6:03 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> rain between 7 AM and 1 PM, then showers and thunderstorms between 1 PM and 4 PM, then rain likely — cloudy, high near 50, temperatures falling to around 46 in the afternoon, on a light south wind; chance of precipitation 99%. <b>Tonight:</b> rain likely before 1 AM, low near 38, chance of precipitation about 70%, with new rainfall under a tenth of an inch. <b>Friday:</b> mostly sunny, high near 50 — the storm is a one-day affair, and Friday night runs clear and cold, low near 34.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 6:03 AM PT, Dec 3</p></div>
    <div class="item"><p><b>CHP board — four incidents at the morning read; one stands in the beat, and it is a snow note.</b> The Stockton center&#8217;s board, updated <b>6:06 AM</b>, holds <b>four incidents</b>. The one in the beat: a <b>SNOW information posting at <a href="https://maps.apple.com/?ll=38.544516,-120.370798&amp;q=SR-88+%2F+Panther+Creek+Rd">SR-88 / Panther Creek Rd</a></b> (Incident 0032, posted 5:45 AM; the log carries no detail beyond the snow posting, and units were at scene by 5:46 AM) — the pin is the CHP report&#8217;s own coordinates. A snow-crew posting is not a closure: Caltrans&#8217; SR-88 report this morning lists no restrictions and no chain control (see the Roads item above). The board&#8217;s other three incidents stand well west of the beat — a minor-injury collision in Stockton, a traffic hazard on I-5 in Stockton, and a fatal collision on I-580 at Tracy, where a SigAlert stands. Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Volcano, Pine Grove or Martell, and nothing on SR-49, SR-124, SR-104 or SR-26.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:06 AM PT, Dec 3</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:06 AM PT, Dec 3</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('/tmp/events_all.json')) if e.get('slug')}
byname={}
for e in json.load(open('/tmp/events_all.json')):
    byname.setdefault((e['name'],e['start_date']),e)
def esc(t):
    return (t or '').replace('&','&amp;').replace('’','&#8217;').replace('‘','&#8216;').replace('“','&#8220;').replace('”','&#8221;').replace('–','&#8211;')
def fmt_time(t):
    if not t: return "All day"
    h=int(t[:2]); m=t[3:5]; ap="AM" if h<12 else "PM"; h12=h%12 or 12
    return f"{h12}:{m} {ap}"
def card(e,desc_override=None):
    slug=e.get('slug'); name=esc(e['name']); venue=esc(e['location']); host=esc(e.get('host_org') or 'host not named in the record')
    desc=esc((desc_override if desc_override is not None else (e.get('short_description') or e.get('description') or '')).strip())
    if len(desc)>260: desc=desc[:257].rsplit(' ',1)[0]+'…'
    time=fmt_time(e.get('start_time'))
    mq=venue.replace(' ','+').replace(',','%2C').replace('&','%26')
    if slug:
        srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 3 · Host: {host}'
    else:
        srcline=f'Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 3 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A rainy Thursday — five in-beat events today.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>five in-beat events stand today</b>, listed below as cards in time order, verified against the feed this morning. The <b>Fiddletown Community Center&#8217;s Annual Meeting</b> leads the evening — board at 4:30 PM, membership meeting and elections at 5:30 PM — and <b>Christmas in Ioneberry R.F.D.</b> takes the stage in Ione at 5:30 PM. The <b>Amador City Holiday Market</b> opens its four-day run today (Thursday hours 4–8 PM), and Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> stay lit through the rain. Tomorrow&#8217;s look-ahead: Ione&#8217;s big Friday — the <b>CE Barrel Racing Cowboy Christmas Tree Race</b>, <b>Ione Hometown Christmas</b> at 5:00 PM, Ioneberry again at 5:30 PM, and the <b>Sutter Creek Christmas Open House</b> opens at 6:00 PM.</p>\n'
cards=today_intro
cards+="\n"+card(ev["fcc-annual-meeting-2026"])
cards+="\n"+card(byname[("Christmas in Ioneberry R.F.D.","2026-12-03")],"Cornerstone Church of Ione's Christmas dinner theater, inspired by The Andy Griffith Show — doors open 5:30 PM, tickets $30 at cornerstoneione.org/dinnertheater.")
cards+="\n"+card(ev["amador-city-holiday-market-2026"])
cards+="\n"+card(ev["tunnel-of-lights-jackson-2026"])
cards+="\n"+card(ev["great-christmas-light-show-jackson-2026"])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Fri Dec 4:</b> <b>CE Barrel Racing — Cowboy Christmas Tree Race</b>, Ed Hughes Memorial Arena, Ione · <b>Ione Hometown Christmas</b>, downtown Ione, 5:00 PM · <b>Christmas in Ioneberry R.F.D.</b>, Ione, 5:30 PM · <b>Sutter Creek Christmas Open House</b> opens, downtown Sutter Creek, 6:00 PM (runs Fri–Sat) · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 3</p></div>
    <div class="item"><p><b>Sat Dec 5:</b> <b>Amador Cars &amp; Coffee</b>, Raley&#8217;s, Jackson, 8:00 AM · <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Besties Vendor Event</b>, American Legion Hall, Jackson, 10:00 AM · <b>Plymouth Christmas Market</b>, Plymouth, 11:00 AM · <b>Start on Steiner Holiday Open House</b> opens, Plymouth, 11:00 AM · <b>Holiday Wreath Making at Fraser Family Vineyards</b>, Plymouth · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>Mistletoe on Main Street</b>, Amador City, 5:00 PM · <b>Sutter Creek Las Posadas Candlelight Walk</b>, 6:00 PM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>Summer Night City — ABBA Tribute</b>, Jackson Rancheria, 7:00 PM · <b>Sha Na Now</b>, Sutter Creek Theatre, 7:00 PM · <b>Stealing the Covers</b> at Feist Wines, Drytown, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 3</p></div>
    <div class="item"><p><b>Sun Dec 6:</b> <b>Volcano Farmers Market</b>, Main Street, Volcano, 9:00 AM · <b>Start on Steiner Holiday Open House</b> second day, Plymouth, 11:00 AM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>On The Farce Day of Christmas — Sunday Matinee</b>, Volcano, 2:00 PM · <b>2026 Holiday Extravaganza</b>, Community Church of Pine Grove, 3:00 PM · <b>Game Day!</b> at the Fiddletown Community Center, 3:00 PM (see the Center&#8217;s own section below).</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 3</p></div>
    <div class="item"><p><b>Mon Dec 7 — a quiet Monday:</b> no timed events in the beat stand in the events database for Monday — the season&#8217;s light displays run on, and the calendar rests before its second full week.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 3</p></div>
    <div class="item"><p><b>Tue Dec 8:</b> <b>Coffee &amp; Conversations</b>, Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 3</p></div>
    <div class="item"><p><b>Wed Dec 9:</b> <b>Amador All Stars</b> at Feist Wines, Drytown · <b>Wine Dinner with Chaim &amp; Elisheva of Di Arie Winery</b>, Taste Restaurant and Wine Bar, Plymouth, 5:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 3</p></div>
    <div class="item"><p><b>Thu Dec 10:</b> no timed events in the beat stand in the events database for Thursday — the season&#8217;s light displays and the Amador City market&#8217;s afterglow carry the day, and the calendar builds toward the second weekend.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 3</p></div>
  '''
html=replace_block(html,"week-events",week)

s0,e0=block_span(html,"community-center")
blk=html[s0:e0].replace("Checked Dec 2","Checked Dec 3").replace("Checked Dec 1","Checked Dec 3")
html=html[:s0]+blk+html[e0:]

s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Thu Dec 3 — a quiet, rainy Thursday on the circuit.</b> The standing meets are Saturday affairs, so no meet runs today. Next up: <b>Amador Cars &amp; Coffee, Sat Dec 5</b> at Raley&#8217;s in Jackson, and the Folsom / El Dorado Hills meet the same morning (El Dorado Hills Town Center — Dec 5 is a 1st Saturday). No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

# Community Wire freshness: retire the Dec 2 "today only" Sierra Oak stand item
s0,e0=block_span(html,"community-wire")
blk=html[s0:e0]
newblk,n=re.subn(r'<div class="item">.*?Sierra Oak Farms.*?today only.*?</div>','',blk,count=1,flags=re.S)
if n==0:
    newblk,n=re.subn(r'<div class="item">.*?At the Sierra Oak Farms stand today.*?</div>','',blk,count=1,flags=re.S)
if n==0: raise SystemExit("sierra oak wire item not found")
html=html[:s0]+newblk+html[e0:]

history='''
    <div class="hist-hl"><p>⭐ <b>A morning of false hope on the crest, 180 years ago today — 1846: Patrick Breen&#8217;s diary at Donner Lake, day three.</b> The desk dug the record back to the Gold Rush&#8217;s doorstep, as it does every morning, and the Sierra answers for a third straight day. Snowbound at the lake, <b>Patrick Breen</b> writes for <b>Thursday, December 3, 1846</b> hoping the warm southwest wind will thaw the snow &#8220;lying deep allround&#8221; — then corrects himself in the same entry: &#8220;The forgoing written in the morning. It immediately turned in to snow &amp; continued to snow all day &amp; likely to do so all night.&#8221; Hope in the morning, snow by midday — a pattern the foothills know well; today it runs the other way, with the rain arriving after yesterday&#8217;s dry window and Friday&#8217;s sun already in the forecast. Breen, his wife Margaret and their seven children all lived to reach California.</p></div>
    <p><b>1818 — Illinois becomes the 21st state (Dec 3)</b> — Illinois is admitted to the Union; Abraham Lincoln is a nine-year-old living in Indiana, eight years from moving to the state he would make his own.</p>
    <p><b>1854 — The Eureka Stockade at Ballarat (Dec 3)</b> — on the Australian goldfields, government troops storm the gold miners&#8217; Eureka Stockade at dawn and more than 30 people die — the other great gold rush&#8217;s darkest morning, six years after California&#8217;s began.</p>
    <p><b>1947 — <i>A Streetcar Named Desire</i> opens on Broadway (Dec 3)</b> — Tennessee Williams&#8217; play premieres in New York, with a young Marlon Brando as Stanley Kowalski.</p>
    <p><b>1967 — The first human heart transplant (Dec 3)</b> — Dr. Christiaan Barnard&#8217;s team transplants a donor heart into Louis Washkansky at Groote Schuur Hospital in Cape Town; Washkansky lives 18 days with the new heart.</p>
    <p class="meta" style="margin-top:8px">Sources: Diary of Patrick Breen (Academy of Pacific Coast History / Bancroft Library text — the Dec 3, 1846 entry) · HISTORY / on-this-day timelines (Illinois statehood · Eureka Stockade · Streetcar premiere · Barnard transplant) · Checked Dec 3, 2026 · Staged in history/2026-12-03.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 2</h2>','<h2>📜 This Day in History — Dec 3</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 18 · Thu Dec 3, 2026</p>
    <h3 style="margin:4px 0 6px">Jamestown — California Historical Landmark No. 431</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Known as gateway of Mother Lode and to southern mines, gold first discovered in Tuolumne County west of this point at Woods Creek by James Woods shortly before town was founded by Col. George James, August 8, 1848. Large quantities of gold recovered from streambeds and gulches during &#8216;Gold Rush.&#8217; Surrounded by famous mines from which millions were extracted in later years. First mercantile business in Southern mines said to have been in Butterfield Building, built in 1850, still standing (1948). Erected 1948 by California Centinal Commission [sic]. (California Historical Landmark No. 431, designated 1949.)&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=37.951767,-120.423783&amp;q=Jamestown">At the intersection of Main Street and Donovan Street in Jamestown — the marker stands on the northeast corner of the intersection</a>.</p>
    <p>Jamestown is among the oldest of the southern Mother Lode towns — founded Aug 8, 1848, months after Marshall&#8217;s discovery, on gold found at Woods Creek just west of the point where this marker stands. The Butterfield Building the plaque names, built in 1850, was still standing when the California Centennial Commission set the marker in 1948. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/jamestown-chl-431.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=2304">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-03.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn about 52 degrees up in the south at 8 PM, no Moon in the evening sky, Jupiter and Mars rising late evening, Venus before dawn"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — about 52° up in the south at 8 PM, up all evening. There is no Moon in the evening sky — the waning crescent rose at 1:57 AM and sets at 1:25 PM, so any clear spell tonight is moonless and dark.</p>
    <p>🌒 <b>Moon:</b> waning crescent — 24% lit. It rose at 1:57 AM today and sets at 1:25 PM today; the evening sky is moonless.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night (sets about 1:48 AM). Jupiter rises about 10:21 PM and Mars about 10:50 PM, both brilliant before dawn if the sky clears. Venus is a pre-dawn object only (it rises about 3:32 AM Friday). Mercury is not an evening target tonight.</p>
    <p><b>Notable — the Geminids are building:</b> the year&#8217;s most reliable meteor shower peaks the night of Dec 13–14, and early Geminids are possible on any clear late night this week.</p>
    <p><b>Viewing note (honest):</b> today is <b>rain, high near 50, chance of precipitation 99%</b>, and tonight brings <b>rain likely before 1 AM, low near 38</b> — the evening sky is mostly behind cloud. Saturn is up there at 8 PM if a gap opens, but tonight is a night to check between showers, not to plan around. Friday turns mostly sunny and Friday night runs clear — the better sky is tomorrow night.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 3, 2026 · Staged in sky/2026-12-03.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:03 AM · Sunset 4:42 PM — a 9-hour-38-minute day, and shrinking.</p>
    <p>Moon: waning crescent — 24% lit. It rose at 1:57 AM today and sets at 1:25 PM today; the evening sky is moonless.</p>
    <p>📅 A rainy Thursday in the foothills. Today, Thu Dec 3, the foothills run on PST (standard time) until March. Ahead on the civic clock: the Fiddletown Community Center&#8217;s Annual Meeting is <b>tonight</b> — board at 4:30 PM, membership meeting and elections at 5:30 PM.</p>
    <p>Day 337 of 2026 · 28 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b>Duke Ellington &amp; John Coltrane — <a href="https://music.apple.com/us/album/duke-ellington-john-coltrane/1440810221"><i>Duke Ellington &amp; John Coltrane</i></a> (1963)</b></p>
    <p>A Thursday record back at piano-led home base — Ellington at the bench with Coltrane, melody and mood first, with &#8220;In a Sentimental Mood,&#8221; &#8220;Take the Coltrane&#8221; and &#8220;Angelica.&#8221; Unhurried, warm and beautifully recorded; the Quests will put Ellington&#8217;s piano and Coltrane&#8217;s tenor right in the room.</p>
    <p class="meta">Music Buddy's pick for Thursday, December 3, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    <p class="meta" style="margin-top:8px">Every pick so far stands in <a href="album-archive.html">The Album of the Day Archive</a>.</p>
  '''
html=replace_block(html,"album-of-the-day",album)

# Sierra Passes — FULL fresh rebuild (standing instruction through Sun Dec 6 Evening)
html=sub(r'<p>The desk re-read <b>all 21 crossings fresh this (morning|evening)</b>.*?</p>','<p>The desk re-read <b>all 21 crossings fresh this morning</b> — and the crest is calm under the rain: <b>no crossing carries chain control this morning</b>. SR-88 over Carson Pass reads <b>no restrictions</b> (Caltrans, 6:05 AM today) — the chain control that stood there yesterday is off; the CHP board carries a snow information posting on SR-88 at Panther Creek Rd, but a snow-crew note is not a restriction, and Caltrans lists none. I-80 over Donner Summit likewise reads no chain requirement — trucks are screened at Applegate and Mogul and must carry maximum chains, but cars run free. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road; SR-108&#8217;s open lower stretch still carries chain control (Long Barn to Strawberry) below its closure; and the three Nevada-side passes stay marked Check before you go — NDOT could not be freshly read this morning, so those rows carry their last known status with its read time stated, never a silent carry. Eleven crossings read fully open. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
rows=[
 (r'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td>.*?</td></tr>',
  '<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td><b>Open</b> — no restrictions at the pass (Caltrans, 6:05 AM today); one-way controlled traffic on SR-36&#8217;s coast stretch in Humboldt County (slide removal and emergency work)</td></tr>'),
 (r'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td>.*?</td></tr>',
  '<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td><b>Open</b> — no restrictions reported on SR-44 (Caltrans, 6:05 AM today)</td></tr>'),
 (r'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td>.*?</td></tr>',
  '<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td><b>Open</b> — no restrictions at the pass (Caltrans, 6:05 AM today); nighttime one-way controlled traffic on SR-70 near the Plumas/Lassen county line for utility work (7 PM–7 AM, through Dec 4)</td></tr>'),
 (r'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td>.*?</td></tr>',
  '<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td><b>Open</b> — no restrictions reported on SR-49 (Caltrans, 6:05 AM today)</td></tr>'),
 (r'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td><b>Open</b> — no restrictions reported on SR-89 north of Truckee (Caltrans, 6:05 AM today)</td></tr>'),
 (r'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Open</b> — no chain requirement posted this morning (Caltrans, 6:06 AM today); eastbound trucks are screened at Applegate and westbound trucks at Mogul, west of Reno — drivers must have maximum chains in their possession to proceed, and permit loads are prohibited; all westbound trucks are required to stop at the brake-check area 0.5 mi west of Nyack</td></tr>'),
 (r'<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td><b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)</td></tr>'),
 (r'<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Thu Dec 3; last known (Nov 30): no current condition report for SR-431 (segments last updated Nov 3–21), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td>.*?</td></tr>',
  '<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td><b>Open</b> — no restrictions reported on SR-267 (Caltrans, 6:05 AM today)</td></tr>'),
 (r'<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Thu Dec 3; last known (Nov 30): no fresh NDOT report for the Nevada side; Caltrans lists no restrictions on US-50 this morning (a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line)</td></tr>'),
 (r'<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Thu Dec 3; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td>.*?</td></tr>',
  '<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td><b>Open</b> — no restrictions reported on US-50 at the pass (Caltrans, 6:05 AM today); a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line</td></tr>'),
 (r'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td><b>Open</b> — no restrictions reported on SR-89 (Caltrans, 6:05 AM today; the SR-89 report&#8217;s only closure is Monitor Pass, below)</td></tr>'),
 (r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td>.*?</td></tr>',
  '<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Open</b> — no restrictions reported on SR-88 (Caltrans, 6:05 AM today); yesterday&#8217;s chain control is off. The CHP board carries a SNOW information posting on SR-88 at Panther Creek Rd this morning (5:45 AM) — a snow-crew note, not a restriction</td></tr>'),
 (r'<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td><b>Closed</b> — for the winter, US 395 to SR-4 (Caltrans, 6:05 AM today)</td></tr>'),
 (r'<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, Mt. Reba turnoff to SR-89 (Caltrans, 6:05 AM today); one-way controlled traffic for construction on SR-4&#8217;s low stretch west of the Calaveras/Stanislaus county line, nights through Dec 4</td></tr>'),
 (r'<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 6:05 AM today)</td></tr>'),
 (r'<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, 6 mi east of Strawberry to US 395 (Caltrans, 6:05 AM today)</td></tr>'),
 (r'<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 6:05 AM today); chain control on the open lower stretch — chains required on all vehicles except 4-wheel-drive with snow tires, 5 mi west of Long Barn to 6 mi east of Strawberry</td></tr>'),
 (r'<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td>.*?</td></tr>',
  '<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td><b>Open</b> — no restrictions reported on US-395 in the northern area, this summit&#8217;s stretch included (Caltrans, 6:06 AM today); chains or snow tires are required far south in Mono County, from 8 mi north of SR-203 to the south junction of SR-158</td></tr>'),
 (r'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td>.*?</td></tr>',
  '<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td><b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 6:05 AM today)</td></tr>'),
]
for pat,repl in rows:
    html=sub(pat,repl,html,flags=re.S,label="pass row "+pat[12:40])
html=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Wed Dec 2, 2026.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Thu Dec 3, 2026, 6:05–6:06 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:06 AM today (the SR-88 snow information posting at Panther Creek Rd) · NDOT could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

html=sub(r'<p><b>Today’s joke:</b> Why do cows have hooves instead of feet\? …Because they lactose\.</p>','<p><b>Today’s joke:</b> What do you call cheese that isn&#8217;t yours? …Nacho cheese.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What can you catch, but never throw\? — Answer: A cold\.</b></p>','<p><b>Yesterday&#8217;s riddle: What runs but never walks, has a mouth but never talks, and has a bed but never sleeps? — Answer: A river.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What runs but never walks, has a mouth but never talks, and has a bed but never sleeps\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What has one eye but can&#8217;t see?</p>',html,label="riddle today")

# Daily Question roll-over: Dec 2 Q2 result (2 answers, both "After Thanksgiving" — under 5, few-readers line, Q2 returns to bench); today Q3
html=sub(r'<div class="card" id="daily-q" data-date="2026-12-02" data-q="2">','<div class="card" id="daily-q" data-date="2026-12-03" data-q="3">',html,label="dq attrs")
html=sub(r'<p class="dq-q">When do the decorations go up\?</p>','<p class="dq-q">White lights or colored lights?</p>',html,label="dq question")
old_choices='''    <button type="button" class="dq-choice" data-t="dq-02-a" aria-pressed="false">Before Thanksgiving</button>
    <button type="button" class="dq-choice" data-t="dq-02-b" aria-pressed="false">After Thanksgiving</button>
    <button type="button" class="dq-choice" data-t="dq-02-c" aria-pressed="false">Mid-December</button>
    <button type="button" class="dq-choice" data-t="dq-02-d" aria-pressed="false">They never really come down</button>'''
new_choices='''    <button type="button" class="dq-choice" data-t="dq-03-a" aria-pressed="false">White</button>
    <button type="button" class="dq-choice" data-t="dq-03-b" aria-pressed="false">Colored</button>
    <button type="button" class="dq-choice" data-t="dq-03-c" aria-pressed="false">Both</button>'''
if old_choices not in html: raise SystemExit("dq choices not found")
html=html.replace(old_choices,new_choices,1)
# yesterday line already carries the few-readers wording from Dec 2's box (Q1's result); it stays correct in form for Q2's result (also under 5) — no change needed.

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
