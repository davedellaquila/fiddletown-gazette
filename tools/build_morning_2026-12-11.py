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

html=sub(r'<meta name="fg-edition" content="2026-12-10-evening">','<meta name="fg-edition" content="2026-12-11-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Friday, December 11, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<header class="masthead fx-snow">','<header class="masthead fx-leaves">',html,label="masthead fx")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌫️ Areas of fog this morning, then mostly sunny, high near 52°; partly cloudy tonight, low 34°, frost after 1 AM; SR-88 over Carson Pass OPEN, no restrictions; no chain control on any open crossing; SR-124 &amp; SR-104 clear in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Fog first, then a mostly sunny Friday — the board holds a single incident, far away in Tracy, and tonight the foothills light up with trivia, pizza, two stages and a Celtic Christmas <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The foothills wake under fog and leave it behind by mid-morning. The National Weather Service calls for <b>areas of fog before 10 AM, then mostly sunny, high near 52</b> — and a cold night behind it: <b>partly cloudy, low near 34, with areas of frost after 1 AM</b>, and widespread frost before a sunny Saturday. <b>No NWS alert is in effect</b> for the Fiddletown point, and the snow level sits around 6,300 feet this morning, dropping toward 5,700 — on a dry day, that is where snow would fall, not snow on the ground. The CHP Stockton board at the morning read (6:07 AM) holds <b>one incident, and it is not ours</b> — a traffic hazard, an animal in the roadway on Kasson Road in Tracy — and Caltrans&#8217; 6:06 AM reports carry <b>no restrictions on SR-88 over Carson Pass</b> and <b>no chain control on any open crossing</b>; SR-44 far north carries the morning&#8217;s one new note, chains or snow tires required at Eskimo Hill. In the beat, <b>SR-49, SR-124, SR-104 and SR-26 carry no daytime restrictions</b> — and tonight is the last of the standing night work: <b>SR-49 runs one-way controlled traffic from the SR-26 junction to Main Street in Mokelumne Hill, 7:00 PM to 6:00 AM, through this morning&#8217;s run ending the series tonight</b>. Tonight is the week&#8217;s fullest evening: <b>La Mesa trivia</b> and <b>Pizza Festa</b> at five, <b>Tiny Tim</b> in Jackson at seven, the <b>Farce</b> in Volcano at 7:30, <b>Winterdance — a Celtic Christmas</b> in Sutter Creek at eight, and <b>Gill Landry</b> playing Feist Wines in Drytown, with Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> burning on. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;When you try to understand everything, you will not understand anything. The best way is to understand yourself, and then you will understand everything.&#8221;</p>
      <p>For a foggy Friday morning that clears by ten: Suzuki&#8217;s counsel fits the weather. The board is quiet, the day is full, and the understanding that matters is the near kind — your own road, your own town, your own evening&#8217;s plans.</p>
      <p class="meta">— Shunryu Suzuki · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Roads — no chain control on any open crossing; SR-88 over Carson Pass stands open with no restrictions reported.</b> Caltrans&#8217; morning reports (6:06–6:07 AM) read clean across the crest: <b>I-80</b> over Donner and <b>US-50</b> over Echo Summit stand open and unchained (I-80 keeps its standing westbound truck brake check west of Nyack, with dense-fog advisories far west at the Bay Bridge and from Cordelia to the Solano/Sacramento county line; US-50&#8217;s Sacramento connectors close at night, through this morning). One new note far north: <b>SR-44 — chains or snow tires are required from Viola to 8 miles west of Old Station (Eskimo Hill)</b>, on the Fredonyer Pass route&#8217;s western stretch; no restriction is reported at Fredonyer Pass itself. SR-89&#8217;s northern stretches, SR-267, SR-70 and US-395 report no Sierra restriction. <b>The winter closures hold</b> on SR-4, SR-108, SR-120 and Monitor Pass, and SR-4&#8217;s open lower stretch (Cottage Springs to the Mt Reba Turnoff) still requires chains on all vehicles except four-wheel-drive with snow tires. In the beat, <b>SR-124 and SR-104 carry no restrictions</b>, <b>SR-49 runs one-way controlled traffic from the SR-26 junction to Main Street in Mokelumne Hill, 7:00 PM to 6:00 AM, Tuesday through Friday through today, Dec 11</b>, for construction, and SR-26&#8217;s one-way controlled traffic stands far west near SR-99 at night, likewise through today. The full 21-crossing table stands below.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-36, SR-44, SR-70, SR-267, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 6:06–6:07 AM PT, Dec 11 · CHP CAD Traffic — Stockton center, read 6:07 AM PT, Dec 11</p></div>
    <div class="item"><p><b>Weather — no alert in effect; fog this morning, frost tonight.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> areas of fog before 10 AM, then mostly sunny, high near 52. <b>Tonight:</b> partly cloudy, low near 34, with areas of frost after 1 AM. <b>Saturday:</b> widespread frost before 9 AM, then sunny, high near 49 — and the clear, cold pattern holds through the weekend. The snow level sits around 6,300 feet this morning, dropping toward 5,700 feet — where snow would fall, if any were falling.</p><p class="meta">Source: National Weather Service Sacramento — alerts, forecast &amp; grid data for the Fiddletown point, checked 6:00 AM PT, Dec 11</p></div>
    <div class="item"><p><b>CHP board — one incident at the morning read; it does not stand in the beat.</b> The Stockton center&#8217;s board, updated <b>6:07 AM</b>, holds <b>a single incident</b>: a traffic hazard on Kasson Road in Tracy (5:38 AM) — an animal in the roadway. Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Drytown, Ione or Volcano, nothing stands on SR-49, SR-88, SR-124, SR-104 or SR-26 in the beat, and no chain-control posting stands on the board this morning.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:07 AM PT, Dec 11 (board updated 6:07:12 AM)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:07 AM PT, Dec 11</p></div>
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 11 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>The fullest Friday of the season so far — rail cars in the morning, and five appointments after five.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (515 published rows read this morning). The <b>Amador Rail Explorers</b> roll out of Ione at eight; then the evening stacks up: <b>La Mesa trivia</b> in Sutter Creek and <b>Pizza Festa</b> in Ione at five, <b>Tiny Tim&#8217;s Christmas Carol</b> in Jackson at seven, <b>On The Farce Day of Christmas</b> in Volcano at 7:30, <b>Winterdance — a Celtic Christmas</b> at the Sutter Creek Theatre at eight, and <b>Gill Landry with Kiki Cavazos</b> at Feist Wines in Drytown. Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b>, both lit through Dec 31, stand below as the day&#8217;s season cards. Tomorrow&#8217;s look-ahead: the season&#8217;s biggest Saturday — Christmas at the Castle, three winery parties, Carols &amp; Cookies here in Fiddletown, and the Sutter Creek Parade of Lights (see The Week Ahead).</p>\n'
cards=today_intro
for slug in ["amador-rail-explorers-2026-12-11","la-mesa-big-brain-trivia-night-2026-12-11","pizza-festa-domenico-winery-2026-12-11","tiny-tims-christmas-carol-2026-12-11","on-the-farce-day-of-christmas-2026-12-11","winterdance-celtic-christmas-2026","gill-landry-feist-2026","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Sat Dec 12:</b> <b>Amador Rail Explorers</b>, Ione, 8:00 AM · <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Christmas at the Castle</b>, Preston Castle, Ione, 10:00 AM · <b>Vino Noceto Holiday Market</b>, Plymouth, 11:00 AM · <b>Di Arie Holiday Party</b>, Mt Aukum, 11:00 AM · <b>Drytown Cellars Annual Holiday Open House</b>, Drytown, 11:00 AM · <b>Visit Wine Tree Farm &amp; Corinne Wines</b>, Amador City, 11:00 AM · <b>Carols &amp; Cookies</b> at the Fiddletown Community Center, 1:00 PM (see the Center&#8217;s own section below) · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>Christmastime: A Season of Song — Amador Choraliers</b>, Jackson, 3:00 PM · <b>Ione Country Christmas Tree Lighting</b>, 5:00 PM · <b>Sutter Creek Parade of Lights</b>, 6:00 PM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM · <b>Mark Mackay: Rockin&#8217; Country Christmas</b>, Sutter Creek Theatre, 8:00 PM · <b>Laura Benitez</b> at Feist Wines, Drytown.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 11</p></div>
    <div class="item"><p><b>Sun Dec 13:</b> <b>Amador Rail Explorers</b>, Ione, 8:00 AM · <b>Scott Harvey Holiday Mart</b>, Plymouth, 12:00 PM · <b>Plein Air Vineyards Holiday Lunch</b> at Taste, Plymouth, 12:30 PM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>On The Farce Day of Christmas — Sunday Matinee</b>, Volcano, 2:00 PM · <b>Christmastime: A Season of Song — Amador Choraliers</b>, Jackson, 3:00 PM · the <b>Geminid Meteor Shower Night</b> at the Community Observatory, Placerville, from 10:00 PM · <b>Scott Harvey Blend Experience</b>, Plymouth.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 11</p></div>
    <div class="item"><p><b>Mon Dec 14:</b> no timed events in the beat stand in the events database for Monday — the light displays run on, and the Geminids&#8217; peak night (Dec 13–14) closes the sky.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 11</p></div>
    <div class="item"><p><b>Tue Dec 15:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · <b>The Deltaz</b> at Feist Wines, Drytown, 7:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 11</p></div>
    <div class="item"><p><b>Wed Dec 16:</b> <b>Jackson Santa Patrol</b>, Jackson · <b>Amador All Stars</b> at Feist Wines, Drytown.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 11</p></div>
    <div class="item"><p><b>Thu Dec 17:</b> <b>Tamale Class with Chef Erik</b> at the Volcano Union Inn + Pub, Volcano, 4:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 11</p></div>
    <div class="item"><p><b>Fri Dec 18:</b> <b>Amador Rail Explorers</b>, Ione, 8:00 AM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 11</p></div>
  '''
html=replace_block(html,"week-events",week)

html=sub(r'(carols-and-cookies-2026">events database</a> published feed · Checked Dec 10)','carols-and-cookies-2026">events database</a> published feed · Checked Dec 11',html,label="cc checked date")

# Community Wire: retire yesterday's boards item (its day has passed); the dated gingerbread item rides to Dec 12
html=sub(r'<div class="item"><p><b>Two public boards sit today, Thu Dec 10\.</b>.*?</div>','<div class="item"><p><b>The wire is quiet this morning.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar since yesterday&#8217;s boards item retired with its day — the Amador Water Agency Board and the Plymouth City Council both sat Thu Dec 10, as the wire reported. Tomorrow&#8217;s dated business stands above: the gingerbread contest at the Fiddletown Schoolhouse, Sat Dec 12, following Carols &amp; Cookies at the Community Center.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 11</p></div>',html,flags=re.S,label="wire boards retire")

s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Fri Dec 11 — a quiet Friday on the circuit.</b> No meets stand today — the standing meets are Saturday affairs. The next meet morning is <b>tomorrow, Sat Dec 12</b> (Folsom / El Dorado Hills at El Dorado Hills Town Center, and Placerville), with <b>Amador Cars &amp; Coffee</b> back at Raley&#8217;s in Jackson on <b>Sat Dec 19</b>. No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

history='''
    <div class="hist-hl"><p>⭐ <b>1848: the week the country went &#8220;California mad.&#8221;</b> The desk dug the record back to 1848, as it does every morning. No Fiddletown or Amador item for December 11 verified in the sources checked today — the desk says so plainly — but California&#8217;s own entry for the date is a good one. Six days after President Polk&#8217;s December 5 address to Congress confirmed the gold discovery, the <i>Brooklyn Daily Eagle</i> reported on <b>December 11, 1848</b> that &#8220;Already people have become California mad,&#8221; with boats fitting out from New York, Philadelphia and Baltimore for &#8220;El Dorado.&#8221; The rush that would people Fiddletown, raise its store and its Chinese section, and fill the Shenandoah Valley with vines was, that week, becoming a national fever.</p></div>
    <p><b>1936 — Edward VIII abdicates (Dec 11)</b> — King Edward VIII signs the instrument of abdication, the only British monarch to voluntarily renounce the throne; his brother succeeds him as George VI.</p>
    <p><b>1941 — Germany and Italy declare war on the United States (Dec 11)</b> — four days after Pearl Harbor, the declarations bring the United States fully into the European war; Congress answers the same day.</p>
    <p><b>1997 — The Kyoto Protocol is adopted (Dec 11)</b> — the international climate treaty is adopted in Kyoto, Japan.</p>
    <p class="meta" style="margin-top:8px">Sources: Sharing History, Gold Rush chronology (citing the <i>Brooklyn Daily Eagle</i>, Dec 11, 1848) · Wikipedia / on-this-day timelines (Dec 11) · Checked Dec 11, 2026 · Staged in history/2026-12-11.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 10</h2>','<h2>📜 This Day in History — Dec 11</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 26 · Fri Dec 11, 2026</p>
    <h3 style="margin:4px 0 6px">Arrastre — Other organization marker</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Mexicans introduced the mule or horse-powered arrastre to California in 1849. Gold-bearing ore was ground between heavy stones upon a surface of well-fitted rocks. Miners then panned the pulverized ore to collect the gold. They also used mercury in the bottom of the pan to amalgamate with gold. The arrastre was effective, but too slow for the impatient Americans. Erected by California Department of Parks &amp; Recreation.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.8008,-120.892017&amp;q=Arrastre">On Coloma Road (California Route 49) near Mt Murphy Road, Coloma</a> — a resin marker mounted to a metal stand on the Gold Discovery Loop Trail in Marshall Gold Discovery State Historic Park, on the right when traveling south.</p>
    <p>The arrastre was the Gold Rush&#8217;s patient machine: a mule or horse walked a circle, dragging heavy stones over ore spread on a rock floor until the rock was powder and the gold could be panned free. Mexican miners brought the method to California in 1849, and it worked the hard-rock diggings all over the Mother Lode — Fiddletown&#8217;s own quartz country included — before stamp mills took over. This marker stands at Coloma, a short walk from where Marshall&#8217;s find started it all. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/arrastre.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=215201">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-11.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the south at 8 PM, the waxing crescent Moon setting just after sunset, Jupiter rising about 9:55 PM"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the south at 8 PM, up all evening. The Moon is a waxing crescent, about 7% lit, and it sets at 6:59 PM, shortly after sunset — the late sky is effectively moonless.</p>
    <p>🌒 <b>Moon:</b> waxing crescent — about 7% lit. It rose at 9:33 AM today and sets at 6:59 PM today; look west at dusk and you may catch the young crescent before it goes.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night. Jupiter rises about 9:55 PM and is brilliant before dawn. Venus is a pre-dawn object only, and Mercury is a low morning object before sunrise — neither is an evening target tonight.</p>
    <p><b>Notable — the Geminids are near their best:</b> the year&#8217;s most reliable meteor shower peaks the night of Dec 13–14, and tonight&#8217;s moonless late sky is a fine early watch; the Community Observatory in Placerville holds its Geminid night tomorrow night, Dec 13.</p>
    <p><b>Viewing note (honest):</b> tonight runs <b>partly cloudy, low near 34, with areas of frost after 1 AM</b> — Saturn should show in the clear stretches; dress for frost on any late Geminid watch.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 11, 2026 · Staged in sky/2026-12-11.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:10 AM · Sunset 4:42 PM — a 9-hour-32-minute day, near the shortest of the year.</p>
    <p>Moon: waxing crescent — about 7% lit. It rose at 9:33 AM today and sets at 6:59 PM today, shortly after sunset.</p>
    <p>📅 A fog-then-sun Friday in the foothills. Today, Fri Dec 11, the foothills run on PST (standard time) until March. Ahead on the civic clock: Carols &amp; Cookies and the gingerbread contest here in Fiddletown tomorrow, Sat Dec 12, the Sutter Creek Parade of Lights tomorrow evening, and the Geminid meteor shower peaks the night of Dec 13–14.</p>
    <p>Day 345 of 2026 · 20 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b>Eva Cassidy — <a href="https://music.apple.com/us/album/live-at-blues-alley/307049165"><i>Live at Blues Alley</i></a> (1996)</b></p>
    <p>A Friday-night record from Dave&#8217;s Eva Cassidy register — the live Blues Alley set behind Songbird, recorded in January 1996, with &#8220;Fields of Gold,&#8221; &#8220;Autumn Leaves&#8221; and &#8220;What a Wonderful World&#8221; sung close and clear in a small room. Intimate, unhurried and beautifully recorded; the Quests will put her right in the room.</p>
    <p class="meta">Music Buddy's pick for Friday, December 11, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    <p class="meta" style="margin-top:8px">Every pick so far stands in <a href="album-archive.html">The Album of the Day Archive</a>.</p>
  '''
html=replace_block(html,"album-of-the-day",album)

s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest holds its shape into Thursday night:.*?</p>','<p>The crest holds its shape into Friday: <b>eleven crossings read fully open, none of the open crossings carries chain control at the pass, seven are closed for the winter, and three are marked check before you go</b>. <b>SR-88 over Carson Pass stands open with no restrictions reported</b> (Caltrans, 6:06 AM today). I-80 and US-50 stand open and unchained, and SR-89 over Luther Pass reads open. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road, and SR-4&#8217;s open lower stretch carries the crest&#8217;s one chain requirement at a crossing route&#8217;s lower reach — chains on all vehicles except four-wheel-drive with snow tires, Cottage Springs to the Mt Reba Turnoff, below the closure. One new note far north: SR-44 requires chains or snow tires at Eskimo Hill (Viola to 8 miles west of Old Station), on the Fredonyer route&#8217;s western stretch — no restriction at Fredonyer Pass itself. This morning&#8217;s table is refreshed from today&#8217;s Caltrans reads of every California crossing route (6:06 AM); the three Nevada-side rows carry their last known status with its read time stated, as they did last night. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
blk=blk.replace('(Caltrans, 5:27 PM today)','(Caltrans, 6:06 AM today)')
blk=sub(r"no restrictions reported on SR-44 \(Caltrans, 6:06 AM today\)","no restriction at the pass; SR-44 far west requires chains or snow tires at Eskimo Hill, Viola to 8 mi west of Old Station (Caltrans, 6:06 AM today)",blk,label="fredonyer row")
blk=blk.replace('NDOT could not be freshly read this evening, Thu Dec 10','NDOT could not be freshly read this morning, Fri Dec 11')
blk=blk.replace('NDOT could not be freshly read this morning, Thu Dec 10','NDOT could not be freshly read this morning, Fri Dec 11')
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Thu Dec 10, 2026, 5:27 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Fri Dec 11, 2026, 6:06 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:07 AM today (one incident, in Tracy, no chain-control posting for the Amador patch) · NDOT could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source line")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> What did one snowflake say to the other\? …You’re one of a kind\.</p>','<p><b>Today’s joke:</b> Why did the Christmas tree go to the barber? …It needed a trim.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What runs but never walks, has a mouth but never talks, has a head but never weeps, has a bed but never sleeps\? — Answer: A river\.</b></p>','<p><b>Yesterday&#8217;s riddle: I&#8217;m tall when I&#8217;m young and I&#8217;m short when I&#8217;m old. What am I? — Answer: A candle.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> I’m tall when I’m young and I’m short when I’m old\. What am I\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What has many keys but can&#8217;t open a single lock?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
