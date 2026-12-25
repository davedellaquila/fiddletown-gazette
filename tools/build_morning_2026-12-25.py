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

html=sub(r'<meta name="fg-edition" content="2026-12-24-evening">','<meta name="fg-edition" content="2026-12-25-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 5:30 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Friday, December 25, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ⛈️ Winter Storm Warning in force for the Sierra above 4,000 ft through Sun 10 AM — chain control now on NINE crossings, including SR-88 from 9 mi east of Pine Grove to east of Woodfords (R-2); Christmas Day in the foothills turns mostly sunny, high near 52, after early rain (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Christmas Day: the storm has reached the crest — chain control stands on nine crossings, SR-88 chained from east of Pine Grove over Carson Pass, while the foothills dry out to a mostly sunny Christmas <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Christmas morning in the foothills, and the storm that was promised all week is doing its work where it was promised — up high. Overnight the chain lines went up across the crest; down here, the rain eases before breakfast, the fog burns off, and Christmas Day turns mostly sunny. Merry Christmas from the desk.</p>
<ul class="lead-board">
<li><b>Roads —</b> Caltrans&#8217; 5:29 AM reports carry no restriction on SR-49, SR-124, SR-104 or SR-26 in the beat — but <b>SR-88 is under chain control (R-2) from 9 mi east of Pine Grove to 3.5 mi east of Woodfords</b>: chains required on all vehicles except 4-wheel-drive with snow tires, straight over Carson Pass.</li>
<li><b>Weather —</b> No alert stands for the Fiddletown point. Today: a chance of rain before 7 AM, patchy fog mid-morning, then mostly sunny, high near 52. Tonight mostly cloudy, low near 42, rain possible after 1 AM; Saturday brings rain and thunderstorms. The Sierra above 4,000 feet remains under a <b>Winter Storm Warning through Sunday 10 AM</b> — 1 to 3 feet of snow above 5,000 feet.</li>
<li><b>CHP —</b> The Stockton board (updated 5:29 AM) lists two incidents — a mud/rock report on SR-4 at Horseshoe Ln in the San Andreas area and a traffic hazard at SR-88 / SR-12 in the Stockton area — neither in the beat, and no chain-control postings on the board.</li>
<li><b>Chains —</b> Chain control now stands on <b>nine crossings</b> — Morgan Summit, Fredonyer Pass, Beckwourth Pass, Little Truckee Summit, Donner Summit, Brockway Summit, Echo Summit, Luther Pass and Carson Pass — plus the open lower stretches of SR-4 and SR-108 below their winter closures. Only Yuba Pass and Conway Summit read fully open among the California crossings.</li>
<li><b>Today —</b> From the events database below: Saloon 1848 in Jackson pours from noon on Christmas Day, and Jackson&#8217;s light displays and Sutter Creek&#8217;s Miracle on Main carry the night; Columbia&#8217;s Christmas Dinner at the City Hotel stands in Christmas in the Gold Country.</li>
<li><b>Tonight —</b> The Moon is a waning gibbous, 95% lit, rising at 7:01 PM; Saturn rides high in the southwest early, but Christmas night turns mostly cloudy — viewing is a gamble in the early gaps.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]
# Zen: NO Dec 25 pick in zen-quotes-used.md at build start or final check — carry Dec 24 saying forward; flagged in report + catch-up job created.
html=sub(r'A Christmas Eve saying, and a working one\.','A Christmas Day saying, and a working one — carried over for Christmas morning.',html,label="zen weekday")

