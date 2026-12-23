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

html=sub(r'<meta name="fg-edition" content="2026-12-22-evening">','<meta name="fg-edition" content="2026-12-23-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 5:30 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Wednesday, December 23, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ⛈️ Winter Storm Watch stands for the Sierra above 4,000 ft, Thu 10 AM–Sun 10 AM — 1 to 3 ft of snow above 5,000 ft possible; today frosty then sunny in the foothills, high near 47; I-80 and US-50 run clear of chains, SR-88 chains stand (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Christmas Eve eve in the foothills: a frosty, sunny Wednesday, the Sierra passes easing — I-80, US-50 and SR-70 clear of chains — while the Winter Storm Watch holds for the Christmas crossing days <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Christmas Eve eve opens frosty and bright in the foothills, the crest roads are at their easiest in days, and the watched Christmas storm is now a day away — today is the day to cross, shop and settle in.</p>
<ul class="lead-board">
<li><b>Roads —</b> Caltrans&#8217; 5:29 AM reports carry no restriction on SR-49, SR-124, SR-104 or SR-26 in the beat; SR-16&#8217;s dense-fog advisory stands on its western stretch, west of the beat, and SR-26 carries overnight one-way controlled traffic near SR-99, west of the beat, through Dec 24.</li>
<li><b>Weather —</b> No alert stands for the Fiddletown point: widespread frost before 9 AM, then sunny, high near 47; tonight mostly cloudy with areas of frost, low near 34. A Cold Weather Advisory covers western Amador&#8217;s low country until 9 AM. Rain arrives Christmas Eve, turning likely Thursday night.</li>
<li><b>CHP —</b> The Stockton board (updated 5:29 AM) holds just two postings: a no-injury collision on Tracy Blvd in the Tracy area (5:06 AM), and the Amador chain-control posting — R2 on SR-88 from Dew Drop to Crystal Springs and from Ham&#8217;s Station to Red Lake Creek, and R2 on SR-4 from Blue Lake Springs to Mt Reba. Nothing stands in the beat itself.</li>
<li><b>Chains —</b> Chain control stands on seven open crossings this morning. I-80 over Donner Summit and US-50 over Echo Summit both run clear of chains, SR-70 has come off chain control at Beckwourth Pass, and SR-88&#8217;s line stands from Dew Drop and from Ham&#8217;s Station up over Carson Pass.</li>
<li><b>Still ahead today —</b> From the events database below: no timed event stands in the beat today — a quiet Christmas Eve eve — and Jackson&#8217;s two season-long light displays, the Tunnel of Lights and the Great Christmas Light Show, carry the night. Tomorrow&#8217;s Christmas Eve Service at Fiddletown Community Church is at 2:00 PM.</li>
<li><b>Tonight —</b> The Moon is a waxing gibbous, essentially full — it reaches full tomorrow, on Christmas Eve — rising at 4:25 PM; Saturn rides the southwest this evening under a mostly cloudy sky.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]
# Zen: NO Dec 23 briefing pick in ~/workspace/briefings/zen-quotes-used.md at build start (log ends Dec 22) — carry Dec 22 box forward unchanged per PUBLISHING.md; rechecked before snapshot; flagged in report + catch-up job if still absent.

