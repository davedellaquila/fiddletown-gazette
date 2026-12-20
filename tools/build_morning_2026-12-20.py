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

html=sub(r'<meta name="fg-edition" content="2026-12-19-evening">','<meta name="fg-edition" content="2026-12-20-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Sunday, December 20, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌧️ Rain arriving this afternoon in the foothills, high near 58; a Winter Storm Warning stands over the Sierra from 10 AM — 10 to 20 inches above 5,000 feet (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> The storm day: rain reaches the foothills this afternoon, the Winter Storm Warning takes hold over the Sierra at 10 AM — and a full Sunday calendar runs ahead of it, from railbikes and the last Volcano Farmers Market to a cappella in Plymouth and tamales in Volcano <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Today is the day the weekend&#8217;s storm arrives — the foothills get the morning, the Sierra gets the snow, and the calendar is front-loaded before the rain.</p>
<ul class="lead-board">
<li><b>Roads —</b> Caltrans&#8217; 6:02 AM reports carry no restriction on SR-88, SR-49, SR-124, SR-104, SR-26 or SR-16 in the beat. A dense-fog advisory stands on SR-16&#8217;s western stretch (Colusa/Yolo line to the Yolo/Sacramento line), west of the beat.</li>
<li><b>Weather —</b> No alert stands for the Fiddletown point: mostly cloudy this morning, high near 58 falling to about 52 this afternoon, rain after 4 PM (80% chance), south gusts to 35 mph; tonight rain is certain (100%), low near 36, gusts to 37. The Sierra above 3,500 feet is under a <b>Winter Storm Warning, today 10:00 AM through Monday 4:00 PM</b> — 2 to 10 inches above 3,500 feet, 10 to 20 above 5,000, over 2 feet at the higher peaks, winds gusting to 65 mph, the heaviest rates (1 to 3 inches an hour) tonight.</li>
<li><b>CHP —</b> The Stockton board (updated 6:01 AM) holds two incidents, both Stockton-area I-5 maintenance assists (Peltier Rd, 12:30 AM; Monte Diablo Ave, 11:07 PM) — nothing in the beat, and no chain-control posting.</li>
<li><b>Chains —</b> No open crossing carries chain control this morning; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, below its winter closure. Expect crest chain control once today&#8217;s snow arrives.</li>
<li><b>Still ahead today —</b> From the events database below: Amador Rail Explorers at 8, the last Volcano Farmers Market of the year at 9, the Amberley Snyder clinic&#8217;s second day at 10, Wine Tree Farm &amp; Corinne Wines at 11, Christmas A Cappella at Crush Pizzeria at 3, the Tamale Class in Volcano at 4:30, and Darin Sexton and Highway 49 at Feist Wines in Drytown.</li>
<li><b>Tonight —</b> The waxing gibbous Moon, about 85% lit, rose at 1:38 PM — but rain and patchy fog close the sky tonight; tomorrow is the winter solstice.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]
# Zen: NO Dec 20 briefing pick in ~/workspace/briefings/zen-quotes-used.md at build time — carry Dec 19 box forward unchanged per PUBLISHING.md; flagged in report.

