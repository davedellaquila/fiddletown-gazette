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

html=sub(r'<meta name="fg-edition" content="2026-12-27-evening">','<meta name="fg-edition" content="2026-12-28-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 5:30 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Monday, December 28, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌧️ Rain returns this afternoon in the foothills — rain after 1 PM, high near 59 falling to the 40s; SR-88 is open with no restrictions over Carson Pass, and High Wind + Flood Watches stand for Tue afternoon onward (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Monday: rain returns after 1 PM — the crest runs open with chains left at just three crossings, and a High Wind Watch and a Flood Watch stand for Tuesday afternoon through the New Year <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Monday morning in the foothills, in the calm before the next system. The crest has let go almost entirely — chains are left at just three crossings — and down here the morning runs mostly cloudy before rain arrives after 1 PM and settles in for the week, under watches that begin Tuesday afternoon.</p>
<ul class="lead-board">
<li><b>Roads —</b> Caltrans&#8217; 5:28 AM reports: <b>SR-88 carries no traffic restrictions over Carson Pass</b>, and SR-49, SR-124, SR-104 and SR-26 carry no restriction in the beat. <b>US-50 over Echo Summit reads open</b> — yesterday evening&#8217;s chain control there is gone — and I-80 over Donner Summit and SR-267 over Brockway Summit read open. SR-16&#8217;s dense-fog advisory stands on its northern stretch, west of the beat.</li>
<li><b>Weather —</b> Two watches stand for the Fiddletown point, both from Tuesday afternoon: a <b>High Wind Watch</b> (through Wednesday evening; southeast winds 25 to 40 mph, gusts to 60 possible, on saturated soils) and a <b>Flood Watch</b> (through late Friday night, ending Sat Jan 2 at 4:00 AM; excessive rainfall possible). <b>Today:</b> mostly cloudy, then <b>rain after 1 PM, chance 100%</b>, high near 59 falling to about 48 in the afternoon, south-southeast wind around 10 mph gusting to 28. <b>Tonight:</b> rain, low near 41.</li>
<li><b>CHP —</b> The Stockton board (updated 5:29 AM) lists three postings — the standing Amador/Calaveras chain-control posting (its notes confirm the Carson Spur is open and that there is no more chain control on SR-4), a traffic hazard at French Camp Rd / S El Dorado St and defective traffic signals at N Cardinal Ave / SR-26, both in the Stockton area — none in the beat towns.</li>
<li><b>Chains —</b> Chain control now stands on <b>three crossings</b> — Fredonyer Pass, Little Truckee Summit and Conway Summit — plus SR-28 along Tahoe&#8217;s north shore and the Mono-side stretch of SR-108 below its winter closure. Eight crossings are closed for the winter or by the SR-70 rock slide, eight read open, and two Nevada-side crossings are marked check before you go.</li>
<li><b>Still ahead today —</b> From the events database below: no timed event stands in the beat today — the season-long light displays (Jackson&#8217;s Tunnel of Lights and Great Christmas Light Show, Sutter Creek&#8217;s Miracle on Main) carry the day through New Year&#8217;s Eve, and Tapas Tuesday at Krissie Vineyards leads the week tomorrow.</li>
<li><b>Tonight —</b> The Moon is a waning gibbous, 71% lit, rising at 10:42 PM; Saturn rides high in the southwest early — but rain and cloud make this a poor viewing night.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

# Zen: Dec 28 pick absent at build start (log's last entry is Dec 27, Linji).
# Flagged carry: keep the Dec 27 saying, refresh the reflection to Monday wording.
zen='''<p style="font-size:19px;font-style:italic">&#8220;If you meet the Buddha, kill the Buddha.&#8221;</p> <p>Linji&#8217;s saying sounds violent and means the opposite. Whatever you meet on the road &#8212; a fixed idea of how things ought to be, even a holy one &#8212; becomes a screen between you and what is actually in front of you if you cling to it. Let the picture go, and meet the thing itself. A fitting word for a gray Monday with rain on the way: meet the week as it arrives, not as the calendar said it would look. (Carried over for this morning &#8212; today&#8217;s saying had not landed when this edition went to press.)</p> <p class="meta">— Linji · From the Zen Master — Sayings archive</p>'''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Two watches stand for Tuesday afternoon onward — High Wind and Flood — and rain returns today.</b> NWS Sacramento&#8217;s <b>High Wind Watch</b> (reissued <b>2:49 PM yesterday</b>) covers the Motherlode and western Amador County from <b>Tuesday afternoon, Dec 29, through Wednesday evening, Dec 30</b>: <b>southeast winds 25 to 40 mph with gusts up to 60 mph possible</b>, strongest Tuesday night into midday Wednesday — damaging winds on saturated soils could blow down trees and power lines, widespread power outages are possible, and unsecured holiday decorations are at risk. The <b>Flood Watch</b> (issued <b>9:02 AM yesterday</b>) runs <b>Tuesday afternoon through late Friday night, ending Sat Jan 2 at 4:00 AM</b>: a prolonged period of moderate to heavy rainfall may flood rivers, creeks, streams and low-lying and flood-prone locations; creeks and streams may rise out of their banks, low-water crossings may be flooded, and storm drains and ditches may clog with debris. The safety banner at the top of this page carries both watches in full, and the desk updates them every edition while they develop. Ahead of them, <b>rain returns today after 1 PM</b> (chance 100%).</p><p class="meta">Source: National Weather Service Sacramento — High Wind Watch reissued 2:49 PM PT, Dec 27 (in effect Tue Dec 29 afternoon – Wed Dec 30 evening) · Flood Watch issued 9:02 AM PT, Dec 27 (in effect Tue Dec 29 afternoon – Sat Jan 2, 4:00 AM) · NWS alerts for the Fiddletown point (grid STO 66,60), checked 5:28 AM PT, Dec 28</p></div>
    <div class="item"><p><b>Roads — SR-88 is open with no restrictions over Carson Pass, and every foothill route in the beat reads clear.</b> Caltrans&#8217; 5:28 AM reports carry <b>no traffic restrictions</b> for SR-88, SR-49, SR-124, SR-104 or SR-26. <b>US-50 over Echo Summit reads open</b> — the chain control that stood there yesterday evening is lifted — and <b>I-80 over Donner Summit is open</b> with no chain control (westbound trucks still stop at the Nyack brake check). Chain control remains at <b>three crossings</b> — Fredonyer Pass, Little Truckee Summit and Conway Summit — plus SR-28 along Tahoe&#8217;s north shore. SR-16&#8217;s dense-fog advisory stands from the Colusa/Yolo county line to the Yolo/Sacramento county line, west of the beat. The full 21-crossing table stands below: <b>eight crossings closed, three carrying chain control, eight open, and two Nevada-side crossings marked check before you go</b>.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 5:28–5:29 AM PT, Dec 28 · CHP CAD Traffic — Stockton center, read 5:29 AM PT, Dec 28</p></div>
    <div class="item"><p><b>CHP board — three postings at the morning read; none stands in the beat towns.</b> The Stockton center&#8217;s board, updated <b>5:29:31 AM</b>, lists <b>three incidents</b>: the standing chain-control posting for Amador/Calaveras (4:39 AM yesterday — its detail notes read &#8220;SPUR IS OPEN&#8221; and &#8220;NO MORE CHAIN CONTROL ON SR4&#8221;), a traffic hazard at French Camp Rd / S El Dorado St in the Stockton area (5:26 AM), and defective traffic signals at N Cardinal Ave / SR-26 in the Stockton area (5:04 AM). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Drytown or Volcano, and nothing stands on SR-49, SR-88, SR-124, SR-104 or SR-26 in the beat.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:29 AM PT, Dec 28 (board updated 5:29:31 AM, 3 incidents listed)</p></div>
    <div class="item"><p><b>Weather — mostly cloudy this morning, rain after 1 PM, and a wet week ahead.</b> <b>Today:</b> mostly cloudy, then rain after 1 PM, high near 59 falling to about 48 in the afternoon, south-southeast wind around 10 mph with gusts as high as 28 mph, precipitation chance 100%. <b>Tonight:</b> rain, low near 41 rising to about 43 overnight, gusts to 20 mph. <b>Tuesday:</b> rain, high near 48, gusts to 40 mph — the watches take hold. Rain and showers, with thunderstorms possible, run through New Year&#8217;s Day on the current forecast.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 5:28 AM PT, Dec 28</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 5:29 AM PT, Dec 28</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('hidden_files/morning-2026-12-28-events.json')) if e.get('slug')}
def esc(t):
    return (t or '').replace('&','&amp;').replace('’','&#8217;').replace('‘','&#8216;').replace('“','&#8220;').replace('”','&#8221;').replace('–','&#8211;')
def fmt_time(t):
    if not t: return "All day"
    t=str(t)
    if ':' not in t: return esc(t)
    h=int(t[:2]); m=t[3:5]; ap="AM" if h<12 else "PM"; h12=h%12 or 12
    return f"{h12}:{m} {ap}"
def card(e):
    slug=e.get('slug'); name=esc(e['name']); venue=esc(e['location']); host=esc(e.get('host_org') or 'host not named in the record')
    desc=esc((e.get('short_description') or e.get('description') or '').strip())
    if len(desc)>260: desc=desc[:257].rsplit(' ',1)[0]+'…'
    time=fmt_time(e.get('start_time'))
    mq=venue.replace(' ','+').replace(',','%2C').replace('&','%26')
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 28 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>Monday in the foothills.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (547 published rows read this morning). No timed event stands in the beat today — the season-long light displays carry the day, running through New Year&#8217;s Eve.</p>\n'
cards=today_intro
for slug in ["tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026","miracle-on-main-hotel-sutter-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Tue Dec 29:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · the season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 28</p></div>
    <div class="item"><p><b>Wed Dec 30:</b> <b>Amador All Stars</b> at Feist Wines, Drytown, 5:00 PM · the season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 28</p></div>
    <div class="item"><p><b>Thu Dec 31:</b> <b>New Year&#8217;s Eve at Hotel Sutter: Midnight in Paris</b>, Sutter Creek, 4:00 PM · <b>New Year&#8217;s Eve Dinner at Taste</b>, Plymouth · the season-long light displays close their season tonight.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 28</p></div>
    <div class="item"><p><b>Fri Jan 1:</b> no dated event in the beat stands in the database for New Year&#8217;s Day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 28</p></div>
    <div class="item"><p><b>Sat Jan 2:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 28</p></div>
    <div class="item"><p><b>Sun Jan 3:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 28</p></div>
    <div class="item"><p><b>Mon Jan 4:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 28</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. This morning&#8217;s standing news is the returning rain — due after 1 PM today — and the High Wind and Flood Watches posted for Tuesday afternoon onward, both covered above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 28</p></div>
  '''
html=replace_block(html,"community-wire",wire)

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>Tapas Tuesday at Krissie Vineyards, Plymouth — tomorrow, Tue Dec 29, 3:00–7:00 PM:</b> the winery&#8217;s weekly tradition — a fresh menu of small plates made for sharing, with wines by the glass or bottle, at the estate on Shenandoah Road. (In The Week Ahead, above; the winery desk flags it here as the week&#8217;s first pouring event.)</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 28</p></div>
    <div class="item"><p><b>C.G. Di Arie, Shenandoah School Road:</b> the tasting room poured its last holiday session yesterday and is <b>closed New Year&#8217;s Day (Fri Jan 1)</b>, a Friday it would normally pour; it pours again Jan 2–3. (Regular pattern: Fri–Mon, 11 AM–4:30 PM.)</p><p class="meta">Source: hours posted at the winery, photographed Dec 24 &#183; also on the winery&#8217;s Places record</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December; Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 28</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

history='''
    <div class="hist-hl"><p>⭐ <b>1902: the trans-Pacific cable comes ashore at San Francisco.</b> The desk dug the record back to 1848, as it does every morning, and today the find is California&#8217;s: on <b>December 28, 1902</b>, the trans-Pacific telegraph cable linking Hawaii to the United States landed at Ocean Beach in San Francisco, near the Cliff House — met by a large crowd, dignitaries and a brass band. It was the first leg of the line that would tie California directly across the Pacific by wire. No in-beat (Amador/Fiddletown) item for Dec 28 turned up in the dig, and the desk says so plainly; the Sierra&#8217;s own Dec 28 entry belongs to the Donner winter of 1846, when the snowbound camps at the lake were in the third week of the ordeal this paper followed day by day over Christmas.</p></div>
    <p><b>1912 — Muni&#8217;s first streetcars (Dec 28)</b> — the first municipally owned streetcars in the United States begin operation in San Francisco — the start of Muni.</p>
    <p><b>1973 — endangered species protections (Dec 28)</b> — California&#8217;s Endangered Species Act passes, broadening protection for plants and animals listed as threatened or endangered; the federal Endangered Species Act is signed the same day.</p>
    <p><b>1846 — Iowa becomes a state (Dec 28)</b> — Iowa joins the Union as the 29th state, two days after the Donner Party&#8217;s rescuers-to-be were themselves snowbound on this paper&#8217;s watershed.</p>
    <p><b>1895 — the movies begin, and the X-ray is announced (Dec 28)</b> — the Lumière brothers hold the first commercial public film screening in Paris; the same day, Wilhelm Röntgen submits the paper announcing his discovery of X-rays.</p>
    <p><b>1832 — a vice president resigns (Dec 28)</b> — John C. Calhoun resigns as Vice President of the United States, the first to do so, amid the nullification crisis.</p>
    <p class="meta" style="margin-top:8px">Sources: This Week in California History — &#8220;December 28&#8221; (trans-Pacific cable, 1902; Muni streetcars, 1912; California Endangered Species Act, 1973) · Britannica / standard references (Iowa statehood, Dec 28, 1846; Lumière screening and Röntgen&#8217;s announcement, Dec 28, 1895; Calhoun&#8217;s resignation, Dec 28, 1832) · Checked Dec 28, 2026 · Staged in history/2026-12-28.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 27</h2>','<h2>📜 This Day in History — Dec 28</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 43 · Mon Dec 28, 2026</p>
    <h3 style="margin:4px 0 6px">Mountain House — Sierra County</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Near this point stood the locally famous inn built by Dan T. Cole in 1860. By 1890 the three-story roadhouse contained 16 lodging rooms, a dining and dance hall, bar, post office and telegraph station. A division point for the towns of Downieville, Goodyears Bar, and Forest City on the Henness Pass Road, its blacksmith and two barns provided hay for teams and fresh horses for stage companies. The inn was torn down in the 1920&#8217;s, when the construction of Highway 49 in the canyon below led to the route&#8217;s decline.&#8221;</blockquote>
    <p><b>The story behind the marker —</b> Mountain House was a stage division point on the Henness Pass Road, the great wagon and stage route over the Sierra north of Donner: fresh horses, hay, a blacksmith, a post office and a telegraph station under one three-story roof. When Highway 49 was built in the canyon below in the 1920s, traffic left the old road, the inn came down, and the marker — erected in 2000 by E Clampus Vitus, Major William Downie Chapter No. 1849 — is what stands in its place.</p>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=39.49995,-120.8904&amp;q=Mountain+House">At the intersection of Mountain House Road and Henness Pass Road, near Goodyears Bar</a> — on the right when traveling north on Mountain House Road. An E Clampus Vitus marker in Sierra County.</p>
    <p>The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/mountain-house.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=65960">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-28.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the southwest at 8 PM, Jupiter rising in the east around 9 PM, the waning gibbous Moon rising at 10:42 PM"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the southwest at 8 PM, up all evening. Jupiter rises in the east around 9 PM, and the Moon, a waning gibbous 71% lit, follows it up at 10:42 PM.</p>
    <p>🌕 <b>Moon:</b> waning gibbous — about 71% lit. It set at 10:39 AM today, rises at 10:42 PM tonight and rides the rest of the night.</p>
    <p><b>Planets up:</b> Saturn takes the early evening, high in the southwest. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable:</b> a waning Moon leaving the early evening dark — in a clear week Saturn and Jupiter would own the night; tonight the weather has other plans (below).</p>
    <p><b>Viewing note (honest):</b> tonight is <b>rain, low near 41</b> (NWS), on the heels of rain arriving this afternoon — cloud and rain make this a poor viewing night. The chart shows what would be up; the sky, most likely, will not show it.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 28, 2026 · Staged in sky/2026-12-28.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:19 AM · Sunset 4:49 PM — a 9-hour-30-minute day, holding at the year&#8217;s shortest stretch.</p>
    <p>Moon: waning gibbous — about 71% lit. It set at 10:39 AM today and rises at 10:42 PM tonight, riding the rest of the night.</p>
    <p>📅 Monday in the foothills. Today, Mon Dec 28, the foothills run on PST (standard time) until March. Ahead on the civic clock: rain returns this afternoon, the High Wind and Flood Watches run Tuesday afternoon onward (the Flood Watch through late Friday night), Tapas Tuesday pours at Krissie Vineyards tomorrow, and New Year&#8217;s Eve falls Thursday, Dec 31.</p>
    <p>Day 362 of 2026 · 3 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''<!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/bill-evans-trio/151188147">Bill Evans Trio</a> — <a href="https://music.apple.com/us/album/everybody-digs-bill-evans-mono-mix-remastered-2024/1739704562"><i>Everybody Digs Bill Evans</i></a> (1959)</b></p>
    <p>A Monday record back at piano-trio home base — Evans just after his first stint with Miles Davis, with Sam Jones and Philly Joe Jones on &#8220;Minority,&#8221; &#8220;Night and Day&#8221; and &#8220;Oleo,&#8221; and alone for the hushed solo &#8220;Peace Piece.&#8221; Melody and touch first; the Quests will put every nuance of his piano right in the room.</p>
    <p class="meta">Music Buddy's pick for Monday, December 28, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->'''
html=sub(r'<!-- ALBUM:BEGIN.*?<!-- ALBUM:END -->',album,html,flags=re.S,label="album")

# Sierra passes — fresh Dec 28 morning reads
s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest lets go this morning:.*?</p>|<p>The crest.*?</p>','<p>The crest holds its evening release this morning: <b>eight crossings are closed, three carry chain control, eight read open, and two are marked check before you go</b>. <b>SR-88 over Carson Pass carries no traffic restrictions</b> (Caltrans, 5:28 AM today), <b>US-50 over Echo Summit reads open</b> — yesterday evening&#8217;s chain control there is lifted — and I-80 over Donner Summit, SR-267 over Brockway Summit, SR-49 over Yuba Pass, SR-89 over Luther Pass and SR-36 over Morgan Summit all read open. Chain control stands at Fredonyer Pass (SR-36/SR-44), Little Truckee Summit (SR-89) and Conway Summit (US-395), plus SR-28 along Tahoe&#8217;s north shore and the Mono-side stretch of SR-108 below its winter closure. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road, and SR-70&#8217;s rock-slide closure stands west of Beckwourth Pass. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 5:28–5:29 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
T="5:28 AM today"
rows={
"Morgan Summit":f"<b>Open</b> — SR-36 carries no chain line on the Mineral climb at the morning read (Caltrans, {T}); its only chain line is east toward Susanville, on the Fredonyer approach",
"Fredonyer Pass":f"<b>Chain control</b> — chains or snow tires are required on SR-36 from 5.1 mi west of Susanville to 3 mi west of the US-395 junction, and on SR-44 from Viola to 8 mi west of Old Station, over Eskimo Hill on the approach to the pass (Caltrans, {T})",
"Beckwourth Pass":"<b>Closed west of the pass</b> — SR-70 remains CLOSED from Jarbo Gap to the Greenville Wye for a rock slide (Caltrans, 5:29 AM today); no chain line stands over the pass itself in this morning&#8217;s report",
"Yuba Pass":f"<b>Open</b> — SR-49 reports no traffic restrictions in either its central or northern area at the morning read (Caltrans, {T})",
"Little Truckee Summit":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on SR-89 from Bliss State Park to Sierraville, from 2 mi north of Truckee to 12.2 mi north of Truckee, over the summit, and from Sierraville to Sattley (Caltrans, {T}); SR-28 along Tahoe&#8217;s north shore also carries chains, Tahoe City to the Nevada line",
"Donner Summit":f"<b>Open</b> — I-80 carries no chain control over the summit at the morning read (Caltrans, {T}); all westbound trucks stop at the Nyack brake check",
"Donner Pass":"<b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)",
"Mount Rose Summit":"<b>Open</b> — last fresh read Fri Dec 11, 12:11 PM (Nevada 511): open, no chain control on SR-431; no fresher NDOT read could be obtained this morning, so the row carries that read with its time stated",
"Brockway Summit":f"<b>Open</b> — SR-267 reports no traffic restrictions at the morning read (Caltrans, {T}); SR-28 along the north shore carries chain control from Tahoe City to the Nevada line",
"Spooner Summit":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Mon Dec 28; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit",
"Daggett Pass":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Mon Dec 28; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted",
"Echo Summit":f"<b>Open</b> — US-50 reports no traffic restrictions at the morning read (Caltrans, {T}) — yesterday evening&#8217;s chain control is lifted",
"Luther Pass":f"<b>Open</b> — SR-89&#8217;s central report lists no traffic restrictions at the morning read (Caltrans, {T})",
"Carson Pass":f"<b>Open</b> — SR-88 reports no traffic restrictions at the morning read (Caltrans, {T}); the Carson Spur is open per CHP&#8217;s chain-control notes",
"Monitor Pass":"<b>Closed</b> — for the winter (seasonal closure, carried with its basis stated: today&#8217;s SR-89 central report prints no line for the pass segment, and the pass stands in its winter closure between the SR-4 and US-395 junctions)",
"Ebbetts Pass":f"<b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction (Caltrans, {T}); no chain line stands on the open stretch below this morning",
"Pacific Grade Summit":f"<b>Closed</b> — for the winter, same SR-4 closure (Caltrans, {T})",
"Devil&#8217;s Gate Pass":f"<b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 (Caltrans, {T}); below the closure on the Mono side, chains or snow tires are required from 3.8 mi west of the US-395 junction to the junction",
"Sonora Pass":f"<b>Closed</b> — for the winter, same SR-108 closure (Caltrans, {T})",
"Conway Summit":f"<b>Chain control</b> — chains or snow tires are required on US-395 from 8 mi north of the SR-203 junction to the SR-158 junctions, from north of Bridgeport to 26 mi south of the Nevada State line, and from 20 mi south of the Nevada State line to 3 mi south of the SR-108 junction — the Mono County stretches over and either side of the summit (Caltrans, {T})",
"Tioga Pass":f"<b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, {T}); chains or snow tires are required from the US-395 junction to 5 mi east of the junction",
}
for name,status in rows.items():
    pat=r'(<tr><td><b>'+re.escape(name)+r'</b>.*?<td>[^<]*</td><td>)(.*?)(</td></tr>)'
    blk,n=re.subn(pat, lambda m: m.group(1)+status+m.group(3), blk, count=1, flags=re.S)
    if n==0: raise SystemExit(f"pass row not found: {name}")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Sun Dec 27, 2026,.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Mon Dec 28, 2026, 5:28–5:29 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 5:29 AM today (three incidents, one of them the standing Amador/Calaveras chain-control posting; no beat-town incidents) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> What did one wall say to the other wall\? …I’ll meet you at the corner\.</p>','<p><b>Today’s joke:</b> Why did the scarecrow win an award? …Because he was outstanding in his field.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday’s riddle: What has words but never speaks\? — Answer: A book\.</b></p>','<p><b>Yesterday’s riddle: What goes up but never comes down? — Answer: Your age.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What goes up but never comes down\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What has a face and two hands but no arms or legs?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