safety='''
    <div class="item"><p><b>Winter Storm Watch — standing for the Sierra above 4,000 feet, Thursday 10 AM through Sunday 10 AM; cross the crest today or after the weekend, not during it.</b> The National Weather Service Sacramento&#8217;s watch (issued <b>12:20 PM Tue Dec 22</b>) stands unchanged at the morning read: total snow accumulations of <b>1 to 3 feet above 5,000 feet and up to 1 foot between 4,000 and 5,000 feet</b> through Sunday morning, winds gusting as high as <b>60 mph</b>, travel very difficult to impossible at times over the holiday. A companion Reno watch, reissued <b>2:31 AM today</b>, covers the greater Lake Tahoe area Thursday afternoon through Friday 10 AM. <b>Fiddletown itself carries no alert</b> — the watches cover the Sierra, not the foothills — and the foothill picture is rain arriving Christmas Eve, likely Thursday night. The desk updates this item every edition as Thursday nears.</p><p class="meta">Source: National Weather Service Sacramento — Winter Storm Watch, issued 12:20 PM PT, Dec 22 (in force Thu Dec 24, 10:00 AM – Sun Dec 27, 10:00 AM PT) · NWS Reno — Winter Storm Watch for the greater Lake Tahoe area, issued 2:31 AM PT, Dec 23 · NWS alerts for the Fiddletown point (grid STO 66,60), checked 5:29 AM PT, Dec 23</p></div>
    <div class="item"><p><b>Roads — I-80, US-50 and SR-70 all run clear of chain control this morning; SR-88&#8217;s chain line stands; the foothill routes carry no restriction.</b> Caltrans&#8217; 5:29 AM reports: <b>I-80</b> over Donner Summit carries no chain control — only the standing westbound truck brake check west of Nyack; <b>US-50</b> carries no chain control over Echo Summit; and <b>SR-70</b> reports no restrictions, so Beckwourth Pass is off chains. On <b>SR-88</b>, chains are required on all vehicles except four-wheel-drive with snow tires <b>from Dew Drop to Picketts Junction</b> and <b>from Ham&#8217;s Station to 3.5 mi east of Woodfords</b> — the CHP board&#8217;s Amador posting (12:00 AM) reads the same ground in its own shorthand: <b>R2 on SR-88 from Dew Drop to Crystal Springs and from Ham&#8217;s Station to Red Lake Creek, and R2 on SR-4 from Blue Lake Springs to Mt Reba</b>. SR-49, SR-124, SR-104 and SR-26 carry no restriction in the beat (SR-16&#8217;s dense-fog advisory stands on its western stretch, west of the beat; SR-26&#8217;s one-way controlled traffic stands near SR-99, on overnight hours through Dec 24). The full 21-crossing table stands below: <b>seven crossings closed for the winter, seven carrying chain control, five fully open, and two Nevada-side crossings marked check before you go</b>.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 5:29–5:30 AM PT, Dec 23 · CHP CAD Traffic — Stockton center, read 5:29 AM PT, Dec 23</p></div>
    <div class="item"><p><b>CHP board — two postings at the morning read; none stands in the beat.</b> The Stockton center&#8217;s board, updated <b>5:29:38 AM</b>, holds <b>two incidents</b>: a <b>no-injury collision at 8041 Tracy Blvd in the Tracy area (5:06 AM)</b>, west of the beat, and the Amador <b>chain-control posting</b> (12:00 AM) whose detail lines are printed in the Roads item above. Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Drytown or Volcano, and nothing stands on SR-49, SR-124, SR-104 or SR-16 in the beat.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:29 AM PT, Dec 23 (board updated 5:29:38 AM, 2 incidents listed)</p></div>
    <div class="item"><p><b>Weather — no alert in effect for the Fiddletown point; frost this morning, sunny, high near 47, and a cloudier frost tonight.</b> At the morning check (5:29 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b> — the Winter Storm Watch above covers the Sierra crest, and a <b>Cold Weather Advisory</b> covers the Sacramento metro and western El Dorado and Amador counties&#8217; low country until 9 AM today. <b>Today:</b> widespread frost before 9 AM, then sunny, high near 47 falling to about 42 in the afternoon, south wind around 3 mph. <b>Tonight:</b> areas of frost, mostly cloudy, low near 34 rising to about 37 overnight. <b>Christmas Eve:</b> mostly cloudy, high near 50, a chance of rain after 4 PM rising to rain Thursday night (100% in the current forecast) — protect pipes, plants and pets through tonight&#8217;s frost, then let the rain come.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 5:29 AM PT, Dec 23</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 5:29 AM PT, Dec 23</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('hidden_files/morning-2026-12-23-events.json')) if e.get('slug')}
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 23 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A quiet Christmas Eve eve in the foothills.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (541 published rows read this morning). No timed event stands in the beat today — the calendar itself is holding its breath — and Jackson&#8217;s two season-long light displays carry the night. Tomorrow: the Christmas Eve Service at Fiddletown Community Church, 2:00 PM (in The Week Ahead, below).</p>\n'
cards=today_intro
for slug in ["tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Thu Dec 24 — Christmas Eve:</b> <b>Christmas Eve Service</b> at Fiddletown Community Church, 14474 Jibboom Street, Fiddletown, 2:00 PM · Jackson&#8217;s season-long light displays run on.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 23</p></div>
    <div class="item"><p><b>Fri Dec 25 — Christmas Day:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 23</p></div>
    <div class="item"><p><b>Sat Dec 26:</b> <b>Community Observatory Public Viewing Night</b>, Placerville, 7:30 PM · Jackson&#8217;s season-long light displays run on.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 23</p></div>
    <div class="item"><p><b>Sun Dec 27:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 23</p></div>
    <div class="item"><p><b>Mon Dec 28:</b> no dated event in the beat stands in the database for the day yet — Jackson&#8217;s season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 23</p></div>
    <div class="item"><p><b>Tue Dec 29:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · Jackson&#8217;s season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 23</p></div>
    <div class="item"><p><b>Wed Dec 30:</b> <b>Amador All Stars</b> at Feist Wines, Drytown, 5:00 PM · Jackson&#8217;s season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 23</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. The day&#8217;s standing news is in the frost, on the roads and in the sky over the crest — widespread frost this morning, an easing chain picture, and the Winter Storm Watch holding for Christmas in the Sierra, all covered above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 23</p></div>
  '''
