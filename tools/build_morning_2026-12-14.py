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

html=sub(r'<meta name="fg-edition" content="2026-12-13-evening">','<meta name="fg-edition" content="2026-12-14-morning">',html,label="fg-edition")
html=sub(r'<header class="masthead fx-leaves">','<header class="masthead fx-snow">',html,label="masthead fx")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Monday, December 14, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ☀️ Frost early, then sunny, high near 56°; mostly clear tonight, low near 40° — SR-88 REOPENED, no restrictions over Carson Pass; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Highway 88 is open again after last night&#8217;s closure — and a frosty, sunny Monday carries the foothills to two civic meetings in Jackson tonight <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The road news leads, and it is good: <b>Highway 88 stands open again</b>. Yesterday evening&#8217;s hard closure west of Carson Spur — a vehicle-versus-tree collision at 4:22 PM, the road blocked for a helicopter landing — ended with the CHP logging <b>both lanes open at 6:55 PM</b>; the incident is off the Stockton board at this morning&#8217;s 6:01 AM read, and Caltrans&#8217; 6:01 AM report carries <b>no restrictions on SR-88</b>. The National Weather Service calls for <b>areas of frost before 7 AM, then sunny, high near 56</b>, and <b>mostly clear tonight, low near 40</b>; <b>no NWS alert is in effect</b> for the Fiddletown point. The CHP board holds <b>two incidents, both in Stockton</b> — nothing in the beat — and <b>no open crossing carries chain control</b>; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, below its winter closure. The day itself is a civic Monday: the <b>Sutter Creek Planning Commission</b> sits at 6:00 PM in Jackson — a public hearing and vote on the city&#8217;s draft short-term rental ordinance — and the <b>Jackson City Council</b> sits at 6:30 PM. Jackson&#8217;s two season-long light displays burn on below as the day&#8217;s season cards, and tonight the <b>Geminids</b> run one night past their peak under a mostly clear sky, dark after the crescent Moon sets at 10:01 PM. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;Not knowing is most intimate.&#8221;</p>
      <p>A saying for a Monday of open questions — two public meetings tonight, a road just reopened, a sky still deciding its meteors. The closest knowledge is the kind that admits it does not know yet, and goes to look.</p>
      <p class="meta">— Zen tradition · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>SR-88 REOPENED — yesterday evening&#8217;s hard closure west of Carson Spur is over, and Highway 88 carries no restrictions this morning.</b> The closure followed a <b>vehicle-versus-tree collision</b> reported at <b>4:22 PM</b> yesterday (CHP incident 0160, near Martin Meadow Campground), with the roadway blocked at 4:53 PM and a hard closure for a helicopter landing at 5:10 PM. The CHP logged <b>both lanes open at 6:55 PM</b> yesterday evening (the out-of-cycle banner carried that update last night and retires with this edition); the incident is <b>off the Stockton board</b> at this morning&#8217;s read, and Caltrans&#8217; 6:01 AM report for SR-88 carries <b>no traffic restrictions</b>. Apart from SR-88, the beat reads clear: <b>SR-49, SR-124, SR-104 and SR-16 carry no restrictions</b>, and SR-26&#8217;s only control is one-way night construction far west in Stockton. <b>I-80</b> over Donner Summit runs open — no closure at the summit; all westbound trucks are still required to stop at the brake-check area 0.5 mi west of Nyack, and dense-fog advisories stand far west. <b>US-50</b> over Echo Summit stands open with no restrictions, as do SR-89 over Luther Pass, SR-267, SR-70 and SR-44. <b>The winter closures hold</b> on SR-4, SR-108, SR-120 and Monitor Pass, and SR-4&#8217;s open lower stretch (Cottage Springs to the Mt Reba Turnoff) still requires chains on all vehicles except four-wheel-drive with snow tires — the crest&#8217;s only chain requirement. The full 21-crossing table stands below.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 6:01 AM PT, Dec 14 · CHP CAD Traffic — Stockton center, read 6:01 AM PT, Dec 14 (board updated 6:01:55 AM)</p></div>
    <div class="item"><p><b>Weather — no alert in effect; frost early, then sunny, high near 56; mostly clear tonight, low near 40.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> areas of frost before 7 AM, then sunny, high near 56, temperatures falling to around 50 in the afternoon. <b>Tonight:</b> mostly clear, low near 40. <b>Tuesday:</b> mostly sunny, high near 59. A clear, dry week stands ahead in the forecast.</p><p class="meta">Source: National Weather Service Sacramento — alerts, forecast &amp; grid data for the Fiddletown point, checked 6:00 AM PT, Dec 14</p></div>
    <div class="item"><p><b>CHP board — two incidents at the morning read; neither stands in the beat.</b> The Stockton center&#8217;s board, updated <b>6:01 AM</b>, holds <b>two incidents</b>: a traffic hazard at Sutliff Rd / Vine Ave in Stockton (5:56 AM), and a hit-and-run with injuries on the northbound I-5 on-ramp at Monte Diablo Ave in Stockton (11:40 PM). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Drytown, Ione or Volcano, nothing stands on SR-49, SR-88, SR-124, SR-104, SR-26 or SR-16 in the beat, and no chain-control posting stands on the board this morning.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:01 AM PT, Dec 14 (board updated 6:01:55 AM)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:01 AM PT, Dec 14</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('hidden_files/morning-2026-12-14-events.json')) if e.get('slug')}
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 14 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A civic Monday — two public meetings in Jackson tonight, and the season&#8217;s lights burning on.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (524 published rows read this morning). At <b>6:00 PM</b>, the <b>Sutter Creek Planning Commission</b> meets at the County Administration Center in Jackson — a public hearing on Sutter Creek&#8217;s draft short-term rental ordinance, with a vote on whether to send it to the City Council. At <b>6:30 PM</b>, the <b>Jackson City Council</b> sits at Jackson City Hall. Both are free and open to the public. Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b>, both lit through Dec 31, stand below as the day&#8217;s season cards.</p>\n'
cards=today_intro
for slug in ["sutter-creek-planning-commission-2026-12-14","jackson-city-council-2026-12-14","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Tue Dec 15:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · <b>The Deltaz</b> at Feist Wines, Drytown, 7:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 14</p></div>
    <div class="item"><p><b>Wed Dec 16:</b> <b>Jackson Santa Patrol</b>, Jackson · <b>Amador All Stars</b> at Feist Wines, Drytown.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 14</p></div>
    <div class="item"><p><b>Thu Dec 17:</b> <b>Locals&#8217; Happy Hour in Sutter Creek</b> at Scott Harvey Wines, 4:00 PM · <b>Tamale Class with Chef Erik</b> at the Volcano Union Inn + Pub, Volcano, 4:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 14</p></div>
    <div class="item"><p><b>Fri Dec 18:</b> <b>Amador Rail Explorers</b>, Ione, 8:00 AM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 14</p></div>
    <div class="item"><p><b>Sat Dec 19:</b> <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Amador Cars &amp; Coffee</b>, Raley&#8217;s, Jackson, 8:00 AM (see Car Shows, below) · <b>Amador Rail Explorers</b>, Ione, 8:00 AM · <b>Amberley Snyder Barrel &amp; Pole Clinic</b>, Ed Hughes Memorial Arena, Ione, 10:00 AM · <b>Visit Wine Tree Farm &amp; Corinne Wines</b>, Amador City, 11:00 AM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>Sweet Sally</b> at the Fiddletown Community Center, 7:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 14</p></div>
    <div class="item"><p><b>Sun Dec 20:</b> <b>Amador Rail Explorers</b>, Ione, 8:00 AM · <b>Volcano Farmers Market</b>, Volcano, 9:00 AM · <b>Christmas A Cappella at Crush Pizzeria</b>, Plymouth, 3:00 PM · <b>Tamale Class with Chef Erik</b>, Volcano, 4:30 PM · <b>Darin Sexton and Highway 49</b> at Feist Wines, Drytown.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 14</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. The weekend&#8217;s serious item — the SR-88 collision and closure west of Carson Spur — came off the CHP board, not the wire, and the road reopened last night (see the Safety Wire). Tonight&#8217;s public business is civic: two meetings in Jackson, in Today in the Foothills above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 14</p></div>
  '''
html=replace_block(html,"community-wire",wire)

s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Mon Dec 14 — a quiet Monday on the circuit.</b> No meets stand on a Monday. <b>Amador Cars &amp; Coffee</b> is back at Raley&#8217;s in Jackson next Saturday, <b>Sat Dec 19</b> (it stands in the events database, and in The Week Ahead). No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>The holiday weekend has run its course.</b> Drytown Cellars&#8217; Holiday Open House and Scott Harvey&#8217;s Holiday Mart and Blend Experience all ran Sat–Sun Dec 12–13 and retire from this card. The week&#8217;s winery music and pours — Tapas Tuesday in Plymouth, the Deltaz and the All Stars at Feist in Drytown, Locals&#8217; Happy Hour in Sutter Creek — stand in The Week Ahead, from the events database.</p><p class="meta">Source: the winery desk · Checked Dec 14</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December (its last were the Oct 30 winemaker dinner and Big Crush); Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 14</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

christmas='''
    <p class="meta" style="margin-bottom:6px">THE SEASON BEYOND THE FOOTHILLS · THE OLD GOLD RUSH TOWNS, ONE LINE EACH · FROM THE GAZETTE&#8217;S EVENTS DATABASE</p>
    <p>The foothills&#8217; own celebrations stay in Today in the Foothills, above. This is the wider ring — how the Gold Rush towns down the Mother Lode and over the ridge are doing Christmas this year.</p>
    <p style="margin-top:6px"><b>Wed Nov 25 – Sun Dec 20</b> · <a href="http://www.visittuolumne.com/eventdetail/2170/christmas-town-sonora-list-of-events-and-activities"><b>Christmas Town Sonora</b></a> — downtown Sonora turns out for the season: Christmas Tree Lane, Santa&#8217;s Village in Courthouse Park, and the lighting of the Red Church.</p>
    <p style="margin-top:6px"><b>Fridays through Dec 18</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Grass Valley Cornish Christmas</b></a> — the 58th annual, on Mill &amp; Main Streets, Grass Valley, 6:00–9:00 PM every Friday.</p>
    <p style="margin-top:6px"><b>From Fri Dec 4</b> · <a href="https://railtown1897.org/visit/events/polar"><b>Polar Express at Railtown 1897</b></a> — the Santa train out of Jamestown, 4:30 PM departures on select dates through the season.</p>
    <p style="margin-top:6px"><b>Dec 16 &amp; 20</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Nevada City Victorian Christmas</b></a> — downtown Nevada City (Broad &amp; Commercial Streets) — the season&#8217;s remaining dates.</p>
    <p style="margin-top:6px"><b>Sat Dec 19</b> · <a href="https://events.fiddletowngazette.com/?event=miners-christmas-columbia-2026#/event/miners-christmas-columbia-2026"><b>Miners Christmas</b></a> — Columbia State Historic Park, 12:00 PM (runs through Sun Dec 20).</p>
    <p class="meta" style="margin-top:8px">The full season, town by town, lives in the <a href="https://events.fiddletowngazette.com/">Gold Country events database →</a></p>
  '''
html=replace_block(html,"gold-country-christmas",christmas,tag="section")

history='''
    <div class="hist-hl"><p>⭐ <b>1911: Amundsen plants the Norwegian flag at the South Pole.</b> The desk dug the record back to 1848, as it does every morning. No Fiddletown or Amador item for December 14 verified in the sources checked today — the desk says so plainly. On <b>December 14, 1911</b>, Roald Amundsen&#8217;s Norwegian party reached the <b>South Pole</b> — the first people there, five weeks ahead of Scott&#8217;s British party.</p></div>
    <p><b>1799 — George Washington dies (Dec 14)</b> — Washington dies at Mount Vernon, aged 67, less than three years after leaving the presidency.</p>
    <p><b>1542 — Mary, Queen of Scots (Dec 14)</b> — Mary Stuart becomes Queen of Scotland at six days old, on the death of her father, James V.</p>
    <p><b>1972 — Apollo 17 leaves the Moon (Dec 14)</b> — Eugene Cernan and Harrison Schmitt lift off from the Taurus-Littrow valley — the last people, so far, to stand on the Moon.</p>
    <p class="meta" style="margin-top:8px">Sources: HISTORY (history.com) Dec 14 timeline · Wikipedia / on-this-day timelines (Dec 14) · Checked Dec 14, 2026 · Staged in history/2026-12-14.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 13</h2>','<h2>📜 This Day in History — Dec 14</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 29 · Mon Dec 14, 2026</p>
    <h3 style="margin:4px 0 6px">Second Garrote — California Historical Landmark No. 460</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Sizable settlement established at this rich placer location in 1849 by miners spreading east from Big Oak Flat and Groveland. Famous Hangman&#8217;s Tree, part of which still stands (1950), reported to have been instrumental in death of a number of law-breakers during heyday of this locality, hence its name. Erected 1950 by California Centennials Commission; base provided by Charles G. Hall Post No. 3668 V.F.W. Dedicated September 15, 1950.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=37.824867,-120.1958&amp;q=Second+Garrote">On Old California Highway 120 (Highway 120), Groveland</a> — on the left when traveling east, near Groveland in Tuolumne County.</p>
    <p>A rich 1849 placer camp whose grim name came from its Hangman&#8217;s Tree — the plaque tells the story in the plain words of 1950, and part of the tree still stood when the marker went up. The landmark was erected in 1950 by the California Centennials Commission. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/second-garrote.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=163766">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-14.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the south at 8 PM, the waxing crescent Moon setting at 10:01 PM"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the south at 8 PM, up all evening. The Moon is a waxing crescent, about 27% lit, and it sets at 10:01 PM — after it goes, the late sky is properly dark for the Geminids&#8217; second night.</p>
    <p>🌒 <b>Moon:</b> waxing crescent — about 27% lit. It rose at 11:02 AM today and sets at 10:01 PM tonight.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable — the Geminids, one night past peak:</b> the year&#8217;s most reliable meteor shower peaked last night and runs strong again tonight. After moonset at 10:01 PM, the sky is dark for the late watch.</p>
    <p><b>Viewing note (honest):</b> tonight runs <b>mostly clear, low near 40</b> — another good viewing night, and a milder one than last night. Saturn early, meteors late; dress warmly.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 14, 2026 · Staged in sky/2026-12-14.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:12 AM · Sunset 4:43 PM — a 9-hour-31-minute day, near the shortest of the year.</p>
    <p>Moon: waxing crescent — about 27% lit. It rose at 11:02 AM today and sets at 10:01 PM tonight.</p>
    <p>📅 A frosty, sunny Monday in the foothills. Today, Mon Dec 14, the foothills run on PST (standard time) until March. Ahead on the civic clock: two public meetings in Jackson tonight (Mon Dec 14), and the Geminid meteor shower runs one night past its peak tonight, Dec 14–15.</p>
    <p>Day 348 of 2026 · 17 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b>The Three Sounds — <a href="https://music.apple.com/us/album/bottoms-up/1362355255"><i>Bottoms Up!</i></a> (1959)</b></p>
    <p>A Monday record back at piano-trio home base — Gene Harris at the piano with Andy Simpkins and Bill Dowdy, warm, bluesy and swinging, with &#8220;Besame Mucho,&#8221; &#8220;Time After Time&#8221; and &#8220;Falling in Love with Love.&#8221; Melody and swing first, recorded by Rudy Van Gelder; Harris&#8217;s easy touch will glow on the Quests.</p>
    <p class="meta">Music Buddy's pick for Monday, December 14, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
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
blk=sub(r'<p>The crest&#8217;s shape changes tonight on one road:.*?</p>','<p>The crest returns to its winter shape this morning: <b>twelve crossings read fully open, seven are closed for the winter, and two are marked check before you go</b>. <b>SR-88 over Carson Pass stands open with no restrictions reported</b> — yesterday evening&#8217;s CHP hard closure west of Carson Spur ended with both lanes open at 6:55 PM, and Caltrans&#8217; 6:01 AM report carries no restriction. No open crossing carries chain control; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, Cottage Springs to the Mt Reba Turnoff, below the winter closure — the crest&#8217;s only chain requirement. I-80 runs open at Donner Summit this morning, with the standing westbound truck brake check west of Nyack and dense-fog advisories far west. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 6:01 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
blk=sub(r'<tr><td><b>Carson Pass</b>.*?</tr>','<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Open</b> — no traffic restrictions reported (Caltrans, 6:01 AM today); yesterday evening&#8217;s CHP hard closure west of Carson Spur (vehicle-versus-tree collision, incident 0160) ended with both lanes open at 6:55 PM, and the incident is off the CHP board this morning. No chain control</td></tr>',blk,flags=re.S,label="carson row")
blk=blk.replace('(Caltrans, 5:26 PM today)','(Caltrans, 6:01 AM today)')
blk=blk.replace('no fresher NDOT read could be obtained this evening','no fresher NDOT read could be obtained this morning')
blk=blk.replace('no fresh NDOT read could be obtained this evening, Sun Dec 13','no fresh NDOT read could be obtained this morning, Mon Dec 14')
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Sun Dec 13, 2026, 5:26 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Mon Dec 14, 2026, 6:01 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:01 AM today (two incidents, both in Stockton, no chain-control posting; yesterday&#8217;s SR-88 incident 0160 has cleared off the board, and Caltrans reports no restriction on SR-88) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source line")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> Why did the snowman go to the doctor\? …He was feeling a little melty\.</p>','<p><b>Today’s joke:</b> What does Santa use when he goes fishing? …A North Pole.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What has 13 hearts but no other organs\? — Answer: A deck of cards\.</b></p>','<p><b>Yesterday&#8217;s riddle: Forward I am heavy, but backward I am not. What am I? — Answer: A ton.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> Forward I am heavy, but backward I am not\. What am I\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What runs but never walks, has a mouth but never talks, has a bed but never sleeps?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
