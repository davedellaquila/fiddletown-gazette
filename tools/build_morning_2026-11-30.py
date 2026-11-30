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
def get_block(html,id_attr,tag="div"):
    s,e=block_span(html,id_attr,tag); return html[s:e]
def sub(pattern,repl,html,flags=0,label=""):
    new,n=re.subn(pattern,lambda _: repl,html,count=1,flags=flags)
    if n==0: raise SystemExit(f"pattern not found: {label or pattern[:90]}")
    return new

html=sub(r'<meta name="fg-edition" content="2026-11-29-evening">','<meta name="fg-edition" content="2026-11-30-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Monday, November 30, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
# Masthead fx — Christmas window: N = 3*3 + 0 = 9; 9 mod 5 = 4 -> fx-yule
html=sub(r'<header class="masthead fx-[a-z]+">','<header class="masthead fx-yule">',html,label="masthead fx")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ⛓ Chain control (R2) on SR-88 over Carson Pass; mostly cloudy in the foothills, high 56°, a chance of rain today (40%) and rain tonight (80%), low 47°; SR-49, SR-124, SR-104 &amp; SR-26 clear; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Chain control over Carson Pass on a quiet Monday — Jackson stays lit through the clouds, rain returns tonight, and Giving Tuesday waits tomorrow <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> A quiet Monday with winter on the pass. The morning&#8217;s headline is up high: <b>chain control is in effect on SR-88 over Carson Pass</b> — Caltrans&#8217; 6:01 AM report requires <b>chains on all vehicles except four-wheel-drive with snow tires, from 3.5 miles east of Silver Lake to 5 miles west of Picketts Junction</b> (R2; the CHP board carries the same control, Martin Meadow to Red Lake Creek). Every other route the paper checks — <b>SR-49, SR-124, SR-104 and SR-26 — reports no restrictions</b>, and <b>no National Weather Service alert is in effect</b> for the Fiddletown point. Down here the day is damp and mild: <b>mostly cloudy, high near 56, a chance of rain (40%)</b>, then <b>rain tonight, low near 47 (80%)</b> — Sunday night&#8217;s storm has moved through and this is its quieter tail. The day&#8217;s events, built only from the events database, run to <b>two in-beat events spanning today</b>, both of them Jackson lit for the season: the <b>Tunnel of Lights</b> on the foot bridge beside the National Hotel and the <b>Great Christmas Light Show</b> driving tour, each running through Dec 31. Tomorrow is the week&#8217;s busy day — <b>Giving Tuesday</b>, with the Fiddletown Community Center&#8217;s porch donations at 1:30 PM (see The Week Ahead). Carry chains if you&#8217;re headed over the crest; down here, an umbrella by evening will do. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;No snowflake ever falls in the wrong place.&#8221;</p>
      <p>For the winter&#8217;s first chain-control morning, in plain words: the snow on Carson Pass is not an interruption of the season — it is the season, arriving exactly where it belongs. The foothills get their rain, the pass gets its snow, and each of us gets the day that was actually dealt.</p>
      <p class="meta">— Zen proverb · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Roads — CHAIN CONTROL on SR-88 over Carson Pass this morning (R2).</b> Caltrans&#8217; morning report (6:01 AM) reads: <b>chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels, from 3.5 miles east of Silver Lake (Amador Co) to 5 miles west of Picketts Junction (Alpine Co)</b>. The CHP board carries the same control as R2, Martin Meadow to Red Lake Creek. This is the winter&#8217;s first chain control on the home crossing — carry chains and expect a slow climb. Every other route the paper checks is clear: <b>SR-49, SR-124, SR-104 and SR-26 all report no traffic restrictions</b> — no closures and no one-way control.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-49, SR-124, SR-104 &amp; SR-26, checked 6:01 AM PT, Nov 30 · CHP CAD Traffic — Stockton center, read 6:02 AM PT, Nov 30</p></div>
    <div class="item"><p><b>Weather — no alert in effect; a damp Monday, rain tonight.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> mostly cloudy, high near 56 with temperatures falling to around 53 in the afternoon — a chance of rain, chance of precipitation 40%, on a light south-southeast wind. <b>Tonight:</b> rain after 7 PM, low near 47 rising to around 49 overnight, chance of precipitation 80% — a tenth to a quarter inch possible. Sunday night&#8217;s storm was the weekend&#8217;s weather event and it has moved through; no storm totals are in hand at press time, and the desk does not invent them. The week ahead dries out Tuesday and Wednesday before rain chances return Thursday.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 6:00 AM PT, Nov 30</p></div>
    <div class="item"><p><b>CHP board — four incidents at the morning read; the beat&#8217;s item is the chain control.</b> The Stockton center&#8217;s board, updated <b>6:02 AM</b>, holds <b>four incidents</b>. In the beat: the <b>SR-88 chain control</b> (Incident 0253, carried on the board since Sunday evening — R2, Martin Meadow to Red Lake Creek; see Roads above). The rest are outside the beat: <b>two no-injury collisions on SR-4</b> early this morning — at <b>SR-4 / Hunt Rd</b> (Incident 0026, reported 5:38 AM, San Andreas area) and at <b>SR-4 / S Hewitt Rd</b> (Incident 0027, reported 5:37 AM, Stockton) — and a no-injury collision on I-205 in Tracy (Incident 0023). No closure is posted anywhere on the board.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:02 AM PT, Nov 30</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:02 AM PT, Nov 30</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('/tmp/events_all.json')) if e.get('slug')}
def esc(t):
    return (t or '').replace('&','&amp;').replace('’','&#8217;').replace('‘','&#8216;').replace('“','&#8220;').replace('”','&#8221;').replace('–','&#8211;')
def fmt_time(t):
    if not t: return "All day"
    h=int(t[:2]); m=t[3:5]; ap="AM" if h<12 else "PM"; h12=h%12 or 12
    return f"{h12}:{m} {ap}" if m!="00" else f"{h12}:00 {ap}"
def card(slug):
    e=ev[slug]; name=esc(e['name']); venue=esc(e['location']); host=esc(e.get('host_org') or 'host not named in the record')
    desc=esc((e.get('short_description') or e.get('description') or '').strip())
    if len(desc)>260: desc=desc[:257].rsplit(' ',1)[0]+'…'
    time=fmt_time(e.get('start_time'))
    mq=venue.replace(' ','+').replace(',','%2C').replace('&','%26')
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Nov 30 · Host: {host}</p></div></article>')

today_intro='<p><b>A quiet Monday — two in-beat events, and both of them are Jackson lit for the season.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>two in-beat events span today</b>, listed below as cards, verified against the feed this morning. No timed event stands in the beat today: the calendar takes its breath between the holiday weekend and tomorrow&#8217;s Giving Tuesday. What runs is the season itself — Jackson&#8217;s <b>Tunnel of Lights</b> on the foot bridge beside the National Hotel and the <b>Great Christmas Light Show</b> driving tour of decorated homes and businesses, each lit through Dec 31. Rain arrives tonight (80%) — the lights are at their best on a wet street anyway; take the drive easy, and carry chains if the evening points you anywhere near the pass.</p>\n'
cards=today_intro
for s in ["tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]: cards+="\n"+card(s)
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Tue Dec 1 — Giving Tuesday in Fiddletown:</b> <b>Coffee &amp; Conversations</b>, Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Giving Tuesday Porch Donations</b> with hot cocoa on the Fiddletown Community Center porch, 1:30 PM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · <b>FNRW at Amador Giving Tuesday</b>, Catherine Drexel Hall, Martell, 4:00 PM. The Center&#8217;s own Giving Tuesday item runs in its section below.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 30</p></div>
    <div class="item"><p><b>Wed Dec 2:</b> <b>Amador All Stars</b> at Feist Wines, Drytown · <b>Christmas in Ioneberry R.F.D.</b>, Cornerstone Church, Ione, 5:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 30</p></div>
    <div class="item"><p><b>Thu Dec 3:</b> the <b>Fiddletown Community Center&#8217;s Annual Meeting</b>, 5:30 PM (see the Center&#8217;s own section below) · the <b>Amador City Holiday Market</b> opens (Dec 3–6) · <b>Christmas in Ioneberry R.F.D.</b>, Ione, 5:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 30</p></div>
    <div class="item"><p><b>Fri Dec 4:</b> <b>CE Barrel Racing — Cowboy Christmas Tree Race</b>, Ed Hughes Memorial Arena, Ione · <b>Ione Hometown Christmas</b>, downtown Ione, 5:00 PM · <b>Sutter Creek Christmas Open House</b>, downtown Sutter Creek, 6:00 PM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 30</p></div>
    <div class="item"><p><b>Sat Dec 5:</b> <b>Amador Cars &amp; Coffee</b>, Raley&#8217;s, Jackson, 8:00 AM · <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Plymouth Christmas Market</b>, Main Street, Plymouth, 11:00 AM · <b>Start on Steiner Holiday Open House</b> opens, Plymouth, 11:00 AM · <b>Holiday Wreath Making at Fraser Family Vineyards</b>, Plymouth, 11:00 AM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>Sutter Creek Las Posadas Candlelight Walk</b>, 6:00 PM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>Summer Night City — ABBA Tribute</b>, Jackson Rancheria, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 30</p></div>
    <div class="item"><p><b>Sun Dec 6:</b> <b>Volcano Farmers Market</b>, Main Street, Volcano, 9:00 AM · <b>Start on Steiner Holiday Open House</b> second day, Plymouth, 11:00 AM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>On The Farce Day of Christmas — Sunday Matinee</b>, Volcano, 2:00 PM · <b>Game Day!</b> at the Fiddletown Community Center, 3:00 PM (see the Center&#8217;s own section below).</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 30</p></div>
    <div class="item"><p><b>Mon Dec 7 — a quiet Monday:</b> no events in the beat stand in the events database for Monday — the calendar rests again before the season&#8217;s second weekend.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 30</p></div>
  '''
html=replace_block(html,"week-events",week)

# Community Center — refresh the checked date on the two standing cards
s0,e0=block_span(html,"community-center")
blk=html[s0:e0].replace("Checked Nov 29","Checked Nov 30")
html=html[:s0]+blk+html[e0:]

# Car Shows — Monday framing + Folsom rotation fix (block-scoped)
s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Mon Nov 30 — a quiet Monday on the circuit.</b> The standing meets are Saturday affairs, so no meet runs today. Next up: <b>Amador Cars &amp; Coffee, Sat Dec 5</b> at Raley&#8217;s in Jackson, and the Folsom / El Dorado Hills meet the same morning (El Dorado Hills Town Center — Dec 5 is a 1st Saturday). No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
blk=blk.replace('So today, Sat Nov 28 — a 4th Saturday — it&#8217;s the Palladio in Folsom.','Next meet, Sat Dec 5 — a 1st Saturday — it&#8217;s El Dorado Hills Town Center.')
html=html[:s0]+blk+html[e0:]

christmas='''
    <p class="meta" style="margin-bottom:6px">THE SEASON BEYOND THE FOOTHILLS · THE OLD GOLD RUSH TOWNS, ONE LINE EACH · FROM THE GAZETTE&#8217;S EVENTS DATABASE</p>
    <p>The foothills&#8217; own celebrations stay in Today in the Foothills, above. This is the wider ring — how the Gold Rush towns down the Mother Lode and over the ridge are doing Christmas this year.</p>
    <p style="margin-top:6px"><b>Wed Nov 25 – Sun Dec 20</b> · <a href="http://www.visittuolumne.com/eventdetail/2170/christmas-town-sonora-list-of-events-and-activities"><b>Christmas Town Sonora</b></a> — downtown Sonora turns out for the season: Christmas Tree Lane, Santa&#8217;s Village in Courthouse Park, and the lighting of the Red Church.</p>
    <p style="margin-top:6px"><b>Fridays through Dec 18</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Grass Valley Cornish Christmas</b></a> — the 58th annual, on Mill &amp; Main Streets, Grass Valley, 6:00–9:00 PM every Friday.</p>
    <p style="margin-top:6px"><b>Fri–Sat Dec 4–5</b> · <a href="https://craftfairs.app/fair/ca/mariposa/soroptimist-christmas-craft-fair"><b>Mariposa Christmas Craft Fair</b></a> — the Soroptimist International of Mariposa annual fair at the Mariposa County Fairgrounds, from 9:00 AM.</p>
    <p style="margin-top:6px"><b>Fri Dec 4</b> · <a href="https://www.visittuolumne.com/events"><b>Twain Harte Winter Wonderland Parade</b></a> — downtown Twain Harte: tree lighting and sing-along 5:30 PM, parade at 6:00 PM.</p>
    <p style="margin-top:6px"><b>Fri Dec 4</b> · <a href="https://www.cabinunderthetrees.com/notes-from-the-pines-winter-cabin-bear-valley-christmas"><b>Murphys Christmas Open House</b></a> — downtown Murphys closes its streets for the evening, 5:00–8:00 PM, free.</p>
    <p style="margin-top:6px"><b>Fri–Sat Dec 4–5</b> · <a href="https://www.visittuolumne.com/events"><b>Columbia Lamplight Tours</b></a> — an 1850s Christmas by lamplight at Columbia State Historic Park.</p>
    <p style="margin-top:6px"><b>From Fri Dec 4</b> · <a href="https://railtown1897.org/visit/events/polar"><b>Polar Express at Railtown 1897</b></a> — the Santa train out of Jamestown, 4:30 PM departures on select dates through the season.</p>
    <p style="margin-top:6px"><b>Sat Dec 5</b> · <a href="https://www.visitplacer.com/events/?start_date=&amp;end_date=&amp;cost=free"><b>Auburn Festival of Lights Parade</b></a> — downtown Auburn&#8217;s evening lights parade, 5:30 PM.</p>
    <p style="margin-top:6px"><b>Sat–Sun Dec 5–6</b> · <a href="https://eldoradobuzz.com/p/christmas-events-el-dorado-county-2026"><b>Georgetown Christmas Market</b></a> — downtown Georgetown&#8217;s market.</p>
    <p style="margin-top:6px"><b>Sun Dec 6</b> · <a href="https://eldoradobuzz.com/p/christmas-events-el-dorado-county-2026"><b>Hangtown Christmas Parade</b></a> — Broadway &amp; Main St, Placerville, 1:00 PM.</p>
    <p style="margin-top:6px"><b>Dec 6, 9, 13, 16 &amp; 20</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Nevada City Victorian Christmas</b></a> — downtown Nevada City (Broad &amp; Commercial Streets) — five dates across the season.</p>
    <p style="margin-top:6px"><b>Sat Dec 12</b> · <a href="https://eldoradobuzz.com/p/christmas-events-el-dorado-county-2026"><b>Christmas in Coloma</b></a> — Christmas where gold was found: Marshall Gold Discovery State Historic Park, 10:00 AM–4:00 PM.</p>
    <p class="meta" style="margin-top:8px">The full season, town by town, lives in the <a href="https://events.fiddletowngazette.com/">Gold Country events database →</a></p>
  '''
html=replace_block(html,"gold-country-christmas",christmas,tag="section")

history='''
    <div class="hist-hl"><p>⭐ <b>The Mother Lode&#8217;s adopted son was born today — 1835: Mark Twain.</b> The desk dug the Gold Rush-era record first, as it does every morning: Mason&#8217;s <i>History of Amador County</i> annals hold no verified entry for November 30, and the box says so plainly rather than stretch a date. The day&#8217;s golden find is one county&#8217;s remove: on <b>Nov 30, 1835</b>, <b>Samuel Langhorne Clemens — Mark Twain</b> — is born in Florida, Missouri. Twenty-nine years later he is wintering in a cabin on Jackass Hill and hearing frog-jumping tales at the Angels Hotel bar in <b>Angels Camp, Calaveras County</b>, the next county south of Amador. &#8220;The Celebrated Jumping Frog of Calaveras County&#8221; (1865) makes him famous — the Mother Lode&#8217;s most famous literary son is an adopted one, and today is his birthday.</p></div>
    <p><b>1874 — Winston Churchill is born (Nov 30)</b> — at Blenheim Palace, Oxfordshire — the future wartime prime minister, who would lead Britain through its darkest and finest hours.</p>
    <p><b>1954 — A meteorite strikes Ann Hodges (Nov 30)</b> — a grapefruit-sized meteorite crashes through the roof of her Sylacauga, Alabama home, bounces off a radio, and strikes her as she naps — the first documented case of a person struck by a meteorite. (Tonight&#8217;s Star Chart, below, is the polite version of falling sky.)</p>
    <p><b>1982 — <i>Thriller</i> is released (Nov 30)</b> — Michael Jackson&#8217;s sixth album, recorded in Los Angeles, arrives on this date and becomes the best-selling album of all time.</p>
    <p><b>1999 — The Battle in Seattle (Nov 30)</b> — tens of thousands protest the World Trade Organization&#8217;s ministerial conference in Seattle; the talks end without agreement.</p>
    <p><b>2011 — The great Santa Ana windstorm (Nov 30)</b> — an exceptional Santa Ana event tears through Southern California overnight: gusts of 80 to over 100 mph in the foothills above Los Angeles, roofs torn, trees and power poles down, and Los Angeles International without power for about an hour.</p>
    <p class="meta" style="margin-top:8px">Sources: HISTORY / on-this-day timelines (Twain · Churchill · Hodges meteorite · Thriller · Seattle WTO) · NWS weather-history statement (Nov 30, 2011 Santa Ana winds) · This Week in California History (November 30) · Mason, <i>History of Amador County, California</i> (Thompson &amp; West, 1881), chronological annals — searched for a Nov 30 in-beat entry; none verified · Checked Nov 30, 2026 · Staged in history/2026-11-30.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Nov 29</h2>','<h2>📜 This Day in History — Nov 30</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 15 · Mon Nov 30, 2026</p>
    <h3 style="margin:4px 0 6px">Rocklin Hose Company No. 1 — Other organization marker, Rocklin</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;May 1893: Another block fire raged on Rocklin&#8217;s Front Street; 25 businesses were destroyed and chambermaid Alice Irish lost her life. In that same year, the City of Rocklin was incorporated. Foremost on the new city&#8217;s agenda was the need for fire protection and for a building to serve as the city hall and firehouse. The building was completed the following year on property provided by the Southern Pacific Railroad. Rocklin&#8217;s city trustees shared the office area with the city marshal and a small library. However, the building was best known as the firehouse and as the home for the fire hose carts. Volunteer firefighters of the Rocklin Hose Company attached hoses to hydrants to put out fires. Too small to meet the needs of the growing city, the original structure was vacated and demolished circa 1944. This replica of the building was completed by the Rocklin Historical Society in 2017.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.790367,-121.23865&amp;q=Rocklin%20Hose%20Company%20No.%201">On Front Street near B Street, on the grounds of the Old Saint Mary&#8217;s Chapel site, Rocklin</a> — the replica hose-company building itself, completed by the Rocklin Historical Society in 2017 on the 1894 original&#8217;s ground.</p>
    <p>A fire story with a happy ending, set in metal in Placer County: Rocklin incorporated in 1893 because Front Street kept burning, built its city hall and firehouse the next year, outgrew it, tore it down around 1944 — and then, seventy-odd years later, the town&#8217;s historical society built it again. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/rocklin-hose-company-no-1.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=239929">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-11-30.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn about 52 degrees up in the south at 8 PM, the Moon at last quarter rising about 11:47 PM, Jupiter and Mars rising late evening, Venus before dawn"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — about 52° up in the south at 8 PM, up all evening. The Moon is not up yet at 8 PM — it rises about 11:47 PM, at last quarter. Pegasus rides high overhead, and Cassiopeia climbs in the northeast.</p>
    <p>🌗 <b>Moon:</b> waning gibbous — about 51% lit, and tonight it reaches <b>last quarter (10:08 PM)</b>. It rises about 11:47 PM and is up the rest of the night.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night (sets about 2:00 AM). Jupiter rises about 10:33 PM and Mars about 10:56 PM, both brilliant before dawn. Venus is a pre-dawn object only (it rises about 3:36 AM Tuesday). Mercury is not an evening target tonight.</p>
    <p><b>Notable — the Geminids are building:</b> the year&#8217;s most reliable meteor shower peaks the night of Dec 13–14, and early Geminids are possible on any clear late night this week — tonight, though, the clouds hold the sky.</p>
    <p><b>Viewing note (honest):</b> tonight brings <b>rain after 7 PM — chance of precipitation 80%, low near 47</b>. The sky is covered; there is no viewing to sell tonight. The chart above shows where everything would be, for the next clear night.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Nov 30, 2026 · Staged in sky/2026-11-30.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:00 AM · Sunset 4:42 PM — a 9-hour-42-minute day, and shrinking.</p>
    <p>Moon: waning gibbous — about 51% lit, reaching last quarter tonight at 10:08 PM. It rises about 11:47 PM and is up the rest of the night.</p>
    <p>📅 A chain-control Monday in the foothills. Today, Mon Nov 30, the foothills run on PST (standard time) until March, and Amador County schools are back after the holiday break. Ahead on the civic clock: Giving Tuesday tomorrow, Tue Dec 1, with the Fiddletown Community Center&#8217;s porch donations at 1:30 PM, and the Center&#8217;s Annual Meeting Thu Dec 3 at 5:30 PM.</p>
    <p>Day 334 of 2026 · 31 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/vince-guaraldi/167364">Vince Guaraldi Trio</a> — <a href="https://music.apple.com/us/album/a-charlie-brown-christmas-deluxe-edition/1716806613"><i>A Charlie Brown Christmas</i></a> (1965)</b></p>
    <p>Home base for a Monday, and the holiday season opens right — Guaraldi&#8217;s trio at its warmest, with &#8220;Linus and Lucy,&#8221; &#8220;Christmas Time Is Here&#8221; and &#8220;Skating.&#8221; Melody and swing first, nostalgia second; piano this gentle and clear will glow on the Quests.</p>
    <p class="meta">Music Buddy's pick for Monday, November 30, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    <p class="meta" style="margin-top:8px">Every pick so far stands in <a href="album-archive.html">The Album of the Day Archive</a>.</p>
  '''
html=replace_block(html,"album-of-the-day",album)

# Sierra Passes — intro + Carson Pass row (chain control)
html=sub(r'<p>The desk re-checked the home crossing.*?</p>','<p>The desk re-checked the home crossing this morning — and winter has arrived on it: <b>SR-88 carries R2 chain control over Carson Pass</b>, chains required on all vehicles except 4-wheel-drive with snow tires, from 3.5 miles east of Silver Lake to 5 miles west of Picketts Junction (Caltrans, 6:01 AM today; the CHP CAD board carries the same control, Martin Meadow to Red Lake Creek — see the Safety Wire). The rest of the table stands as refreshed from yesterday&#8217;s Caltrans reads and Nevada 511: the winter closures hold on SR-4, SR-108, SR-120, and Monitor Pass; every other crossing reads open; and the Nevada-side passes are marked Check before you go where NDOT posts no current condition report. One crossing now reads Chain control — the season&#8217;s first. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
html=sub(r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Open</b>[^<]*</td></tr>','<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Chain control</b> — R2 on SR-88 from 3.5 mi east of Silver Lake to 5 mi west of Picketts Jct: chains required on all vehicles except 4-wheel-drive with snow tires on all 4 wheels (Caltrans, 6:01 AM today; CHP CAD carries the same control, Martin Meadow to Red Lake Creek)</td></tr>',html,label="carson row")

# Community Wire — Dec 1, 2026 is a Tuesday (carried copy said Monday)
html=sub(r'Save the date — Giving Tuesday cocoa on the Community Center porch, Mon Dec 1\.','Save the date — Giving Tuesday cocoa on the Community Center porch, Tue Dec 1.',html,label="wire gt headline")
html=sub(r'hot cocoa on the front porch, Monday, December 1, 1:30–4:30 PM','hot cocoa on the front porch, Tuesday, December 1, 1:30–4:30 PM',html,label="wire gt body")

# Joke + riddle rotation (riddle ANSWER never printed the day it is asked)
html=sub(r'<p><b>Today’s joke:</b> Why don&#8217;t scientists trust atoms\? …Because they make up everything\.</p>','<p><b>Today’s joke:</b> Why did the bicycle fall over? …Because it was two-tired.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What has a face and two hands but no arms or legs\? — Answer: A clock\.</b></p>','<p><b>Yesterday&#8217;s riddle: What has many keys but can&#8217;t open a single lock? — Answer: A piano.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What has many keys but can&#8217;t open a single lock\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> The more of me you take, the more you leave behind. What am I?</p>',html,label="riddle today")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
