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

html=sub(r'<meta name="fg-edition" content="2026-12-16-evening">','<meta name="fg-edition" content="2026-12-17-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Thursday, December 17, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌳 SR-88 tree work continues today — one-way control Toyon Rd to Volcano Pioneer Rd, 8 AM–4 PM through Fri; sunny, high near 56°; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> A sunny, calm Thursday in the foothills — SR-88 tree work continues at 8, Volcano and Sutter Creek pour for the locals at 4, and Santa patrols Jackson for a second night <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The morning board is calm again. <b>Caltrans tree work on SR-88 between Toyon Road and Volcano Pioneer Road continues today, Thu Dec 17, with one-way traffic control 8:00 AM–4:00 PM through Fri Dec 18</b> and delays of about ten minutes (Caltrans District 10&#8217;s weekly Amador advisory); Caltrans&#8217; 6:01 AM road report carries <b>no restriction on SR-88</b> — the control is a daytime work window. The National Weather Service carries <b>no alert</b> for the Fiddletown point: <b>sunny today, high near 56</b>, and <b>mostly clear tonight, low near 37</b>. The CHP Stockton board holds <b>one incident — a car fire at Thornton Rd / N Devries Rd near Stockton at 2:22 AM — not in the beat, and no chain-control posting</b>. <b>No open crossing carries chain control</b>; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, below its winter closure. The day in the foothills, from the events database below: <b>Volcano Locals Night</b> and <b>Locals&#8217; Happy Hour at Scott Harvey</b> both pour at 4:00 PM, a <b>Tamale Class</b> follows in Volcano at 4:30, and the <b>Jackson Santa Patrol</b> rolls for its second evening. Tonight the waxing gibbous Moon, about 56% lit, stays up until 1:08 AM, leaving the small hours dark for the tapering Geminids. Rain returns Sunday in the longer outlook. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]

# Zen: Dec 17 briefing pick NOT in zen-quotes-used.md at build time — carry yesterday's box forward unchanged per PUBLISHING.md. No change.

safety='''
    <div class="item"><p><b>SR-88 — one-way traffic control for tree work continues TODAY, Thu Dec 17, between Toyon Road and Volcano Pioneer Road.</b> Caltrans District 10&#8217;s weekly Amador County advisory has one-way control on that stretch <b>Tue Dec 15 – Fri Dec 18, 8:00 AM–4:00 PM</b> for tree work, with delays of about ten minutes; schedules can shift with weather and incidents. Caltrans&#8217; 6:01 AM road report for SR-88 carries no restriction yet — the control is a daytime work window that had not opened at the morning read.</p><p class="meta">Source: Caltrans District 10 traffic advisory for Amador County (week of Dec 15) · Caltrans SR-88 road report checked 6:01 AM PT, Dec 17</p></div>
    <div class="item"><p><b>Roads — Caltrans reports no restrictions on SR-88, SR-49, SR-124, SR-104 or SR-16 at the morning read, and no open crossing carries chain control.</b> Caltrans&#8217; 6:01 AM reports carry <b>no traffic restrictions on SR-88 over Carson Pass</b> and <b>no restrictions on SR-49, SR-124, SR-104 or SR-16 in the beat</b> (SR-49&#8217;s only control is one-way tree work far north near Sierra City on Fri Dec 18). SR-26&#8217;s only control is one-way night construction far west in Stockton (SR-99 to Murray Rd, nights through Dec 18). <b>I-80</b> over Donner Summit and <b>US-50</b> over Echo Summit stand open with no restrictions at the passes — their only closures are nightly connector work far west — as do SR-89 over Luther Pass, SR-267, SR-70 and SR-44. <b>The winter closures hold</b> on SR-4, SR-108, SR-120 and Monitor Pass, and SR-4&#8217;s open lower stretch (Cottage Springs to the Mt Reba Turnoff) still requires chains on all vehicles except four-wheel-drive with snow tires — the crest&#8217;s only chain requirement. The full 21-crossing table stands below.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 6:01 AM PT, Dec 17 · CHP CAD Traffic — Stockton center, read 6:02 AM PT, Dec 17</p></div>
    <div class="item"><p><b>Weather — no alert in effect; sunny today, high near 56; mostly clear tonight, low near 37.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> sunny, high near 56, temperatures falling to around 49 in the afternoon. <b>Tonight:</b> mostly clear, low near 37, temperatures rising to around 40 overnight. <b>Friday:</b> mostly sunny, high near 59. Rain chances return Sunday — light rain after 10 AM in the longer outlook, with a chance of rain and snow Sunday night into Monday.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 6:00 AM PT, Dec 17</p></div>
    <div class="item"><p><b>CHP board — one incident at the morning read; it does not stand in the beat.</b> The Stockton center&#8217;s board, updated <b>6:02 AM</b>, holds <b>one incident</b>: a car fire at Thornton Rd / N Devries Rd near Stockton (2:22 AM). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Drytown, Ione or Volcano, nothing stands on SR-49, SR-88, SR-124, SR-104, SR-26 or SR-16 in the beat, and no chain-control posting stands on the board this morning.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:02 AM PT, Dec 17 (board updated 6:02:43 AM)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning (the board&#8217;s one car fire is near Stockton). Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:02 AM PT, Dec 17</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('/tmp/events.json')) if e.get('slug')}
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 17 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A locals&#8217; Thursday — Volcano and Sutter Creek pour at 4, tamales at 4:30, and Santa back on patrol in Jackson.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (539 published rows read this morning). <b>Volcano Locals Night</b> at Sizemore&#8217;s and <b>Locals&#8217; Happy Hour</b> at Scott Harvey Wines both open at 4:00 PM; Chef Erik&#8217;s <b>Tamale Class</b> follows at the Volcano Union Inn at 4:30. The <b>Jackson Santa Patrol</b> rolls for the second of its four evenings, and Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> burn on through Dec 31. Grass Valley&#8217;s last Cornish Christmas Friday and Nevada City&#8217;s Victorian Christmas stand in Christmas in the Gold Country, below.</p>\n'
cards=today_intro
for slug in ["volcano-locals-night-2026-12-17","locals-happy-hour-scott-harvey-2026-12-17","tamale-class-volcano-union-2026-12-17","jackson-santa-patrol-2026","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Fri Dec 18:</b> <b>Amador Rail Explorers</b>, Ione, 8:00 AM · <b>Live Music Friday at Rombauer Vineyards</b>, Plymouth, 11:00 AM · <b>Sherlock Holmes and the True Believer</b> at Baker Street West, Jackson, 6:00 PM · <b>Community Observatory Public Viewing Night</b>, Placerville, 7:30 PM · <b>Grass Valley Cornish Christmas</b>, Grass Valley, 6:00 PM (see Christmas in the Gold Country).</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 17</p></div>
    <div class="item"><p><b>Sat Dec 19:</b> <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Amador Cars &amp; Coffee</b>, Raley&#8217;s, Jackson, 8:00 AM (see Car Shows, below) · <b>Amador Rail Explorers</b>, Ione, 8:00 AM · <b>Wreaths Across America Ceremony</b>, Sunset View Cemetery, Jackson, 9:00 AM · <b>Visit Wine Tree Farm &amp; Corinne Wines</b>, Amador City, 11:00 AM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>Sweet Sally</b> at the Fiddletown Community Center, 7:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 17</p></div>
    <div class="item"><p><b>Sun Dec 20:</b> <b>Amador Rail Explorers</b>, Ione, 8:00 AM · <b>Volcano Farmers Market</b>, Volcano, 9:00 AM · <b>Christmas A Cappella at Crush Pizzeria</b>, Plymouth, 3:00 PM · <b>Tamale Class with Chef Erik</b>, Volcano, 4:30 PM · <b>Darin Sexton and Highway 49</b> at Feist Wines, Drytown.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 17</p></div>
    <div class="item"><p><b>Mon Dec 21:</b> a quiet Monday on the foothills calendar — no dated event in the beat stands in the database for the day.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 17</p></div>
    <div class="item"><p><b>Tue Dec 22:</b> <b>Coffee &amp; Conversations</b> at the Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 17</p></div>
    <div class="item"><p><b>Wed Dec 23:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 17</p></div>
    <div class="item"><p><b>Thu Dec 24 — Christmas Eve:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 17</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. The day&#8217;s road item is scheduled, not posted — Caltrans tree work on SR-88 continuing this morning, in the Safety Wire above. Tonight&#8217;s public business is foothills locals&#8217; nights and Santa: Volcano and Sutter Creek at 4, and the second night of Jackson&#8217;s Santa Patrol, in Today in the Foothills above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 17</p></div>
  '''
html=replace_block(html,"community-wire",wire)

s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Thu Dec 17 — a quiet Thursday on the circuit.</b> No meets stand on a Thursday. <b>Amador Cars &amp; Coffee</b> is back at Raley&#8217;s in Jackson this Saturday, <b>Sat Dec 19</b> (it stands in the events database, and in The Week Ahead). No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>Today&#8217;s pours stand in Today in the Foothills.</b> Locals&#8217; Happy Hour at Scott Harvey Wines in Sutter Creek carries the day, from the events database. Ahead in the week: Live Music Friday at Rombauer on Fri Dec 18, and Darin Sexton and Highway 49 at Feist on Sun Dec 20 — all in The Week Ahead.</p><p class="meta">Source: the winery desk · Checked Dec 17</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December (its last were the Oct 30 winemaker dinner and Big Crush); Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 17</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

christmas='''
    <p class="meta" style="margin-bottom:6px">THE SEASON BEYOND THE FOOTHILLS · THE OLD GOLD RUSH TOWNS, ONE LINE EACH · FROM THE GAZETTE&#8217;S EVENTS DATABASE</p>
    <p>The foothills&#8217; own celebrations stay in Today in the Foothills, above. This is the wider ring — how the Gold Rush towns down the Mother Lode and over the ridge are doing Christmas this year.</p>
    <p style="margin-top:6px"><b>Wed Nov 25 – Sun Dec 20</b> · <a href="http://www.visittuolumne.com/eventdetail/2170/christmas-town-sonora-list-of-events-and-activities"><b>Christmas Town Sonora</b></a> — downtown Sonora turns out for the season: Christmas Tree Lane, Santa&#8217;s Village in Courthouse Park, and the lighting of the Red Church.</p>
    <p style="margin-top:6px"><b>Fridays through Dec 18</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Grass Valley Cornish Christmas</b></a> — the 58th annual, on Mill &amp; Main Streets, Grass Valley, 6:00–9:00 PM every Friday — the season&#8217;s last Friday is tomorrow, Dec 18.</p>
    <p style="margin-top:6px"><b>From Fri Dec 4</b> · <a href="https://railtown1897.org/visit/events/polar"><b>Polar Express at Railtown 1897</b></a> — the Santa train out of Jamestown, 4:30 PM departures on select dates through the season.</p>
    <p style="margin-top:6px"><b>Sun Dec 20</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Nevada City Victorian Christmas</b></a> — downtown Nevada City (Broad &amp; Commercial Streets), 1:30 PM — the season&#8217;s remaining date.</p>
    <p style="margin-top:6px"><b>Sat Dec 19</b> · <a href="https://events.fiddletowngazette.com/?event=miners-christmas-columbia-2026#/event/miners-christmas-columbia-2026"><b>Miners Christmas</b></a> — Columbia State Historic Park, 12:00 PM (runs through Sun Dec 20).</p>
    <p class="meta" style="margin-top:8px">The full season, town by town, lives in the <a href="https://events.fiddletowngazette.com/">Gold Country events database →</a></p>
  '''
html=replace_block(html,"gold-country-christmas",christmas,tag="section")

history='''
    <div class="hist-hl"><p>⭐ <b>1903: the Wright brothers fly.</b> The desk dug the record back to 1848, as it does every morning. No Fiddletown or Amador item for December 17 verified in the sources checked today — the desk says so plainly. On the morning of <b>December 17, 1903</b>, at Kill Devil Hills near Kitty Hawk, North Carolina, Orville Wright made the first successful controlled flight of a powered, heavier-than-air machine — 120 feet in 12 seconds — and Wilbur&#8217;s fourth flight of the day went 852 feet in 59 seconds.</p></div>
    <p><b>1777 — France recognizes the United States (Dec 17)</b> — France formally recognizes American independence, the step that brings French money, troops and ships into the Revolutionary War.</p>
    <p><b>1989 — The Simpsons premieres (Dec 17)</b> — The Simpsons airs its first full episode, a Christmas special; it becomes the longest-running American animated series and sitcom.</p>
    <p><b>2014 — The U.S. and Cuba restore relations (Dec 17)</b> — the United States and Cuba announce the restoration of diplomatic relations after more than half a century.</p>
    <p class="meta" style="margin-top:8px">Sources: Britannica / Smithsonian accounts of the Wright brothers&#8217; first flight · on-this-day entries (Dec 17) · Checked Dec 17, 2026 · Staged in history/2026-12-17.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 16</h2>','<h2>📜 This Day in History — Dec 17</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 32 · Thu Dec 17, 2026</p>
    <h3 style="margin:4px 0 6px">Webster&#8217;s — California Historical Landmark No. 706</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;This was the site of Webster&#8217;s Sugar Loaf House, well-known stopping place during the Comstock rush. Beginning in April 1860, it was used as a remount station of the Central Overland Pony Express. In 1861 it became a horse change station for pioneer stage companies and the Overland Mail. Erected 1960 by the California State Park Commission in cooperation with the Highway 50 Association and the Central Overland Pony Express Trail Association, April 3, 1960. California Historical Landmark No. 706.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.770067,-120.312567&amp;q=Webster&#8217;s">On U.S. 50, on the left when traveling east</a> — the marker stands 1.0 mile west of Kyburz, in El Dorado County, on the old road over the Sierra toward the Comstock.</p>
    <p>A Comstock-rush stopping place that became a Pony Express remount station in April 1860 — the express riders changed horses here on the climb over the crest. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/websters.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=14177">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-17.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the south at 8 PM, the waxing gibbous Moon up until 1:08 AM"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the south at 8 PM, up all evening. The Moon is a waxing gibbous, about 56% lit, and it does not set until 1:08 AM — after it goes, the small hours are properly dark for the Geminids&#8217; tail.</p>
    <p>🌔 <b>Moon:</b> waxing gibbous — about 56% lit. It rose at 12:11 PM today and sets at 1:08 AM tonight.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable — the Geminids, tapering:</b> the year&#8217;s most reliable meteor shower remains active tonight, well past its Dec 13–14 peak and thinning. After moonset at 1:08 AM, the sky is dark for the late watch.</p>
    <p><b>Viewing note (honest):</b> tonight runs <b>mostly clear, low near 37</b> — a good viewing night. Saturn early, meteors late; dress warmly.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 17, 2026 · Staged in sky/2026-12-17.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:15 AM · Sunset 4:43 PM — a 9-hour-28-minute day, near the shortest of the year.</p>
    <p>Moon: waxing gibbous — about 56% lit. It rose at 12:11 PM today and sets at 1:08 AM tonight.</p>
    <p>📅 A sunny Thursday in the foothills. Today, Thu Dec 17, the foothills run on PST (standard time) until March. Ahead on the civic clock: SR-88 tree work runs Tue–Fri Dec 15–18 (8 AM–4 PM), Santa&#8217;s Jackson patrol runs Wed–Sat Dec 16–19, and the Geminid meteor shower tapers tonight, Dec 17–18. Rain returns Sunday.</p>
    <p>Day 351 of 2026 · 14 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/27875">McCoy Tyner</a> — <a href="https://music.apple.com/us/album/the-real-mccoy/721273864"><i>The Real McCoy</i></a> (1967)</b></p>
    <p>A Thursday record back at piano-led home base — McCoy Tyner stepping out from Coltrane&#8217;s quartet for his first Blue Note album as leader, all originals, with Joe Henderson, Ron Carter and Elvin Jones on &#8220;Passion Dance,&#8221; &#8220;Contemplation&#8221; and &#8220;Search for Peace.&#8221; Melody and swing first, with real power underneath; Tyner&#8217;s big piano will glow on the Quests.</p>
    <p class="meta">Music Buddy's pick for Thursday, December 17, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
  '''
s0,e0=block_span(html,"album-of-the-day")
seg=html[s0:e0]
i=seg.find('<!-- ALBUM:BEGIN'); j=seg.find('<!-- ALBUM:END -->')
if i<0 or j<0: raise SystemExit("album markers not found")
seg=seg[:i]+album.strip()+seg[j+len('<!-- ALBUM:END -->'):]
html=html[:s0]+seg+html[e0:]

s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest reads the same winter shape this evening:.*?</p>','<p>The crest reads the same winter shape this morning: <b>twelve crossings read fully open, seven are closed for the winter, and two are marked check before you go</b>. <b>SR-88 over Carson Pass stands open with no restrictions reported</b> — Caltrans&#8217; 6:01 AM report carries no restriction (the tree-work one-way control down the hill, between Toyon Road and Volcano Pioneer Road, is a daytime work window — see the Safety Wire) — and no open crossing carries chain control; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, Cottage Springs to the Mt Reba Turnoff, below the winter closure — the crest&#8217;s only chain requirement. I-80 runs open at Donner Summit this morning, with the standing westbound truck brake check west of Nyack and dense-fog advisories far west. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 6:01 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
blk=blk.replace('(Caltrans, 5:27 PM today)','(Caltrans, 6:01 AM today)')
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Wed Dec 16, 2026, 5:27 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Thu Dec 17, 2026, 6:01 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:02 AM today (one incident, none in the beat, no chain-control posting) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source line")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> What did Mrs\. Claus say to Santa when she looked at the sky\? …Looks like rain, dear\.</p>','<p><b>Today’s joke:</b> What do elves learn in school? …The elf-abet.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What belongs to you but others use it more than you do\? — Answer: Your name\.</b></p>','<p><b>Yesterday&#8217;s riddle: What word is spelled incorrectly in every dictionary? — Answer: Incorrectly.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What word is spelled incorrectly in every dictionary\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What has keys but can&#8217;t open a single lock?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
