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

html=sub(r'<meta name="fg-edition" content="2026-12-21-evening">','<meta name="fg-edition" content="2026-12-22-morning">',html,label="fg-edition")
html=sub(r'(?m)^<header class="masthead fx-leaves">','<header class="masthead fx-snow">',html,label="fx rotation")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Tuesday, December 22, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🧊 Widespread frost this morning, then sunny, high near 45 in the foothills; a traffic hazard stands on SR-88 at Previtali Rd, and chain control holds across the Sierra (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Frosty Tuesday: the foothills wake under widespread frost to a sunny day — a traffic hazard on SR-88 at Previtali Rd, chain control still across the crest, and Christmas week opens with coffee in Jackson and tapas in Plymouth <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>The storm is gone and the cold has settled in: a hard frost this morning, a sunny day ahead, and the crest still chained — while Christmas week gets underway in the foothills.</p>
<ul class="lead-board">
<li><b>Roads —</b> Caltrans&#8217; 6:06 AM reports carry no restriction on SR-49, SR-124, SR-104 or SR-26 in the beat, and SR-88 is open below the chain line; a dense-fog advisory stands on SR-16&#8217;s western stretch, west of the beat, and SR-26 carries overnight one-way controlled traffic near SR-99, west of the beat, through Dec 24.</li>
<li><b>Weather —</b> No alert stands for the Fiddletown point: widespread frost before 10 AM, then sunny, high near 45 falling to about 40 in the afternoon; tonight mostly clear with widespread frost again, low near 28. Rain returns Christmas Eve into Christmas Day.</li>
<li><b>CHP —</b> The Stockton board (updated 6:07 AM) holds three postings: a traffic hazard on SR-88 at Previtali Rd east of Jackson (6:02 AM, in the beat), a collision with an ambulance en route on SR-26 at N Fine Rd in the Stockton area (6:01 AM), and the Amador chain-control posting — whose detail panel this morning prints no R-level line, so the paper takes its chain picture from Caltrans.</li>
<li><b>Chains —</b> Chain control stands on ten open crossings this morning, Carson Pass among them: chains required except four-wheel-drive with snow tires on SR-88 from Ham&#8217;s Station to east of Woodfords. Fredonyer Pass has come off chain control — SR-44 reports no restrictions this morning.</li>
<li><b>Still ahead today —</b> From the events database below: Coffee &amp; Conversations at the Chamber in Jackson at 8:00 AM, Tapas Tuesday at Krissie Vineyards in Plymouth at 3:00 PM, and Jackson&#8217;s two season-long light displays after dark.</li>
<li><b>Tonight —</b> The Moon is a waxing gibbous, about 98% lit and near full — it reaches full on Christmas Eve — rising at 3:17 PM; Saturn rides the south-southwest this evening, and tonight&#8217;s sky is mostly clear under the frost.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]
# Zen: NO Dec 22 briefing pick in ~/workspace/briefings/zen-quotes-used.md at build time (log ends Dec 21) — carry Dec 21 box forward unchanged per PUBLISHING.md; flagged in report.

safety='''
    <div class="item"><p><b>Traffic hazard on SR-88 at Previtali Rd, east of Jackson — the morning&#8217;s one in-beat CHP posting.</b> The CHP CAD Stockton board, updated 6:07 AM, lists a <b>traffic hazard at 6:02 AM on SR-88 at <a href="https://maps.apple.com/?ll=38.36625,-120.71783&amp;q=Sr88+%2F+Previtali+Rd">SR-88 / Previtali Rd</a></b> (eastbound, just west of the junction), in Amador County. The board gives no further detail on the hazard itself, so the paper prints no more than that: eastbound drivers climbing SR-88 out of Jackson this morning, take the junction stretch with care until it clears. Caltrans&#8217; SR-88 report carries no closure for it — the road is open, with chain control standing high above, from Ham&#8217;s Station up (Roads, below).</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:07 AM PT, Dec 22 (board updated 6:07:16 AM, 3 incidents listed) · Caltrans road report for SR-88, checked 6:06 AM PT, Dec 22</p></div>
    <div class="item"><p><b>Weather — no alert in effect for Fiddletown; widespread frost this morning, sunny, high near 45, and frost again tonight.</b> At the morning check (6:06 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>, and no Sacramento-office alert covering Amador County stands in the active list — the cold is in the forecast, not in an alert box, this morning. <b>Today:</b> widespread frost before 10 AM, then sunny, high near 45 falling to about 40 in the afternoon, north wind 2 to 6 mph. <b>Tonight:</b> widespread frost, mostly clear, low near 28 rising to about 30 overnight. <b>Wednesday:</b> widespread frost before 9 AM, then sunny, high near 45. <b>Christmas Eve turns:</b> a chance of rain Thursday, rising to rain likely Thursday night — protect pipes, plants and pets through the frost nights before it arrives.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 6:06 AM PT, Dec 22</p></div>
    <div class="item"><p><b>Roads — chain control stands on SR-88 over Carson Pass; the foothill routes themselves carry no restriction at the morning read.</b> Caltrans&#8217; 6:06 AM report for <b>SR-88</b> requires chains on all vehicles except four-wheel-drive with snow tires <b>from Ham&#8217;s Station to 3.5 mi east of Woodfords</b>. The CHP board&#8217;s Amador chain-control posting (5:38 AM) prints <b>no detail lines this morning</b> — its detail panel reads NO DETAILS — so the paper takes the chain picture from Caltrans, as printed here. SR-49, SR-124, SR-104 and SR-26 carry no restriction in the beat (SR-16&#8217;s dense-fog advisory stands on its western stretch, west of the beat; SR-26&#8217;s one-way controlled traffic stands near SR-99, west of the beat, on overnight construction hours through Dec 24). <b>I-80</b> over Donner Summit carries chains in both directions — eastbound from east of Baxter to Truckee, westbound from the Donner Lake Interchange to east of Baxter — with trucks screened for maximum chains and permit loads prohibited. <b>US-50</b> over Echo Summit carries chains from east of Kyburz to Meyers. The full 21-crossing table stands below: <b>seven crossings closed for the winter, ten carrying chain control, two fully open, and two Nevada-side crossings marked check before you go</b> — Fredonyer Pass has come off chain control since yesterday evening.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 6:06–6:07 AM PT, Dec 22 · CHP CAD Traffic — Stockton center, read 6:07 AM PT, Dec 22</p></div>
    <div class="item"><p><b>CHP board — three postings at the morning read.</b> The Stockton center&#8217;s board, updated <b>6:07:16 AM</b>, holds <b>three incidents</b>: the SR-88 / Previtali Rd traffic hazard above (6:02 AM, Amador); a <b>collision with an ambulance en route on SR-26 at N Fine Rd (6:01 AM)</b>, in the Stockton area, west of the beat; and the Amador chain-control posting (5:38 AM, no detail lines printed). Nothing stands in Fiddletown, Plymouth, Sutter Creek, Ione, Drytown or Volcano, and nothing stands on SR-49, SR-124, SR-104 or SR-16 in the beat.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:07 AM PT, Dec 22 (board updated 6:07:16 AM, 3 incidents listed)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:07 AM PT, Dec 22</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('hidden_files/morning-2026-12-22-events.json')) if e.get('slug')}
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 22 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>Christmas week opens with a working Tuesday.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (541 published rows read this morning). Two timed events stand in the beat today — coffee at the Chamber in Jackson this morning and Tapas Tuesday in Plymouth this afternoon — and Jackson&#8217;s two season-long light displays carry the night.</p>\n'
cards=today_intro
for slug in ["coffee-conversations-2026-12-22","tapas-tuesday-krissie-vineyards-2026-12-22","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)
html=sub(r'Community Center doings have a hall of their own — see <a href="#community-center" style="color:var\(--accent\)">At the Fiddletown Community Center</a>, just below — next there: Sweet Sally, Sat Dec 19 at 7:00 PM\.','Community Center doings have a hall of their own — see <a href="#community-center" style="color:var(--accent)">At the Fiddletown Community Center</a>, just below.',html,label="cc note")

week = '''
    <div class="item"><p><b>Wed Dec 23:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed. Jackson&#8217;s season-long light displays run on.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 22</p></div>
    <div class="item"><p><b>Thu Dec 24 — Christmas Eve:</b> <b>Christmas Eve Service</b> at Fiddletown Community Church, 14474 Jibboom Street, Fiddletown, 2:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 22</p></div>
    <div class="item"><p><b>Fri Dec 25 — Christmas Day:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 22</p></div>
    <div class="item"><p><b>Sat Dec 26:</b> <b>Community Observatory Public Viewing Night</b>, Placerville, 7:30 PM · Jackson&#8217;s season-long light displays run on.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 22</p></div>
    <div class="item"><p><b>Sun Dec 27:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 22</p></div>
    <div class="item"><p><b>Mon Dec 28:</b> no dated event in the beat stands in the database for the day yet — Jackson&#8217;s season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 22</p></div>
    <div class="item"><p><b>Tue Dec 29:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · Jackson&#8217;s season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 22</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. The day&#8217;s standing news is in the frost and on the roads — widespread frost this morning and again tonight, a traffic hazard on SR-88 at Previtali Rd, and chain control across the crest, all covered above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 22</p></div>
  '''
html=replace_block(html,"community-wire",wire)

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>Today&#8217;s winery event runs in Today in the Foothills, above:</b> Tapas Tuesday at Krissie Vineyards, Plymouth, 3:00 PM — no additional winery event stands in the database for today.</p><p class="meta">Source: the winery desk · Checked Dec 22</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December (its last were the Oct 30 winemaker dinner and Big Crush); Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 22</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

christmas='''
    <p class="meta" style="margin-bottom:6px">THE SEASON BEYOND THE FOOTHILLS · THE OLD GOLD RUSH TOWNS, ONE LINE EACH · FROM THE GAZETTE&#8217;S EVENTS DATABASE</p>
    <p>The foothills&#8217; own celebrations stay in Today in the Foothills, above. This is the wider ring — how the Gold Rush towns down the Mother Lode and over the ridge are doing Christmas this year.</p>
    <p style="margin-top:6px"><b>The town celebrations wrapped Sun Dec 20</b> — Christmas Town Sonora, Miners Christmas at Columbia and Nevada City&#8217;s Victorian Christmas all closed their seasons with the weekend.</p>
    <p style="margin-top:6px"><b>From Fri Dec 4</b> · <a href="https://railtown1897.org/visit/events/polar"><b>Polar Express at Railtown 1897</b></a> — the Santa train out of Jamestown, 4:30 PM departures on select dates through the season.</p>
    <p style="margin-top:6px"><b>Nightly through Dec 31</b> · Jackson&#8217;s Tunnel of Lights and Great Christmas Light Show carry the foothills&#8217; season — in Today in the Foothills, above.</p>
    <p class="meta" style="margin-top:8px">The full season, town by town, lives in the <a href="https://events.fiddletowngazette.com/">Gold Country events database →</a></p>
  '''
html=replace_block(html,"gold-country-christmas",christmas,tag="section")

history='''
    <div class="hist-hl"><p>⭐ <b>1948: Northern California gets its first television station.</b> The desk dug the record back to 1848, as it does every morning; no Fiddletown or Amador item dated December 22 turned up, so today&#8217;s gold panel carries the California find, said plainly. On <b>December 22, 1948</b>, San Francisco&#8217;s <b>KPIX Channel 5 signed on</b> — the first television station in Northern California and the 49th in the nation — broadcasting from the Mark Hopkins Hotel, with an opening-night lineup that included <i>Howdy Doody</i> and the Bay Area&#8217;s first televised hockey game. The foothills would wait years for a set and a signal; the age of the glowing box in the front room starts, for this half of California, today.</p></div>
    <p><b>1964 — The SR-71 Blackbird makes its first flight at Palmdale (Dec 22)</b> — Lockheed test pilot Robert J. &#8220;Bob&#8221; Gilliland lifts the first SR-71A from Air Force Plant 42 in Palmdale, California — the first flight of the fastest air-breathing crewed aircraft ever flown.</p>
    <p><b>2003 — The San Simeon earthquake (Dec 22)</b> — a magnitude 6.5 earthquake jolts the central California coast; two people are killed in Paso Robles when the 1892 Mastagni Building and its clock tower collapse.</p>
    <p><b>1864 — Sherman offers Savannah to Lincoln (Dec 22)</b> — Union General William Tecumseh Sherman, having reached Savannah, Georgia at the end of his March to the Sea, telegraphs President Abraham Lincoln offering the captured city as a Christmas gift.</p>
    <p><b>1808 — Beethoven&#8217;s marathon concert in Vienna (Dec 22)</b> — Beethoven conducts a single four-hour concert that premieres his Fifth and Sixth Symphonies, his Fourth Piano Concerto, and the Choral Fantasy.</p>
    <p class="meta" style="margin-top:8px">Sources: The California Flyover (Dec 22, 2026 — KPIX sign-on, Dec 22, 1948) · National Museum of the U.S. Air Force via SkyLord Magazine (SR-71 first flight, Dec 22, 1964) · on-this-day entries (Dec 22) · Checked Dec 22, 2026 · Staged in history/2026-12-22.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 21</h2>','<h2>📜 This Day in History — Dec 22</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 37 · Tue Dec 22, 2026</p>
    <h3 style="margin:4px 0 6px">Lake Tahoe Outlet Works and Gatekeepers Cabin</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;The first outlet works were constructed in 1870 by Colonel A.W. Von Schmidt. The stone and timber crib structure soon passed to the Donner Lumber &amp; Boom Co. who continued to regulate, for a fee, the water flow for floatation of logs and, later, power generation. The timber and power helped to shore up the wealth of the Comstock Lode. By 1913, the U.S. Reclamation Service completed the present structure to serve the Newlands Irrigation Project. Contractual flow regulations demanded tending of the gates for which a cabin was built in 1910 to house the gatekeeper. The cabin served until 1968, was destroyed by fire in 1978 and the present cabin was completed in 1981.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=39.166617,-120.143450&amp;q=Lake+Tahoe+Outlet+Works+and+Gatekeepers+Cabin">West Lake Boulevard (SR-89) at the Gatekeeper&#8217;s Log Cabin Museum, William B. Layton Park, 130 West Lake Boulevard, Tahoe City</a> — California Historical Landmark No. 797, mounted at the base of the flagpole. Erected 1981 by the North Lake Tahoe Historical Society and E Clampus Vitus chapters.</p>
    <p>One gatekeeper, one cabin, and the only outlet of the whole lake: whoever tended these gates decided how much of Lake Tahoe ran down the Truckee — first for Comstock-bound logs and power, then for the Newlands Project&#8217;s farms. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/lake-tahoe-outlet-works-and-gatekeepers-cabin.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=143497">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/horace-silver/27820">Horace Silver</a> — <a href="https://music.apple.com/us/album/blowin-the-blues-away/1445889621"><i>Blowin&#8217; the Blues Away</i></a> (1959)</b></p>
    <p>A Tuesday record back at piano-led home base — Silver&#8217;s quintet at its most joyful, with Blue Mitchell and Junior Cook on &#8220;Sister Sadie,&#8221; &#8220;Peace&#8221; and the title track, plus trio cuts &#8220;The St. Vitus Dance&#8221; and &#8220;Melancholy Mood.&#8221; Melody, blues and swing first, recorded by Rudy Van Gelder; Silver&#8217;s piano will glow on the Quests.</p>
    <p class="meta">Music Buddy's pick for Tuesday, December 22, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    '''
html=replace_block(html,"album-of-the-day",album)

star='''
    <figure class="skyfig"><img src="sky/2026-12-22.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn in the south-southwest at 8 PM, the near-full waxing gibbous Moon high in the east"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — in the south-southwest at 8 PM, up all evening. The Moon is a waxing gibbous, about 98% lit and near full, high in the east at 8 PM.</p>
    <p>🌔 <b>Moon:</b> waxing gibbous — about 98% lit. It rose at 3:17 PM today and rides most of the night; it reaches full on Christmas Eve, Thursday Dec 24.</p>
    <p><b>Planets up:</b> Saturn takes the evening — in the south-southwest all night. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable:</b> the Ursid meteors peak around Dec 22–23, though the near-full Moon washes out all but the brightest.</p>
    <p><b>Viewing note (honest):</b> tonight is <b>mostly clear, with widespread frost, low near 28</b> — a genuinely good sky where the frost allows. Dress for the cold and give your eyes the dark.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 22, 2026 · Staged in sky/2026-12-22.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:17 AM · Sunset 4:46 PM — a 9-hour-29-minute day, a minute longer than the solstice day behind us; the days lengthen again from here, a few seconds at a time.</p>
    <p>Moon: waxing gibbous — about 98% lit, near full. It rises at 3:17 PM today and rides most of the night; full Moon falls on Christmas Eve, Thu Dec 24.</p>
    <p>📅 Frost Tuesday in the foothills. Today, Tue Dec 22, the foothills run on PST (standard time) until March. Ahead on the civic clock: Christmas Eve falls Thursday (the Fiddletown Community Church service is at 2 PM, with rain moving in that night), and Christmas Day falls on Friday.</p>
    <p>Day 356 of 2026 · 9 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest stays in full winter shape this evening:.*?</p>','<p>The crest stays in full winter shape this morning, with one crossing off the chain list: <b>seven crossings are closed for the winter, ten carry chain control, two read fully open, and two are marked check before you go</b>. <b>SR-88 over Carson Pass carries chain control</b> — chains required on all vehicles except four-wheel-drive with snow tires, from Ham&#8217;s Station to 3.5 mi east of Woodfords (Caltrans, 6:06 AM today). <b>I-80 over Donner Summit carries chain control in both directions</b> — eastbound from east of Baxter to Truckee, westbound from the Donner Lake Interchange to east of Baxter, trucks screened for maximum chains. <b>US-50 over Echo Summit carries chain control</b> from east of Kyburz to Meyers. Chain control also stands at Morgan, Beckwourth, Yuba, Little Truckee, Brockway, Luther and Conway. <b>Fredonyer Pass has come off chain control</b> — SR-44 reports no restrictions this morning, so the pass reads fully open. SR-4&#8217;s open lower stretch requires chains from Avery to the Mt Reba Turnoff, below the winter closure. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 6:06–6:07 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
rows={
"Morgan Summit":"<b>Chain control</b> — chains or snow tires are required from 4.3 mi west of Mineral to 9 mi east of Mineral, over Morgan Summit (Caltrans, 6:06 AM today)",
"Fredonyer Pass":"<b>Open</b> — SR-44 reports no traffic restrictions this morning (Caltrans, 6:06 AM today); the chain control that stood on the Bogard stretch yesterday evening has lifted",
"Beckwourth Pass":"<b>Chain control</b> — chains or snow tires are required on SR-70 from Blairsden to Portola, and from Vinton to the US-395 junction at Beckwourth Pass (Caltrans, 6:07 AM today)",
"Yuba Pass":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from 7 mi north of Downieville to Yuba Pass Summit, chains or snow tires are required from the summit to the Sierra/Plumas county line, and chains or snow tires from 7.3 mi south of Vinton to Vinton (Caltrans, 6:07 AM today); SR-49&#8217;s foothill stretch in the beat is clear",
"Little Truckee Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-89 from Bliss State Park to Truckee and from Truckee to 11 mi north of Truckee, chains or snow tires are required beyond to the Sierra/Plumas county line, and chains or snow tires from Graeagle to the SR-70 junction (Caltrans, 6:06 AM today)",
"Donner Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels eastbound from 2.1 mi east of Baxter to Truckee and westbound from the Donner Lake Interchange to 2.1 mi east of Baxter; trucks are screened at Applegate (eastbound) and Mogul (westbound) for maximum chains, and permit loads are prohibited (Caltrans, 6:07 AM today)",
"Donner Pass":"<b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)",
"Mount Rose Summit":"<b>Open</b> — last fresh read Fri Dec 11, 12:11 PM (Nevada 511): open, no chain control on SR-431; no fresher NDOT read could be obtained this morning, so the row carries that read with its time stated",
"Brockway Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from Kings Beach to the I-80 junction (Caltrans, 6:07 AM today)",
"Spooner Summit":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Tue Dec 22; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit",
"Daggett Pass":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Tue Dec 22; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted",
"Echo Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from 1.5 mi east of Kyburz to Meyers (Caltrans, 6:07 AM today)",
"Luther Pass":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from Picketts Jct to 2.7 mi south of the US-50 junction (Caltrans, 6:06 AM today)",
"Carson Pass":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from Ham&#8217;s Station to 3.5 mi east of Woodfords (Caltrans, 6:06 AM today); the CHP board&#8217;s Amador chain-control posting stands this morning but prints no detail lines, so this row rests on the Caltrans read",
"Monitor Pass":"<b>Closed</b> — for the winter, from the US 395 junction to the SR-4 junction (Caltrans, 6:06 AM today)",
"Ebbetts Pass":"<b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction (Caltrans, 6:07 AM today); chain control on the open stretch below — chains required except 4-wheel-drive with snow tires from Avery to the Mt Reba Turnoff (Caltrans, 6:07 AM today)",
"Pacific Grade Summit":"<b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 6:07 AM today)",
"Devil&#8217;s Gate Pass":"<b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 (Caltrans, 6:07 AM today); on the Mono side, chains or snow tires are required from 3.8 mi west of the US-395 junction to the junction itself",
"Sonora Pass":"<b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 6:07 AM today)",
"Conway Summit":"<b>Chain control</b> — chains or snow tires are required on US-395 from 7 mi south of Lee Vining to 2 mi north of Lee Vining and from 3 mi north of Bridgeport to 3 mi south of the SR-108 junction, this summit&#8217;s stretch included (Caltrans, 6:07 AM today)",
"Tioga Pass":"<b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 6:07 AM today)",
}
for name,status in rows.items():
    pat=r'(<tr><td><b>'+re.escape(name)+r'</b>.*?<td>[^<]*</td><td>)(.*?)(</td></tr>)'
    blk,n=re.subn(pat, lambda m: m.group(1)+status+m.group(3), blk, count=1, flags=re.S)
    if n==0: raise SystemExit(f"pass row not found: {name}")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Mon Dec 21, 2026, 5:26–5:27 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Tue Dec 22, 2026, 6:06–6:07 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:07 AM today (three postings: the SR-88 / Previtali Rd traffic hazard, the SR-26 / N Fine Rd collision in the Stockton area, and the Amador chain-control posting, which printed no detail lines) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> What do you call a reindeer with no eyes\? …No idea\.</p>','<p><b>Today’s joke:</b> Why are Christmas trees bad at knitting? …They always drop their needles.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday’s riddle: What has a thumb and four fingers, but is not alive\? — Answer: A glove\.</b></p>','<p><b>Yesterday’s riddle: What has a head, a tail, is brown, and has no legs? — Answer: A penny.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What has a head, a tail, is brown, and has no legs\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What has thirteen hearts but no other organs?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