safety='''
    <div class="item"><p><b>Winter Storm Warning — IN FORCE for the Sierra above 4,000 feet through Sunday 10 AM, and the crest is now chained end to end.</b> The National Weather Service Sacramento warning (issued <b>11:00 AM Thu Dec 24</b>): total snow accumulations of <b>1 to 3 feet above 5,000 feet and up to 1 foot between 4,000 and 5,000 feet</b> through Sunday morning, minor accumulations possible down to 3,500 feet, southwest winds gusting as high as <b>60 mph</b>, snowfall rates of 1 to 2 inches per hour at times, and travel very difficult to impossible at times over the holiday. A companion Reno package keeps the Tahoe side under warnings and advisories through Saturday night. <b>Fiddletown itself carries no alert</b> — the foothill picture is early rain giving way to a mostly sunny Christmas Day, high near 52. If the crest is in your Christmas, go chained, go early, and expect the lines to move as the snow deepens. The desk updates this item every edition while the storm develops.</p><p class="meta">Source: National Weather Service Sacramento — Winter Storm Warning, issued 11:00 AM PT, Dec 24 (in force Thu Dec 24, 4:00 PM – Sun Dec 27, 10:00 AM PT) · NWS Reno — Winter Storm Warning / Winter Weather Advisory package for the Tahoe area, issued 1:44 AM PT, Dec 25 · NWS alerts for the Fiddletown point (grid STO 66,60), checked 5:27 AM PT, Dec 25 — no alert in effect for the point itself</p></div>
    <div class="item"><p><b>Roads — SR-88 is chained from east of Pine Grove over Carson Pass; the rest of the beat runs clear, and chain control now stands on nine crossings.</b> Caltrans&#8217; 5:29 AM reports: <b>SR-88</b> requires chains on all vehicles except 4-wheel-drive vehicles with snow tires from <b>9 mi east of Pine Grove (Amador Co) to 3.5 mi east of Woodfords (Alpine Co)</b> — the R-2 requirement, over Carson Pass itself. <b>I-80</b> requires the same from east of Gold Run / Colfax to the Nevada state line over Donner Summit, with trucks screened and double-trailer rigs held; <b>US-50</b> requires the same from west of Kyburz to Meyers over Echo Summit. <b>SR-49</b> reports no restrictions in either stretch, so Yuba Pass is open, and SR-124, SR-104 and SR-26 carry no restriction in the beat; SR-16&#8217;s dense-fog advisory stands west of the beat. Chain control also stands at Morgan Summit and Fredonyer Pass (SR-36 / SR-44), Beckwourth Pass (chains or snow tires, SR-70), Little Truckee Summit and Luther Pass (SR-89) and Brockway Summit (SR-267), plus the open lower stretches of SR-4 and SR-108 below their winter closures. The full 21-crossing table stands below: <b>seven crossings closed for the winter, nine carrying chain control, two fully open, Mount Rose open on its last fresh read, and two Nevada-side crossings marked check before you go</b>.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 5:29 AM PT, Dec 25 · CHP CAD Traffic — Stockton center, read 5:29 AM PT, Dec 25</p></div>
    <div class="item"><p><b>CHP board — two postings at the morning read; neither stands in the beat.</b> The Stockton center&#8217;s board, updated <b>5:29:22 AM</b>, lists <b>two incidents</b>: a mud/dirt/rock report on SR-4 at Horseshoe Ln in the San Andreas area (5:22 AM, unit assigned) and a traffic hazard at SR-88 / SR-12 eastbound, just east of the SR-12 junction in the Stockton area (5:01 AM — a person reported standing in the roadway; unit en route). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Drytown or Volcano, nothing stands on SR-49, SR-124, SR-104 or SR-16 in the beat, and there are <b>no chain-control postings on the CHP board</b> — the chain lines above are Caltrans&#8217;.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:29 AM PT, Dec 25 (board updated 5:29:22 AM, 2 incidents listed)</p></div>
    <div class="item"><p><b>Weather — no alert in effect for the Fiddletown point; early rain, then a mostly sunny Christmas Day, high near 52.</b> At the morning check (5:27 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b> — the Winter Storm Warning above covers the Sierra crest. <b>Today:</b> a chance of rain before 7 AM, patchy fog between 8 and 9 AM, then mostly sunny, high near 52 falling to about 48 in the afternoon, south-southeast wind 2 to 13 mph gusting to 25. <b>Tonight:</b> mostly cloudy, low near 42, a chance of rain after 1 AM, gusts to 32 mph. <b>Saturday:</b> rain and thunderstorms, high near 49, gusts to 36 — the wettest day of the holiday stretch.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 5:27 AM PT, Dec 25</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 5:29 AM PT, Dec 25</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('hidden_files/morning-2026-12-25-events.json')) if e.get('slug')}
def esc(t):
    return (t or '').replace('&','&amp;').replace('’','&#8217;').replace('‘','&#8216;').replace('“','&#8220;').replace('”','&#8221;').replace('–','&#8211;')
def fmt_time(t):
    if not t: return "All day"
    t=str(t); h=int(t[:2]); m=t[3:5]; ap="AM" if h<12 else "PM"; h12=h%12 or 12
    return f"{h12}:{m} {ap}"
def card(e):
    slug=e.get('slug'); name=esc(e['name']); venue=esc(e['location']); host=esc(e.get('host_org') or 'host not named in the record')
    desc=esc((e.get('short_description') or e.get('description') or '').strip())
    if len(desc)>260: desc=desc[:257].rsplit(' ',1)[0]+'…'
    time=fmt_time(e.get('start_time'))
    mq=venue.replace(' ','+').replace(',','%2C').replace('&','%26')
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 25 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>Christmas Day in the foothills.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (546 published rows read this morning). Christmas Day is a quiet one on the calendar, as it should be: one timed opening stands in the beat — Saloon 1848 in Jackson, pouring from noon — and the season-long displays carry the night.</p>\n'
cards=today_intro
for slug in ["saloon-1848-open-christmas-eve-and-christmas-day-2026","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026","miracle-on-main-hotel-sutter-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Fri Dec 25 — Christmas Day:</b> <b>Saloon 1848 — Open Christmas Eve &amp; Christmas Day</b>, Jackson, from 12:00 PM · the season-long light displays run on. (Columbia&#8217;s Christmas Dinner at the City Hotel stands in Christmas in the Gold Country, below.)</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 25</p></div>
    <div class="item"><p><b>Sat Dec 26:</b> <b>Community Observatory Public Viewing Night</b>, Placerville, 7:30 PM · the season-long light displays run on.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 25</p></div>
    <div class="item"><p><b>Sun Dec 27:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 25</p></div>
    <div class="item"><p><b>Mon Dec 28:</b> no dated event in the beat stands in the database for the day yet — Jackson&#8217;s season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 25</p></div>
    <div class="item"><p><b>Tue Dec 29:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · the season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 25</p></div>
    <div class="item"><p><b>Wed Dec 30:</b> <b>Amador All Stars</b> at Feist Wines, Drytown, 5:00 PM · the season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 25</p></div>
    <div class="item"><p><b>Thu Dec 31:</b> <b>New Year&#8217;s Eve Dinner at Taste</b>, Plymouth · the season-long light displays close their season tonight.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 25</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. Christmas morning&#8217;s standing news is the chained crest, the clearing foothill sky, and the day itself — all covered above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 25</p></div>
  '''
