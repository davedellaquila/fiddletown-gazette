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

html=sub(r'<meta name="fg-edition" content="2026-12-28-evening">','<meta name="fg-edition" content="2026-12-29-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 5:30 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Tuesday, December 29, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌧️💨 Storm day in the foothills — rain all day, high near 49, with the High Wind Warning in force from 1 PM (gusts 50–60 mph) and the Flood Watch through Friday night; SR-88 is at R-2 chain control, Dew Drop to Silver Lake, with the Carson Spur open (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Tuesday: the storm arrives — rain all day, a High Wind Warning from 1 PM, chains back across the crest, and Tapas Tuesday pours in Plymouth this afternoon <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Tuesday morning in the foothills, and the week&#8217;s weather is here. Rain stands at 100% today, the High Wind Warning takes hold at 1 PM, and the crest has chained up again overnight — ten crossings carry chain control this morning, SR-88 among them.</p>
<ul class="lead-board">
<li><b>Roads —</b> Caltrans&#8217; 5:29 AM reports: <b>SR-88 is at R-2 chain control from Dew Drop to Silver Lake</b> — chains required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels — and the <b>Carson Spur is open</b> again (CHP, 4:31 AM) after last night&#8217;s avalanche-control closure. SR-49, SR-124, SR-104 and SR-26 carry no restriction in the beat. Over the crest, <b>I-80 over Donner Summit and US-50 over Echo Summit both carry chain control</b> this morning.</li>
<li><b>Weather —</b> The <b>High Wind Warning</b> runs <b>today 1 PM through Wednesday 7 PM</b>: south winds 20 to 30 mph with <b>gusts 50 to 60 mph</b>, strongest tonight into early Wednesday, on saturated soils — downed trees and power lines and widespread outages are possible. The <b>Flood Watch</b> runs today through late Friday night (ends Sat Jan 2, 4:00 AM). <b>Today:</b> rain, high near 49 falling to about 47, gusts to 48 mph. <b>Tonight:</b> rain, then showers and thunderstorms, low near 43, gusts to 52 mph, with 2 to 3 inches of new rain possible.</li>
<li><b>CHP —</b> The Stockton board (updated 5:29 AM) lists three postings: the standing Amador/Calaveras chain-control posting, a solo-vehicle collision at New York Ranch Rd / China Graveyard Rd in the Amador area (3:34 AM; fire crews helped both occupants out of the vehicle, which had gone off the roadway into a ditch), and a no-injury collision at SR-4 / S Hewitt Rd in the Stockton area.</li>
<li><b>Chains —</b> Chain control now stands on <b>ten crossings</b> — Morgan Summit, Fredonyer Pass, Beckwourth Pass, Yuba Pass, Little Truckee Summit, Donner Summit, Echo Summit, Luther Pass, Carson Pass and Conway Summit. Seven crossings are closed for the winter, two read open, and two Nevada-side crossings are marked check before you go.</li>
<li><b>Still ahead today —</b> From the events database below: <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM, leads the day, and the season-long light displays (Jackson&#8217;s Tunnel of Lights and Great Christmas Light Show, Sutter Creek&#8217;s Miracle on Main) run through New Year&#8217;s Eve.</li>
<li><b>Tonight —</b> The Moon is a waning gibbous, 60% lit, rising at 11:49 PM; Saturn rides high in the southwest early — but tonight is a storm night, and no viewing is expected.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

# Zen: Dec 29 pick absent at build start AND at the final check (log's last entry is Dec 28, Zhaozhou).
# Flagged carry: keep the Dec 28 saying, refresh the reflection to Tuesday wording.
zen='''<p style="font-size:19px;font-style:italic">&#8220;The oak tree in the garden.&#8221;</p> <p>A monk asked Zhaozhou for the deepest meaning of the teaching &#8212; why the patriarch came from the west &#8212; and the master answered with the tree standing right there in the courtyard. No doctrine, no far-off secret: the answer was the ordinary thing in front of him all along, rooted and plain to see. A good word for a stormy Tuesday in the foothills: before looking far away for what the day means, look at what is already standing in your own garden. (Carried over for this morning &#8212; today&#8217;s saying had not landed when this edition went to press.)</p> <p class="meta">— Zhaozhou · From the Zen Master — Sayings archive</p>'''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>The High Wind Warning takes hold at 1 PM today, and the Flood Watch stands through Friday night.</b> NWS Sacramento&#8217;s <b>High Wind Warning</b> (issued <b>11:11 AM yesterday</b>) covers western Amador County and the Central Motherlode from <b>1:00 PM today, Tue Dec 29, through 7:00 PM Wednesday, Dec 30</b>: <b>south winds 20 to 30 mph with gusts 50 to 60 mph expected</b>, strongest tonight into early Wednesday morning — damaging winds on saturated soils increase the risk of downed trees and power lines, widespread power outages are possible, unsecured holiday decorations are at risk, and travel will be difficult for high-profile vehicles. The <b>Flood Watch</b> (issued <b>10:26 AM yesterday</b>) runs <b>today through late Friday night, ending Sat Jan 2 at 4:00 AM</b>: a prolonged period of moderate to heavy rainfall may flood rivers, creeks, streams and low-lying and flood-prone locations; creeks and streams may rise out of their banks, low-water crossings may be flooded, and storm drains and ditches may clog with debris. The safety banner at the top of this page carries both in full, and the desk updates them every edition while they develop. <b>Today:</b> rain, chance 100%, high near 49, gusts to 48 mph. <b>Tonight:</b> rain, then showers and thunderstorms, 2 to 3 inches of new rain possible, gusts to 52 mph.</p><p class="meta">Source: National Weather Service Sacramento — High Wind Warning issued 11:11 AM PT, Dec 28 (in effect Tue Dec 29 1:00 PM – Wed Dec 30 7:00 PM) · Flood Watch issued 10:26 AM PT, Dec 28 (in effect Tue Dec 29 – Sat Jan 2, 4:00 AM) · NWS alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 5:29 AM PT, Dec 29</p></div>
    <div class="item"><p><b>Roads — SR-88 is at R-2 chain control, Dew Drop to Silver Lake, and the Carson Spur is open again.</b> Caltrans&#8217; 5:29 AM report lists <b>chains required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from Dew Drop to Silver Lake</b> on SR-88; CHP&#8217;s chain-control posting adds that the controlled stretch runs <b>Dew Drop to Crystal Springs</b> (posted 11:13 PM yesterday) and that the <b>Carson Spur reopened at 4:31 AM</b>, after its 12:37 AM closure for avalanche control. <b>SR-49, SR-124, SR-104 and SR-26 carry no traffic restrictions in the beat.</b> Over the crest the chains are back: <b>I-80 over Donner Summit</b> (chains required Baxter to Truckee, both directions; trucks screened both ways, maximum chains required), <b>US-50 over Echo Summit</b> (chains required Pollock Pines to Meyers), and chain control at Morgan Summit, Fredonyer Pass, Beckwourth Pass, Yuba Pass, Little Truckee Summit, Luther Pass and Conway Summit besides. The full 21-crossing table stands below: <b>seven crossings closed, ten carrying chain control, two open, and two Nevada-side crossings marked check before you go</b>. SR-16&#8217;s dense-fog advisory stands on its northern stretch, west of the beat.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 5:29 AM PT, Dec 29 · CHP CAD Traffic — Stockton center, read 5:29 AM PT, Dec 29</p></div>
    <div class="item"><p><b>CHP board — three postings at the morning read; one collision stands in the Amador area.</b> The Stockton center&#8217;s board, updated <b>5:29:21 AM</b>, lists <b>three incidents</b>: the standing chain-control posting for Amador/Calaveras (7:47 PM yesterday — its latest notes read &#8220;CARSON SPUR IS OPEN&#8221; at 4:31 AM and &#8220;SR88 - R2 DEW DROP TO CRYSTAL SPRINGS&#8221; at 11:13 PM); a <b>solo-vehicle traffic collision with unknown injuries at New York Ranch Rd / China Graveyard Rd</b> (3:34 AM, Amador area) — the vehicle went off the roadway into a ditch/culvert, fire crews helped both occupants out safely, a tow was requested, and a road sign and pole are down; and a no-injury collision at SR-4 / S Hewitt Rd in the Stockton area (5:07 AM). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Drytown or Volcano, and nothing stands on SR-49, SR-124, SR-104 or SR-26 in the beat.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:29 AM PT, Dec 29 (board updated 5:29:21 AM, 3 incidents listed)</p></div>
    <div class="item"><p><b>Weather — rain all day today, a storm night tonight, and a wet week ahead.</b> <b>Today:</b> rain, mostly cloudy, high near 49 falling to about 47 in the afternoon, south-southeast wind 7 to 18 mph gusting to 48, precipitation chance 100%, a half to three quarters of an inch of new rain possible. <b>Tonight:</b> rain before 4 AM, then showers and thunderstorms, low near 43 rising to about 49 overnight, wind 18 to 22 mph gusting to 52, 2 to 3 inches of new rain possible. <b>Wednesday:</b> showers and thunderstorms, high near 51, gusts to 46. Rain runs through New Year&#8217;s Day on the current forecast, easing Saturday.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 5:29 AM PT, Dec 29</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 5:29 AM PT, Dec 29</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('hidden_files/morning-2026-12-29-events.json')) if e.get('slug')}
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 29 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>Tuesday in the foothills.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (547 published rows read this morning). One timed event stands in the beat today — Tapas Tuesday in Plymouth this afternoon — and the season-long light displays carry the rest of the day, running through New Year&#8217;s Eve.</p>\n'
cards=today_intro
for slug in ["tapas-tuesday-krissie-vineyards-2026-12-29","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026","miracle-on-main-hotel-sutter-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Wed Dec 30:</b> <b>Amador All Stars</b> at Feist Wines, Drytown, 5:00 PM · the season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 29</p></div>
    <div class="item"><p><b>Thu Dec 31:</b> <b>New Year&#8217;s Eve at Hotel Sutter: Midnight in Paris</b>, Sutter Creek, 4:00 PM · <b>New Year&#8217;s Eve Dinner at Taste</b>, Plymouth · the season-long light displays close their season tonight.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 29</p></div>
    <div class="item"><p><b>Fri Jan 1:</b> no dated event in the beat stands in the database for New Year&#8217;s Day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 29</p></div>
    <div class="item"><p><b>Sat Jan 2:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 29</p></div>
    <div class="item"><p><b>Sun Jan 3:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 29</p></div>
    <div class="item"><p><b>Mon Jan 4:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 29</p></div>
    <div class="item"><p><b>Tue Jan 5:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 29</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. This morning&#8217;s standing news is the storm itself — rain all day, the High Wind Warning from 1 PM and the Flood Watch through Friday night — and SR-88&#8217;s R-2 chain control, all covered above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 29</p></div>
  '''
html=replace_block(html,"community-wire",wire)

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>Tapas Tuesday at Krissie Vineyards, Plymouth — today, Tue Dec 29, 3:00–7:00 PM:</b> the winery&#8217;s weekly tradition — a fresh menu of small plates made for sharing, with wines by the glass or bottle, at the estate on Shenandoah Road. (In Today in the Foothills, above; the winery desk flags it here as the week&#8217;s pouring event — in a storm, call ahead.)</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 29</p></div>
    <div class="item"><p><b>C.G. Di Arie, Shenandoah School Road:</b> the tasting room is <b>closed New Year&#8217;s Day (Fri Jan 1)</b>, a Friday it would normally pour; it pours again Jan 2–3. (Regular pattern: Fri–Mon, 11 AM–4:30 PM.)</p><p class="meta">Source: hours posted at the winery, photographed Dec 24 &#183; also on the winery&#8217;s Places record</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December; Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 29</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

history='''
    <div class="hist-hl"><p>⭐ <b>1913: Hollywood&#8217;s first feature film starts shooting.</b> The desk dug the record back to 1848, as it does every morning, and today the find is California&#8217;s: on <b>December 29, 1913</b>, Cecil B. DeMille and Oscar Apfel began filming <i>The Squaw Man</i> in and around a barn in the small town of Hollywood, California — the first feature-length film made there. Released in 1914, its success helped draw the young film industry to Southern California for good. No in-beat (Amador/Fiddletown) item for Dec 29 turned up in the dig, and the desk says so plainly.</p></div>
    <p><b>1845 — Texas joins the Union (Dec 29)</b> — Texas is admitted as the 28th state, two years before California&#8217;s own Bear Flag winter.</p>
    <p><b>1890 — Wounded Knee (Dec 29)</b> — the U.S. Army kills about 300 Lakota at Wounded Knee, South Dakota — the last large-scale armed conflict of the American Indian Wars.</p>
    <p><b>1835 — the Treaty of New Echota (Dec 29)</b> — U.S. representatives and a minority Cherokee faction sign the treaty ceding Cherokee lands in the Southeast — the legal pretext for the Trail of Tears removals that followed.</p>
    <p><b>1940 — the &#8220;Arsenal of Democracy&#8221; (Dec 29)</b> — President Franklin D. Roosevelt&#8217;s fireside chat urges Americans to become the great arsenal of democracy for Britain&#8217;s fight against Nazi Germany.</p>
    <p><b>2024 — Jimmy Carter dies at 100 (Dec 29)</b> — the 39th president, and the longest-lived in American history, dies at his home in Plains, Georgia.</p>
    <p class="meta" style="margin-top:8px">Sources: KLFD / standard references — &#8220;Today in History: December 29&#8221; (DeMille begins filming <i>The Squaw Man</i>, Dec 29, 1913; Texas statehood, Dec 29, 1845; Wounded Knee, Dec 29, 1890; Treaty of New Echota, Dec 29, 1835) · Heartfelt History / standard references (Roosevelt&#8217;s Arsenal of Democracy chat, Dec 29, 1940; Jimmy Carter&#8217;s death, Dec 29, 2024) · Checked Dec 29, 2026 · Staged in history/2026-12-29.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 28</h2>','<h2>📜 This Day in History — Dec 29</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 44 · Tue Dec 29, 2026</p>
    <h3 style="margin:4px 0 6px">Crescent City Hotel and Hall — Coloma, El Dorado County</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;The Crescent City Hotel was one of Coloma&#8217;s finest. Hugh Plant purchased the hotel in 1854 and turned it into a popular theater which helped the miners relax and forget their hard work in the &#8220;diggings.&#8221; Many well-known performers of the day entertained here. Today, a local theater group calls itself the &#8220;Coloma Crescent Players&#8221; in memory of the historic theater and still performs today. Erected by California Department of Parks &amp; Recreation.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.800667,-120.891567&amp;q=Crescent+City+Hotel+and+Hall">At the intersection of Coloma Road (California Route 49) and Mt Murphy Road, Coloma</a> — on the right when traveling south on Coloma Road; a resin marker mounted to a metal stand on the Gold Discovery Loop Trail, in Marshall Gold Discovery State Historic Park — the park that guards the site of Marshall&#8217;s 1848 gold discovery, a few minutes&#8217; walk from where the Gold Rush began.</p>
    <p>The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/crescent-city-hotel-and-hall.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=215205">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-29.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the southwest at 8 PM, Jupiter rising later in the evening, the waning gibbous Moon rising at 11:49 PM"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the southwest at 8 PM, up all evening. Jupiter rises in the east later in the evening, and the Moon, a waning gibbous 60% lit, follows it up at 11:49 PM.</p>
    <p>🌕 <b>Moon:</b> waning gibbous — about 60% lit. It set at 11:05 AM today, rises at 11:49 PM tonight and rides the rest of the night.</p>
    <p><b>Planets up:</b> Saturn takes the early evening, high in the southwest. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable:</b> a waning Moon leaving the early evening dark — in a clear week Saturn and Jupiter would own the night; tonight the storm has other plans (below).</p>
    <p><b>Viewing note (honest):</b> tonight is <b>rain, then showers and thunderstorms, low near 43, with gusts to 52 mph</b> (NWS) — a storm night; no viewing is expected. The chart shows what would be up; the sky will not show it.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 29, 2026 · Staged in sky/2026-12-29.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:19 AM · Sunset 4:50 PM — a 9-hour-31-minute day, a minute longer than the year&#8217;s shortest stretch.</p>
    <p>Moon: waning gibbous — about 60% lit. It set at 11:05 AM today and rises at 11:49 PM tonight, riding the rest of the night.</p>
    <p>📅 Tuesday in the foothills. Today, Tue Dec 29, the foothills run on PST (standard time) until March. Ahead on the civic clock: the High Wind Warning runs today 1 PM through Wednesday evening, the Flood Watch through late Friday night, Tapas Tuesday pours at Krissie Vineyards this afternoon, and New Year&#8217;s Eve falls Thursday, Dec 31.</p>
    <p>Day 363 of 2026 · 2 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''<!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/bonobo/416281071">Bonobo</a> — <a href="https://music.apple.com/us/album/days-to-come/416319613"><i>Days to Come</i></a> (2006)</b></p>
    <p>A Tuesday record from Dave&#8217;s flow-jazz shelf — Bonobo&#8217;s Simon Green folding jazz, funk and soul into one unhurried groove, with Bajka singing on the title track, &#8220;Between the Lines&#8221; and &#8220;Nightlite,&#8221; and Fink on &#8220;If You Stayed Over.&#8221; Warm, melodic downtempo made for deep listening; the Quests will float every string and voice while the sub carries the pulse underneath.</p>
    <p class="meta">Music Buddy's pick for Tuesday, December 29, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->'''
html=sub(r'<!-- ALBUM:BEGIN.*?<!-- ALBUM:END -->',album,html,flags=re.S,label="album")

# Sierra passes — fresh Dec 29 morning reads (Caltrans 5:29 AM)
s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest reshuffles at evening:.*?</p>','<p>The crest chains up again this morning: <b>seven crossings are closed, ten carry chain control, two read open, and two are marked check before you go</b>. <b>SR-88 over Carson Pass is at R-2 chain control, Dew Drop to Silver Lake</b> (Caltrans, 5:29 AM today), with the Carson Spur open again per CHP. <b>I-80 over Donner Summit and US-50 over Echo Summit both carry chain control</b>, as do Morgan Summit, Fredonyer Pass, Beckwourth Pass (chains or snow tires on the Quincy–Blairsden stretch), Yuba Pass, Little Truckee Summit, Luther Pass and Conway Summit. SR-89 is also closed for snow from Emerald Bay to Bliss Park, on Tahoe&#8217;s west shore. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. SR-267 over Brockway Summit reads open, and SR-28 along Tahoe&#8217;s north shore carries no restriction this morning. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 5:29 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
T="5:29 AM today"
rows={
"Morgan Summit":f"<b>Chain control</b> — chains or snow tires are required on SR-36 from 6.6 mi west of Westwood to Mineral, and chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from Mineral to 9 mi east of Mineral, over the summit (Caltrans, {T})",
"Fredonyer Pass":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-36 from 6 mi east of Westwood to 5.1 mi west of Susanville, over the pass, and chains or snow tires are required on SR-44 from Viola to 8 mi west of Old Station, over Eskimo Hill on the approach (Caltrans, {T})",
"Beckwourth Pass":f"<b>Chain control</b> — chains or snow tires are required on SR-70 from 7 mi east of Quincy to Blairsden and from 8 mi west of Blairsden to Beckwourth, over the pass (Caltrans, {T}); the rock-slide closure west of the pass stands lifted",
"Yuba Pass":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-49 from near Downieville to Yuba Pass Summit, and chains or snow tires are required from Sattley to the Sierra/Plumas Co line (Caltrans, {T})",
"Little Truckee Summit":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-89 from Bliss State Park to Sugar Pine, from Truckee to 12.2 mi north of Truckee, over the summit, and from Sierraville to Sattley, with chains or snow tires from 12.2 mi north of Truckee to Sierraville (Caltrans, {T}); SR-89 is also closed for snow from Emerald Bay to Bliss Park",
"Donner Summit":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on I-80 from 2.1 mi east of Baxter to Truckee eastbound and from Truckee to 2.1 mi east of Baxter westbound (Caltrans, {T}); trucks are screened at Applegate and Mogul and must carry maximum chains, and all westbound trucks stop at the Nyack brake check",
"Donner Pass":"<b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)",
"Mount Rose Summit":"<b>Open</b> — last fresh read Fri Dec 11, 12:11 PM (Nevada 511): open, no chain control on SR-431; no fresher NDOT read could be obtained this morning, so the row carries that read with its time stated",
"Brockway Summit":f"<b>Open</b> — SR-267 reports no traffic restrictions at the morning read (Caltrans, {T}); SR-28 along the north shore likewise reports no restrictions this morning",
"Spooner Summit":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Tue Dec 29; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit",
"Daggett Pass":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Tue Dec 29; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted",
"Echo Summit":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on US-50 from Pollock Pines to Meyers, over the summit (Caltrans, {T})",
"Luther Pass":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-89 from Picketts Jct to 2.7 mi south of the US-50 junction, over the pass (Caltrans, {T})",
"Carson Pass":f"<b>Chain control — R-2</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-88 from Dew Drop to Silver Lake (Caltrans, {T}); CHP&#8217;s posting lists the controlled stretch as Dew Drop to Crystal Springs and confirms the Carson Spur is open (4:31 AM today)",
"Monitor Pass":"<b>Closed</b> — for the winter (seasonal closure, carried with its basis stated: today&#8217;s SR-89 central report prints no line for the pass segment, and the pass stands in its winter closure between the SR-4 and US-395 junctions)",
"Ebbetts Pass":f"<b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction (Caltrans, {T}); below the closure, chains are required from 1 mi east of Arnold to the Mt Reba turnoff",
"Pacific Grade Summit":f"<b>Closed</b> — for the winter, same SR-4 closure (Caltrans, {T})",
"Devil&#8217;s Gate Pass":f"<b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 (Caltrans, {T}); below the closure on the Mono side, chains or snow tires are required from 3.8 mi west of the US-395 junction to the junction, and on the Tuolumne side chains are required from 1 mi west of Long Barn to 7.2 mi east of Strawberry",
"Sonora Pass":f"<b>Closed</b> — for the winter, same SR-108 closure (Caltrans, {T})",
"Conway Summit":f"<b>Chain control</b> — chains or snow tires are required on US-395 from 1 mi south of the SR-203 junction to 26 mi south of the Nevada State line and from 17 mi south of the state line to the line, the Mono County stretches over and either side of the summit (Caltrans, {T})",
"Tioga Pass":f"<b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, {T})",
}
for name,status in rows.items():
    pat=r'(<tr><td><b>'+re.escape(name)+r'</b>.*?<td>[^<]*</td><td>)(.*?)(</td></tr>)'
    blk,n=re.subn(pat, lambda m: m.group(1)+status+m.group(3), blk, count=1, flags=re.S)
    if n==0: raise SystemExit(f"pass row not found: {name}")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Tue Dec 29, 2026, 5:29 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 5:29 AM today (three incidents, one of them the standing Amador/Calaveras chain-control posting) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> Why do cows wear bells\? …Because their horns don’t work\.</p>','<p><b>Today’s joke:</b> Why did the bicycle fall over? …Because it was two-tired.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday’s riddle: What goes up but never comes down\? — Answer: Your age\.</b></p>','<p><b>Yesterday’s riddle: What has a bottom at the top? — Answer: Your legs.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What has a bottom at the top\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What can you catch, but never throw?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