safety='''
    <div class="item"><p><b>Winter Storm Warning — the Sierra above 3,500 feet, today 10:00 AM through Monday 4:00 PM.</b> The National Weather Service warning (Sacramento, issued Dec 19, 10:51 AM, still in force at this morning&#8217;s check) covers the Sierra Nevada of El Dorado, Amador, Calaveras and Tuolumne counties above 3,500 feet: <b>2 to 10 inches above 3,500 feet, 10 to 20 inches above 5,000, over 2 feet at the higher peaks</b>, a dusting possible down to 2,000 feet, and southwest winds gusting as high as 65 mph. Snow levels start around 5,000–6,500 feet this morning and lower to 2,000–3,000 feet by Monday morning; the heaviest snow rates — 1 to 3 inches an hour — are expected tonight, and blowing snow could make crest travel very difficult to impossible. <b>Fiddletown itself carries no alert</b> and stays on the rain side: rain this afternoon and tonight, rain likely Monday. Anyone with Sierra travel today or Monday should plan around the storm, not through it.</p><p class="meta">Source: National Weather Service Sacramento — Winter Storm Warning for the Sierra Nevada above 3,500 feet, checked 6:00 AM PT, Dec 20 · NWS forecast for the Fiddletown point (grid STO 66,60)</p></div>
    <div class="item"><p><b>CHP — nothing in the beat on the Stockton board this morning.</b> The board carries two incidents, both Stockton-area freeway maintenance assists on I-5: an assist with construction at the Peltier Rd off-ramp (12:30 AM) and an assist with maintenance at the Monte Diablo Ave off-ramp (11:07 PM). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Drytown or Volcano, nothing stands on SR-49, SR-88, SR-124, SR-104, SR-26 or SR-16 in the beat, and no chain-control posting stands on the board.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:01 AM PT, Dec 20 (board updated 6:01:29 AM)</p></div>
    <div class="item"><p><b>Roads — Caltrans reports no restrictions on SR-88, SR-49, SR-124, SR-104, SR-26 or SR-16 in the beat at the morning read, and no open crossing carries chain control.</b> A dense-fog advisory stands on SR-16 west of the beat (Colusa/Yolo line to the Yolo/Sacramento line), and on the western stretches of I-80 and US-50 — the passes themselves read open. <b>I-80</b> over Donner Summit and <b>US-50</b> over Echo Summit stand open with no restrictions at the passes, as do SR-89 over Luther Pass, SR-267, SR-70 and SR-44. <b>The winter closures hold</b> on SR-4, SR-108, SR-120 and Monitor Pass, and SR-4&#8217;s open lower stretch (Cottage Springs to the Mt Reba Turnoff) still requires chains on all vehicles except four-wheel-drive with snow tires — the crest&#8217;s only chain requirement. The full 21-crossing table stands below — and all of it is expected to change when today&#8217;s snow reaches the crest.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 6:02–6:03 AM PT, Dec 20 · CHP CAD Traffic — Stockton center, read 6:01 AM PT, Dec 20</p></div>
    <div class="item"><p><b>Weather — no alert in effect for Fiddletown; mostly cloudy this morning, rain after 4 PM, high near 58 falling to about 52.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b> — the Winter Storm Warning above covers the Sierra crest, not the foothills. <b>Tonight:</b> rain and patchy fog, low near 36 rising to about 39 overnight, south winds gusting to 37 mph, chance of precipitation 100%. <b>Monday:</b> rain likely before 4 PM, high near 42; Monday night turns mostly clear with widespread frost, low near 28.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 6:00 AM PT, Dec 20</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:01 AM PT, Dec 20</p></div>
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 20 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A storm Sunday, front-loaded.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (541 published rows read this morning). The day starts early and dry: <b>Amador Rail Explorers</b> at 8:00 AM and the <b>last Volcano Farmers Market of the year</b> at 9:00 AM; the <b>Amberley Snyder clinic</b> and <b>Wine Tree Farm &amp; Corinne Wines</b> run their second days; <b>Christmas A Cappella</b> sings at Crush Pizzeria in Plymouth at 3:00 PM; and the <b>Tamale Class</b> gathers in Volcano at 4:30 PM — by then the rain should be arriving, so the morning is the outing window.</p>\n'
cards=today_intro
for slug in ["amador-rail-explorers-2026-12-20","volcano-farmers-market-2026-12-20","amberley-snyder-clinic-ione-2026-12-19","visit-wine-tree-farm-corinne-wines-2026-12-19","christmas-a-cappella-crush-pizzeria-2026","tamale-class-volcano-union-2026-12-20","darin-sexton-highway-49-2026-12-20","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Mon Dec 21:</b> a quiet Monday on the foothills calendar — no dated event in the beat stands in the database for the day; Jackson&#8217;s season-long light displays (the Tunnel of Lights and the Great Christmas Light Show) run on. (The Winter Storm Warning runs to 4:00 PM; Monday night turns clear and frosty, low near 28.)</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 20</p></div>
    <div class="item"><p><b>Tue Dec 22:</b> <b>Coffee &amp; Conversations</b> at the Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 20</p></div>
    <div class="item"><p><b>Wed Dec 23:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 20</p></div>
    <div class="item"><p><b>Thu Dec 24 — Christmas Eve:</b> <b>Christmas Eve Service</b> at Fiddletown Community Church, 14474 Jibboom Street, Fiddletown, 2:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 20</p></div>
    <div class="item"><p><b>Fri Dec 25 — Christmas Day:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 20</p></div>
    <div class="item"><p><b>Sat Dec 26:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 20</p></div>
    <div class="item"><p><b>Sun Dec 27:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 20</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. The day&#8217;s standing notices are scheduled, not posted — the Sierra Winter Storm Warning from 10 AM and the foothills rain arriving this afternoon, both covered above. Today&#8217;s public business is in Today in the Foothills: railbikes at 8, the last Volcano Farmers Market at 9, a cappella at 3 and tamales at 4:30.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 20</p></div>
  '''