html=replace_block(html,"community-wire",wire)

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>No winery event stands in the database for today</b> — the next one is Tapas Tuesday at Krissie Vineyards, Plymouth, Tue Dec 29 at 3:00 PM (in The Week Ahead, above).</p><p class="meta">Source: the winery desk · Checked Dec 23</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December (its last were the Oct 30 winemaker dinner and Big Crush); Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 23</p></div>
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
    <div class="hist-hl"><p>⭐ <b>1823: &#8220;&#8217;Twas the night before Christmas&#8221; reaches print.</b> The desk dug the record back to 1848, as it does every morning; no Fiddletown or Amador item dated December 23 turned up, so today&#8217;s gold panel carries the season&#8217;s own find, said plainly. On <b>December 23, 1823</b>, the <b>Troy Sentinel</b>, a newspaper in Troy, New York, printed a poem anonymously — <i>A Visit from St. Nicholas</i> — and those verses fixed Santa&#8217;s reindeer, his sleigh and his Christmas Eve rounds in the American imagination for the next two centuries. Clement Clarke Moore claimed the poem in 1837; Henry Livingston Jr.&#8217;s family has argued his case ever since. Tomorrow night, when the rounds begin, they begin in the shape this poem gave them.</p></div>
    <p><b>1986 — The Voyager lands at Edwards, California (Dec 23)</b> — Dick Rutan and Jeana Yeager land the Rutan Voyager at Edwards Air Force Base in the Mojave Desert, completing the first nonstop, unrefueled flight around the world — nine days in the air.</p>
    <p><b>1947 — The transistor is first demonstrated at Bell Labs (Dec 23)</b> — John Bardeen and Walter Brattain, working under William Shockley, demonstrate the first working transistor — the small device that eventually put a radio, then a computer, in every pocket.</p>
    <p><b>1913 — The Federal Reserve Act is signed (Dec 23)</b> — President Woodrow Wilson signs the Federal Reserve Act, creating the Federal Reserve System.</p>
    <p><b>1888 — Van Gogh&#8217;s ear (Dec 23)</b> — in Arles, France, after a quarrel with Paul Gauguin, Vincent van Gogh mutilates his own ear on the night of December 23 — the crisis that opens the last, blazing chapter of his life.</p>
    <p class="meta" style="margin-top:8px">Sources: Britannica · New York State Library (A Visit from St. Nicholas, Troy Sentinel, Dec 23, 1823) · Smithsonian / Edwards AFB record (Voyager landing, Dec 23, 1986) · Bell Labs / Nobel record (transistor demonstration, Dec 23, 1947) · on-this-day entries (Dec 23) · Checked Dec 23, 2026 · Staged in history/2026-12-23.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 22</h2>','<h2>📜 This Day in History — Dec 23</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 38 · Wed Dec 23, 2026</p>
    <h3 style="margin:4px 0 6px">New Life for an Old Building</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;The Valhalla Boathouse. When Walter Heller purchased this land from George Pope Sr. in 1923, this boathouse was mistakenly sold with the rest of the property. After the sale, George Pope, Sr. sold the boathouse to Heller for one dollar and built another just to the west. In 1992, the boathouse was converted into a community theater under the provisions of the National Historic Preservation Act. Transforming a historic building for another use is called &#8216;adaptive reuse.&#8217; In this case, it was a joint effort between the US Forest Service and the Tahoe Tallac Association. Erected by U.S. Forest Service, Department of Agriculture.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.938717,-120.042450&amp;q=New+Life+for+an+Old+Building">1 Valhalla Road, South Lake Tahoe</a> — reached from Valhalla Road north of Emerald Bay Road, at the Tallac Historic Site. An interpretive panel erected by the U.S. Forest Service.</p>
    <p>A boathouse sold by mistake, bought back for a dollar, and reborn as a community theater: the panel&#8217;s own term is &#8220;adaptive reuse,&#8221; and the Tallac shore is full of it. The staged catalog text was cut short at the Act — the desk completed the plaque in full from the marker&#8217;s HMdb page before printing, as the feature promises. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/new-life-for-an-old-building.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=275582">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/ella-fitzgerald/73568">Ella Fitzgerald</a> — <a href="https://music.apple.com/us/album/ella-wishes-you-a-swinging-christmas/1469551473"><i>Ella Wishes You a Swinging Christmas</i></a> (1960)</b></p>
    <p>A Christmas Eve-eve record in Dave&#8217;s vocal register — Ella Fitzgerald swinging the standards with Frank De Vol&#8217;s big band, on &#8220;Jingle Bells,&#8221; &#8220;Sleigh Ride,&#8221; &#8220;Have Yourself a Merry Little Christmas&#8221; and &#8220;What Are You Doing New Year&#8217;s Eve?&#8221; Melody and swing first, voice close and joyful; the Quests will put her right in the room.</p>
    <p class="meta">Music Buddy's pick for Wednesday, December 23, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    '''