html=replace_block(html,"community-wire",wire)

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>C.G. Di Arie, Shenandoah School Road &#8212; holiday hours:</b> the tasting room is <b>closed today, Christmas Day (Fri Dec 25)</b>, and again <b>New Year&#8217;s Day (Fri Jan 1)</b> &#8212; both Fridays it would normally pour. It pours <b>Sat&#8211;Sun Dec 26&#8211;27 and Jan 2&#8211;3, 11 AM&#8211;4:30 PM</b>, with complimentary tastings in the tasting room across the open holiday days. (Regular pattern: Fri&#8211;Mon, 11 AM&#8211;4:30 PM.)</p><p class="meta">Source: hours posted at the winery, photographed Dec 24 &#183; also on the winery&#8217;s Places record</p></div>
    <div class="item"><p><b>No winery event stands in the database for today</b> — the next one is Tapas Tuesday at Krissie Vineyards, Plymouth, Tue Dec 29 at 3:00 PM (in The Week Ahead, above).</p><p class="meta">Source: the winery desk · Checked Dec 25</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December; Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 25</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

history='''
    <div class="hist-hl"><p>⭐ <b>1849: the first ball in Sacramento County is held on Christmas Day — at Mormon Island, in the gold country.</b> The desk dug the record back to 1848, as it does every morning, and today the find is a Christmas one. Mormon Island, on the south fork of the American River, was where members of the Mormon Battalion made the first major gold strike after Coloma in March 1848; the town that grew there passed 2,500 people by 1853, with four hotels and an express office. And on <b>Christmas Day, 1849</b> — the Gold Rush&#8217;s first Christmas — Mormon Island held what the state&#8217;s landmark record calls plainly <b>the first ball in Sacramento County</b>: a dance, in a mining camp, on Christmas night, a year and a half after the gold was found. The town itself is gone — it lies under Folsom Lake — but the ball stands in the record.</p></div>
    <p><b>1776 — Washington crosses the Delaware on Christmas night (Dec 25)</b> — 250 years ago tonight, George Washington leads 2,400 soldiers across the ice-choked Delaware River in a storm, marches nine miles through the snow, and surprises the Hessian garrison at Trenton at dawn — the victory that saves the Revolution. The 250th anniversary of the crossing falls tonight.</p>
    <p><b>1066 — William the Conqueror is crowned (Dec 25)</b> — on Christmas Day at Westminster Abbey, William of Normandy is crowned King of England, two months after Hastings.</p>
    <p><b>1642 — Isaac Newton is born (Dec 25, Old Style)</b> — Isaac Newton is born on Christmas Day at Woolsthorpe, Lincolnshire, by the Julian calendar then in use in England.</p>
    <p><b>1991 — Gorbachev resigns; the Soviet Union ends (Dec 25)</b> — Mikhail Gorbachev resigns as president of the USSR on Christmas Day; the Soviet flag comes down over the Kremlin that evening, and the union dissolves the next day.</p>
    <p class="meta" style="margin-top:8px">Sources: California Office of Historic Preservation — landmark No. 569, Mormon Island (&#8220;The first ball in Sacramento County was held here on December 25, 1849&#8221;) · White House / Washington Crossing Historic Park (the Delaware crossing, Christmas night 1776; 250th anniversary Dec 25, 2026) · Britannica (1066 coronation; Newton, b. Dec 25, 1642 Old Style; Gorbachev resignation, Dec 25, 1991) · Checked Dec 25, 2026 · Staged in history/2026-12-25.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 24</h2>','<h2>📜 This Day in History — Dec 25</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 40 · Fri Dec 25, 2026</p>
    <h3 style="margin:4px 0 6px">Lakeside Beach History</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Lakeside Park was once the Washoe Indians&#8217; favorite location for their &#8216;love feasts&#8217; or fandangos. In 1860 a Fish Market and Landing was located where Lakeside Marina is today. The fish were used at Lapham&#8217;s Stateline Hotel, and most likely sold to wagon trains. The wooden remains from Lapham&#8217;s Landing can be seen in the photo from 1910 as can the Lakeside Steamship pier in the background. The picture on the right is Lakeside Marina today. The hotel was called the &#8216;Stateline&#8217; Hotel since the Stateline between California and Nevada ran through the structure in the 1860s. In the 1890s the Stateline was relocated about 2000 feet to the North, where it remains today. Across the wagon trail (now Highway 50) from the hotel stood a barn and horse change station that serviced the freighter teams and stage lines. The Pony Express trail ran between the hotel and barn in 1860 and 1861. After the hotel burned down in the 1870s Marion Hill and E.E. &#8216;Starvation&#8217; Smith rebuilt the hotel and named it &#8216;Lakeside House&#8217; which operated well into the 1900s. Lakeside Pier extended off what is now Lakeside Beach. The steamers which brought freight and passengers from the North end of Tahoe landed there regularly as you can see in the picture. The old wooden pilings can still be seen in the water outside the metal breakwater off the beach. In 1909, Lakeside Park became the first subdivision at South Lake Tahoe, selling parcels of property for campsites and eventually to build a cabin. Some of the cabins built in the 1920s are still standing today and owned by the families of those who came here on the steamship and bought their property. At that time the property was selling for $75 a parcel ($10 down and small monthly payments). Getting to Lakeside was said to be easy as only the last 61 miles from Placerville was dirt road and there was a road from Carson City built on the outside of Cave Rock.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.960267,-119.950267&amp;q=Lakeside+Beach+History">On Lakeshore Boulevard south of Stateline Avenue, South Lake Tahoe</a> — on the left when traveling north; the metal marker is mounted to the restrooms on the beach. An interpretive marker in El Dorado County.</p>
    <p>A beach with a whole frontier folded into it: a Washoe gathering place, an 1860 fish landing, a hotel the state line ran through, the Pony Express passing between hotel and barn — and then, in 1909, Tahoe&#8217;s first subdivision at $75 a parcel. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/lakeside-beach-history.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=227672">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-25.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the southwest at 8 PM, the waning gibbous Moon rising in the east"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the southwest at 8 PM, up all evening. The Moon, a waning gibbous 95% lit, rises at 7:01 PM in the east.</p>
    <p>🌕 <b>Moon:</b> waning gibbous — about 95% lit. It rises at 7:01 PM today and rides most of the night, setting at 9:40 AM tomorrow.</p>
    <p><b>Planets up:</b> Saturn takes the early evening, high in the southwest. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable:</b> a bright, near-full Moon over Christmas night; no meteor shower competes with it this week.</p>
    <p><b>Viewing note (honest):</b> Christmas night turns <b>mostly cloudy, low near 42, with a chance of rain after 1 AM and gusts to 32 mph</b> — take Saturn and the Moon in any early gap; after midnight the clouds and the rain chance close in.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 25, 2026 · Staged in sky/2026-12-25.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:18 AM · Sunset 4:47 PM — a 9-hour-29-minute day, a minute longer than the solstice-week floor; the lengthening has begun, a minute at a time.</p>
    <p>Moon: waning gibbous — about 95% lit. It rises at 7:01 PM today and rides most of the night, setting at 9:40 AM tomorrow.</p>
    <p>📅 Christmas Day in the foothills. Today, Fri Dec 25, the foothills run on PST (standard time) until March. Ahead on the civic clock: the Winter Storm Warning over the Sierra runs through Sunday 10 AM, Saloon 1848 in Jackson pours from noon today, and New Year&#8217;s Eve falls Thursday, Dec 31.</p>
    <p>Day 359 of 2026 · 6 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest is at its easiest of the season this evening.*?</p>','<p>The crest has changed overnight — the storm is on it: <b>seven crossings are closed for the winter, nine carry chain control, two read fully open, Mount Rose stands open on its last fresh read, and two are marked check before you go</b>. <b>SR-88 over Carson Pass is chained (R-2) from 9 mi east of Pine Grove to 3.5 mi east of Woodfords</b> (Caltrans, 5:29 AM today) — chains required on all vehicles except 4-wheel-drive with snow tires, from the upper foothills straight over the pass. <b>I-80 over Donner Summit and US-50 over Echo Summit carry the same R-2 requirement</b>, and chain control also stands at Morgan Summit, Fredonyer Pass, Beckwourth Pass, Little Truckee Summit, Brockway Summit and Luther Pass, plus the open lower stretches of SR-4 and SR-108 below their winter closures. Only Yuba Pass (SR-49, no restrictions) and Conway Summit (US-395, no chain line at the summit; a high-wind prohibition for campers, trailers and permit loads runs from the Inyo/Mono line to the Nevada line) read fully open. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 5:29 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
rows={
"Morgan Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-36 from Mineral to 9 mi east of Mineral, the stretch that carries the summit (Caltrans, 5:29 AM today); chains or snow tires are also required west of Chester and toward Susanville",
"Fredonyer Pass":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on SR-44 from Old Station to the Jct of SR-36, and from 8.4 mi west of Bogard Ranger Station to the Jct of SR-36 (Caltrans, 5:29 AM today)",
"Beckwourth Pass":"<b>Chain control</b> — chains or snow tires are required on SR-70 from Vinton to the Jct of US 395, over the pass, and from Portola to Vinton (Caltrans, 5:29 AM today)",
"Yuba Pass":"<b>Open</b> — SR-49 reports no traffic restrictions in its northern stretch this morning (Caltrans, 5:29 AM today); SR-49&#8217;s foothill stretch in the beat is clear",
"Little Truckee Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-89 from Bliss State Park to Olympic Valley (Caltrans, 5:29 AM today); chains or snow tires are also required from Graeagle to the Greenville Wye",
"Donner Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on I-80 from 3.4 mi east of Gold Run to the Nevada State line eastbound, and from the Nevada State line to Colfax westbound; trucks are screened at Applegate and Mogul, single-drive-axle doubles are held, and permit loads are prohibited (Caltrans, 5:29 AM today)",
"Donner Pass":"<b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)",
"Mount Rose Summit":"<b>Open</b> — last fresh read Fri Dec 11, 12:11 PM (Nevada 511): open, no chain control on SR-431; no fresher NDOT read could be obtained this morning, so the row carries that read with its time stated",
"Brockway Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-267 from Kings Beach to Truckee (Caltrans, 5:29 AM today)",
"Spooner Summit":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Fri Dec 25; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit",
"Daggett Pass":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Fri Dec 25; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted",
"Echo Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on US-50 from 1.6 mi west of Kyburz to Meyers (Caltrans, 5:29 AM today)",
"Luther Pass":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-89 from Picketts Jct to 2.7 mi south of the Jct of US 50 (Caltrans, 5:29 AM today)",
"Carson Pass":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-88 from 9 mi east of Pine Grove (Amador Co) to 3.5 mi east of Woodfords (Alpine Co) (Caltrans, 5:29 AM today); the CHP board carries no chain-control posting — the line is Caltrans&#8217;",
"Monitor Pass":"<b>Closed</b> — for the winter (seasonal closure, carried with its basis stated: today&#8217;s SR-89 central report prints no line for the pass segment, and the pass stands in its winter closure between the SR-4 and US-395 junctions)",
"Ebbetts Pass":"<b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction (Caltrans, 5:29 AM today); chain control on the open stretch below — chains required except 4-wheel-drive with snow tires from Arnold to the Mt Reba Turnoff (Caltrans)",
"Pacific Grade Summit":"<b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 5:29 AM today)",
"Devil&#8217;s Gate Pass":"<b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 (Caltrans, 5:29 AM today); below the closure, chains are required except 4-wheel-drive with snow tires from 5 mi west of Long Barn to 7.2 mi east of Strawberry, and on the Mono side chains or snow tires are required from 3.8 mi west of the US-395 junction to the junction itself",
"Sonora Pass":"<b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 5:29 AM today)",
"Conway Summit":"<b>Open</b> — US-395 carries no chain line at the summit this morning (Caltrans, 5:29 AM today); a high wind prohibition is in effect from the Inyo/Mono Co line to the Nevada State line — travel is not permitted for campers, trailers, or permit loads",
"Tioga Pass":"<b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 5:29 AM today)",
}
for name,status in rows.items():
    pat=r'(<tr><td><b>'+re.escape(name)+r'</b>.*?<td>[^<]*</td><td>)(.*?)(</td></tr>)'
    blk,n=re.subn(pat, lambda m: m.group(1)+status+m.group(3), blk, count=1, flags=re.S)
    if n==0: raise SystemExit(f"pass row not found: {name}")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Thu Dec 24, 2026,.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Fri Dec 25, 2026, 5:29 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 5:29 AM today (two incidents, neither in the beat, no chain-control postings) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> What do Santa&#8217;s elves learn in school\? …The elf-abet\.</p>','<p><b>Today’s joke:</b> Why did Santa go to music school? …So he could improve his wrapping.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday’s riddle: What has many keys but cannot open a single lock\? — Answer: A piano\.</b></p>','<p><b>Yesterday’s riddle: What has one eye but cannot see? — Answer: A needle.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What has one eye but cannot see\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What belongs to you, but everyone else uses it more than you do?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