html=replace_block(html,"community-wire",wire)

s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Sun Dec 20 — a quiet Sunday for the car desk.</b> No meet or show stands in the events database for today; yesterday&#8217;s Amador Cars &amp; Coffee in Jackson carried the weekend. The season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>Today&#8217;s pours stand in Today in the Foothills.</b> The Wine Tree Farm &amp; Corinne Wines visit and Darin Sexton and Highway 49 at Feist Wines in Drytown carry the day, from the events database. Ahead: Tapas Tuesday at Krissie Vineyards on Tue Dec 22 — in The Week Ahead.</p><p class="meta">Source: the winery desk · Checked Dec 20</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December (its last were the Oct 30 winemaker dinner and Big Crush); Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 20</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

christmas='''
    <p class="meta" style="margin-bottom:6px">THE SEASON BEYOND THE FOOTHILLS · THE OLD GOLD RUSH TOWNS, ONE LINE EACH · FROM THE GAZETTE&#8217;S EVENTS DATABASE</p>
    <p>The foothills&#8217; own celebrations stay in Today in the Foothills, above. This is the wider ring — how the Gold Rush towns down the Mother Lode and over the ridge are doing Christmas this year.</p>
    <p style="margin-top:6px"><b>Wed Nov 25 – TODAY, Sun Dec 20 — the season&#8217;s last day</b> · <a href="http://www.visittuolumne.com/eventdetail/2170/christmas-town-sonora-list-of-events-and-activities"><b>Christmas Town Sonora</b></a> — downtown Sonora turns out for the season: Christmas Tree Lane, Santa&#8217;s Village in Courthouse Park, and the lighting of the Red Church.</p>
    <p style="margin-top:6px"><b>TODAY, Sun Dec 20 — the season&#8217;s last day</b> · <a href="https://events.fiddletowngazette.com/?event=miners-christmas-columbia-2026#/event/miners-christmas-columbia-2026"><b>Miners Christmas</b></a> — Columbia State Historic Park, 12:00 PM.</p>
    <p style="margin-top:6px"><b>TODAY, Sun Dec 20 — the season&#8217;s last</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Nevada City Victorian Christmas</b></a> — downtown Nevada City (Broad &amp; Commercial Streets), 1:30 PM — the season&#8217;s remaining date.</p>
    <p style="margin-top:6px"><b>From Fri Dec 4</b> · <a href="https://railtown1897.org/visit/events/polar"><b>Polar Express at Railtown 1897</b></a> — the Santa train out of Jamestown, 4:30 PM departures on select dates through the season.</p>
    <p class="meta" style="margin-top:8px">The full season, town by town, lives in the <a href="https://events.fiddletowngazette.com/">Gold Country events database →</a></p>
  '''