html=replace_block(html,"album-of-the-day",album)

star='''
    <figure class="skyfig"><img src="sky/2026-12-23.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn in the southwest at 8 PM, the essentially full waxing gibbous Moon high in the east"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — in the southwest at 8 PM, up all evening. The Moon is a waxing gibbous, essentially full, high in the east at 8 PM.</p>
    <p>🌔 <b>Moon:</b> waxing gibbous — about 100% lit. It rose at 4:25 PM today and rides most of the night; it reaches full tomorrow, on Christmas Eve, Thursday Dec 24.</p>
    <p><b>Planets up:</b> Saturn takes the evening — in the southwest all night. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable:</b> the Moon reaches full on Christmas Eve; the Ursid meteors&#8217; peak (Dec 22–23) is washed out by the near-full Moon.</p>
    <p><b>Viewing note (honest):</b> tonight is <b>mostly cloudy, with areas of frost, low near 34</b> — the near-full Moon will glow through thinner cloud, but Saturn may hide; the honest sky tonight is a maybe.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 23, 2026 · Staged in sky/2026-12-23.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:17 AM · Sunset 4:46 PM — a 9-hour-29-minute day, the same as yesterday; the days lengthen again from here, a few seconds at a time.</p>
    <p>Moon: waxing gibbous — about 100% lit, essentially full. It rises at 4:25 PM today and rides most of the night; full Moon falls tomorrow, on Christmas Eve, Thu Dec 24.</p>
    <p>📅 Christmas Eve eve in the foothills. Today, Wed Dec 23, the foothills run on PST (standard time) until March. Ahead on the civic clock: Christmas Eve falls tomorrow (the Fiddletown Community Church service is at 2 PM, with rain moving in that night), and Christmas Day falls on Friday.</p>
    <p>Day 357 of 2026 · 8 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

# Talk of the Table — Christmas return (PUBLISHING.md run plan: back in the Wed Dec 23 Morning edition, refreshed)
frag=open('sections/talk-of-the-table.html',encoding='utf-8').read()
m=re.search(r'<h2>🧺 Talk of the Table</h2>.*?(?=<script id="tot-script">)',frag,re.S)
if not m: raise SystemExit("tot fragment section not found")
tot=m.group(0)
tot=tot.replace('twenty-six topics worth talking about','thirty topics worth talking about')
tot=tot.replace('It opens for Thanksgiving, stays open to your additions all December, and comes back refreshed for Christmas.','It opened for Thanksgiving, rested, and is back refreshed for Christmas week — Wed Dec 23 through Christmas Day — with a small Christmas bundle added at the end of the basket (Nos. 27–30).')
tot=tot.replace('Thanksgiving Day&#8217;s edition prints the Most Loved at the Table top five, and Christmas Day does it again with a fresh round: Most Loved at the Christmas Table.','Christmas Day&#8217;s edition prints the fresh round: Most Loved at the Christmas Table.')
tot=tot.replace('The basket is full</b>','The basket is full</b>')
tot=tot.replace('Twenty-six topics, waiting.','Thirty topics, waiting.')
bundle='''
  <h3>🎄 Christmas</h3>
  <div class="tot-grid">
    <div class="tot-card" data-group="Christmas"><p><b>27.</b> What is the first Christmas you remember clearly — where were you, and what woke you up that morning?</p></div>
    <div class="tot-card" data-group="Christmas"><p><b>28.</b> Name a gift you gave that landed better than you hoped — and one you received that you still think about.</p></div>
    <div class="tot-card" data-group="Christmas"><p><b>29.</b> If this table could hang one ornament for the whole year behind it, what would the ornament be?</p></div>
    <div class="tot-card" data-group="Christmas"><p><b>30.</b> Everyone: one kind thing, said out loud, about the person to your left — no hedging.</p></div>
  </div>
'''
tot=tot.replace('  <p class="meta" style="margin-top:12px">Talk of the Table',bundle+'  <p class="meta" style="margin-top:12px">Talk of the Table')
anchor='  <h2>🎻 At the Fiddletown Community Center</h2>'
if 'id="talk-of-the-table"' in html: raise SystemExit("tot already present")
html=sub(re.escape(anchor),tot+'\n'+anchor,html,label="tot splice")
html=sub(r'(<a class="ticker-item" href="#week-events">The Week Ahead</a>)',r'\1<a class="ticker-item" href="#talk-of-the-table">🧺 Talk of the Table</a>',html,label="tot ticker")

s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest is still in full winter shape this evening:.*?</p>|<p>The crest stays in full winter shape this evening:.*?</p>|<p>The crest is still in full winter shape this evening,.*?</p>','<p>The crest is at its easiest in days this morning: <b>seven crossings are closed for the winter, seven carry chain control, five read fully open, and two are marked check before you go</b>. <b>SR-88 over Carson Pass carries chain control</b> — chains required on all vehicles except four-wheel-drive with snow tires, from Dew Drop to Picketts Junction and from Ham&#8217;s Station to 3.5 mi east of Woodfords (Caltrans, 5:29 AM today); the CHP board&#8217;s Amador posting reads the same ground as R2 from Dew Drop to Crystal Springs and from Ham&#8217;s Station to Red Lake Creek. <b>I-80 over Donner Summit runs clear of chains</b> — only the westbound truck brake check west of Nyack — and <b>US-50 over Echo Summit carries no chain control</b>. <b>SR-70 has come off chain control</b>, so Beckwourth Pass reads fully open. Chain control also stands at Morgan, Yuba, Little Truckee, Brockway, Luther and Conway. SR-4&#8217;s open lower stretch requires chains from 0.5 mi east of Camp Connell to the Mt Reba Turnoff, below the winter closure (CHP reads R2, Blue Lake Springs to Mt Reba). The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 5:29–5:30 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
rows={
"Morgan Summit":"<b>Chain control</b> — chains or snow tires are required from 4.3 mi west of Mineral to 9 mi east of Mineral, over Morgan Summit (Caltrans, 5:29 AM today)",
"Fredonyer Pass":"<b>Open</b> — SR-44 reports no traffic restrictions this morning (Caltrans, 5:29 AM today)",
"Beckwourth Pass":"<b>Open</b> — SR-70 reports no traffic restrictions this morning (Caltrans, 5:29 AM today); the chain control that stood on the pass yesterday has lifted",
"Yuba Pass":"<b>Chain control</b> — chains or snow tires are required on SR-49 from 7.3 mi south of Vinton to Vinton, over Yuba Pass (Caltrans, 5:29 AM today); SR-49&#8217;s foothill stretch in the beat is clear",
"Little Truckee Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-89 from Bliss State Park to Truckee, and chains or snow tires are required from Graeagle to the SR-70 junction (Caltrans, 5:29 AM today)",
"Donner Summit":"<b>Open</b> — I-80 carries no chain control this morning; the only standing item is the westbound truck brake check 0.5 mi west of Nyack (Caltrans, 5:29 AM today)",
"Donner Pass":"<b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)",
"Mount Rose Summit":"<b>Open</b> — last fresh read Fri Dec 11, 12:11 PM (Nevada 511): open, no chain control on SR-431; no fresher NDOT read could be obtained this morning, so the row carries that read with its time stated",
"Brockway Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-267 from Kings Beach to the I-80 junction (Caltrans, 5:29 AM today)",
"Spooner Summit":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Wed Dec 23; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit",
"Daggett Pass":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Wed Dec 23; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted",
"Echo Summit":"<b>Open</b> — US-50 carries no chain control over Echo Summit this morning (Caltrans, 5:29 AM today); the report&#8217;s only Tahoe-basin item is a Sacramento connector closure on overnight hours, west of the beat",
"Luther Pass":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-89 from the Alpine/El Dorado county line to 2.7 mi south of the US-50 junction (Caltrans, 5:29 AM today)",
"Carson Pass":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from Dew Drop to Picketts Junction and from Ham&#8217;s Station to 3.5 mi east of Woodfords (Caltrans, 5:29 AM today); the CHP board&#8217;s Amador posting reads R2 from Dew Drop to Crystal Springs and from Ham&#8217;s Station to Red Lake Creek",
"Monitor Pass":"<b>Closed</b> — for the winter (seasonal closure, carried with its basis stated: today&#8217;s SR-89 central report prints no line for the pass segment, and the pass stands in its winter closure between the SR-4 and US-395 junctions)",
"Ebbetts Pass":"<b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction (Caltrans, 5:30 AM today); chain control on the open stretch below — chains required except 4-wheel-drive with snow tires from 0.5 mi east of Camp Connell to the Mt Reba Turnoff (Caltrans), read by CHP as R2 from Blue Lake Springs to Mt Reba",
"Pacific Grade Summit":"<b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 5:30 AM today)",
"Devil&#8217;s Gate Pass":"<b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 (Caltrans, 5:30 AM today); below the closure, chains are required except 4-wheel-drive with snow tires from 1 mi west of Long Barn to 7.2 mi east of Strawberry, and on the Mono side chains or snow tires are required from 3.8 mi west of the US-395 junction to the junction itself",
"Sonora Pass":"<b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 5:30 AM today)",
"Conway Summit":"<b>Chain control</b> — chains or snow tires are required on US-395 from 7 mi south of Lee Vining to 2 mi north of Lee Vining and from 8 mi north of Bridgeport to 3 mi south of the SR-108 junction, this summit&#8217;s stretch included (Caltrans, 5:30 AM today)",
"Tioga Pass":"<b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 5:30 AM today)",
}
for name,status in rows.items():
    pat=r'(<tr><td><b>'+re.escape(name)+r'</b>.*?<td>[^<]*</td><td>)(.*?)(</td></tr>)'
    blk,n=re.subn(pat, lambda m: m.group(1)+status+m.group(3), blk, count=1, flags=re.S)
    if n==0: raise SystemExit(f"pass row not found: {name}")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Tue Dec 22, 2026,.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Wed Dec 23, 2026, 5:29–5:30 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 5:29 AM today (two postings: the Tracy Blvd no-injury collision in the Tracy area, and the Amador chain-control posting — R2 on SR-88, Dew Drop to Crystal Springs and Ham&#8217;s Station to Red Lake Creek, and R2 on SR-4, Blue Lake Springs to Mt Reba) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> Why are Christmas trees bad at knitting\? …They always drop their needles\.</p>','<p><b>Today’s joke:</b> What do you get when you cross a snowman with a vampire? …Frostbite.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday’s riddle: What has a head, a tail, is brown, and has no legs\? — Answer: A penny\.</b></p>','<p><b>Yesterday’s riddle: What has thirteen hearts but no other organs? — Answer: A deck of cards.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What has thirteen hearts but no other organs\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What has many keys but cannot open a single lock?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