html=replace_block(html,"gold-country-christmas",christmas,tag="section")

history='''
    <div class="hist-hl"><p>⭐ <b>1849: California gets its first elected governor.</b> The desk dug the record back to 1848, as it does every morning; no Fiddletown or Amador item dated December 20 turned up, so today&#8217;s gold panel carries the California find, said plainly. On <b>December 20, 1849</b>, Peter Hardeman Burnett was sworn in at San Jose as California&#8217;s first elected civilian governor — nine months before statehood. He had been elected on November 13, 1849, in the same vote that adopted the state constitution, beating a field that included John Sutter; that same day the military governor, General Bennet Riley, handed civil authority to the new government, and the first legislature — convened at San Jose since December 15 — set about petitioning Congress for admission, which came on September 9, 1850.</p></div>
    <p><b>1860 — South Carolina secedes (Dec 20)</b> — the first state to leave the Union, four months before Fort Sumter; California, admitted as a free state a decade earlier, would stay — and its gold would help finance the Union cause.</p>
    <p><b>1803 — Louisiana is handed over at New Orleans (Dec 20)</b> — France formally transfers Louisiana to the United States, completing the Louisiana Purchase and setting the stage for the westward migration that reached the California goldfields 45 years later.</p>
    <p><b>1946 — It&#8217;s a Wonderful Life premieres (Dec 20)</b> — Frank Capra&#8217;s film opens in New York to modest business; it went on to become the Christmas standard it remains.</p>
    <p class="meta" style="margin-top:8px">Sources: California Secretary of State — roster of constitutional officeholders (Burnett assumed office Dec 20, 1849) · on-this-day entries (Dec 20) · Checked Dec 20, 2026 · Staged in history/2026-12-20.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 19</h2>','<h2>📜 This Day in History — Dec 20</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 35 · Sun Dec 20, 2026</p>
    <h3 style="margin:4px 0 6px">Truckee&#8217;s Chinatowns</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Between 1867 and 1886, there were two Chinatowns in Truckee. The first Chinatown sprouted up along Jibboom Street. This supported Chinese working as subcontractors for the Central Pacific Railroad building the Transcontinental Railroad. The Old Truckee Jail was built on former Chinese property after a large fire in 1875. After even more fires continually destroyed parts of downtown Truckee, a second Chinatown was planned and developed in 1879. It was located just across the railroad tracks and the Truckee River bridge. In late 1885 and early 1886, an &#8216;economic boycott&#8217; was employed to effectively rid the town of Chinese. The one remaining Chinese structure is the Herb Shop located next to the Truckee River bridge. This plaque recognizes the contributions Chinese made to Truckee&#8217;s viability and sustainability. Chinese businesses supported both the Chinese residents and the rest of Truckee&#8217;s population. Their contributions to Truckee&#8217;s development were made in the face of discrimination and are to be admired. Erected 2024 by Nevada County Historical Landmarks Commission and Truckee-Donner Historical Society.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=39.327967,-120.186850&amp;q=Truckee&#8217;s+Chinatowns">10142 Jibboom Street, Truckee</a> — the marker stands at the intersection of Jibboom Street and Spring Street, outside the Old Truckee Jail, in Nevada County (marker NEV 23-02). (The staged record&#8217;s plaque text was truncated; the desk completed it in full from the marker&#8217;s HMdb page before printing, per the standing rule.)</p>
    <p>A plaque that does two jobs at once: it records where Truckee&#8217;s two Chinatowns stood — and it names, plainly, the boycott that emptied them, and the discrimination the town&#8217;s Chinese railroad workers and merchants built through anyway. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/truckees-chinatowns.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=315434">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-20.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn in the south-southwest at 8 PM, the waxing gibbous Moon high in the southeast"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — in the south-southwest at 8 PM, up all evening. The Moon is a waxing gibbous, about 85% lit, high in the southeast at 8 PM.</p>
    <p>🌔 <b>Moon:</b> waxing gibbous — about 85% lit. It rose at 1:38 PM today and rides most of the night (moonset 3:27 AM).</p>
    <p><b>Planets up:</b> Saturn takes the evening — in the south-southwest all night. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable — tomorrow is the winter solstice:</b> Monday, Dec 21 brings the year&#8217;s shortest day in the foothills; the Ursid meteors peak around Dec 21–22, though the bright Moon would wash them out in any case.</p>
    <p><b>Viewing note (honest):</b> tonight brings <b>rain (100% chance) and patchy fog, low near 36</b> — no viewing tonight. The chart shows what would be up behind the storm; the sky reopens Monday night, clear and frosty.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 20, 2026 · Staged in sky/2026-12-20.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:16 AM · Sunset 4:45 PM — a 9-hour-29-minute day, at the shortest stretch of the year; the winter solstice falls tomorrow, Mon Dec 21.</p>
    <p>Moon: waxing gibbous — about 85% lit. It rose at 1:38 PM today and rides most of the night (moonset 3:27 AM).</p>
    <p>📅 A storm Sunday in the foothills. Today, Sun Dec 20, the foothills run on PST (standard time) until March. Ahead on the civic clock: the Winter Storm Warning covers the Sierra today 10 AM–Mon 4 PM, the last Volcano Farmers Market of the year runs this morning, the solstice falls tomorrow, and Christmas Day falls on Friday.</p>
    <p>Day 354 of 2026 · 11 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/bob-marley-the-wailers/3174628">Bob Marley &amp; The Wailers</a> — <a href="https://music.apple.com/us/album/kaya-remastered-2013/1440818212"><i>Kaya</i></a> (1978)</b></p>
    <p>A Sunday record from Dave&#8217;s roots-reggae shelf — Marley at his sunniest and most unhurried, with &#8220;Easy Skanking,&#8221; &#8220;Is This Love&#8221; and &#8220;Sun Is Shining.&#8221; Warm melodies over a rhythm section that breathes; the sub will carry the basslines while the Quests float the harmonies.</p>
    <p class="meta">Music Buddy's pick for Sunday, December 20, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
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
blk=sub(r'<p>The crest reads the same winter shape this evening:.*?</p>','<p>The crest reads the same winter shape this morning: <b>twelve crossings read fully open, seven are closed for the winter, and two are marked check before you go</b>. <b>SR-88 over Carson Pass stands open with no restrictions reported</b> — Caltrans&#8217; 6:02 AM report carries no restriction — and no open crossing carries chain control; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, Cottage Springs to the Mt Reba Turnoff, below the winter closure — the crest&#8217;s only chain requirement. I-80 runs open at Donner Summit and US-50 open at Echo Summit this morning. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. All of that is expected to change today: the Winter Storm Warning (Safety Wire) brings 10 to 20 inches above 5,000 feet from 10 AM through Monday, and chain control on the crest should be expected. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 6:02–6:03 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
blk=blk.replace('(Caltrans, 5:27 PM today)','(Caltrans, 6:02 AM today)')
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Sat Dec 19, 2026, 5:27 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Sun Dec 20, 2026, 6:02–6:03 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:01 AM today (two incidents, both Stockton-area I-5 maintenance assists, none in the beat, no chain-control posting) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source line")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> What does a gingerbread man put on his bed\? …A cookie sheet\.</p>','<p><b>Today’s joke:</b> What do snowmen eat for breakfast? …Snowflakes.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What can fill a room without taking up any space\? — Answer: Light\.</b></p>','<p><b>Yesterday’s riddle: What has hands but cannot clap? — Answer: A clock.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What has hands but cannot clap\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What gets wetter the more it dries?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
