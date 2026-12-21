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

html=sub(r'<meta name="fg-edition" content="2026-12-20-evening">','<meta name="fg-edition" content="2026-12-21-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Monday, December 21, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌧️➡️❄️ Rain and fog this morning in the foothills, high near 43, then clear and frosty tonight (low near 27); chain control stands across the Sierra, I-80 westbound closed at Truckee — Winter Storm Warning over the Sierra until 4 PM (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Solstice Monday: the storm leaves chain control across the crest — I-80 westbound closed at Truckee, US-50 held for a collision, R2 on Carson Pass — while the foothills dry out to a clear, frosty longest night <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Today is the winter solstice — the shortest day and the longest night of the year — and it opens with the storm&#8217;s bill coming due on the crest, while the foothills themselves turn clear and cold.</p>
<ul class="lead-board">
<li><b>Roads —</b> Caltrans&#8217; 6:04 AM reports carry no restriction on SR-49, SR-124, SR-104 or SR-26 in the beat, and SR-88 is open below the chain line; a dense-fog advisory stands on SR-16&#8217;s western stretch, west of the beat. On US-50, westbound traffic was held at Sierra Ave at 5:43 AM for a collision, and I-80 westbound is closed at Truckee for spinouts.</li>
<li><b>Weather —</b> No alert stands for the Fiddletown point: rain and areas of fog this morning, partly sunny, high near 43 falling to about 41; tonight clear, widespread frost and freezing fog, low near 27. The Sierra above 3,000 feet stays under a <b>Winter Storm Warning through today 4:00 PM</b>.</li>
<li><b>CHP —</b> The Stockton board (updated 6:03 AM) holds three postings: a no-injury collision in Stockton (N Golfview Rd / E Eight Mile Rd, 5:31 AM) — nothing in the beat — and two chain-control postings covering SR-88 and SR-4.</li>
<li><b>Chains —</b> Chain control stands on eleven open crossings this morning, Carson Pass among them: R2 on SR-88 from Cook&#8217;s Station to east of Woodfords, the Carson Spur reported open again at 3:57 AM after an avalanche-control closure, and SR-4&#8217;s open stretch requiring chains from Avery to the Mt Reba Turnoff, below its winter closure.</li>
<li><b>Still ahead today —</b> From the events database below: a quiet solstice Monday — Jackson&#8217;s two season-long light displays, the Tunnel of Lights and the Great Christmas Light Show, carry the day.</li>
<li><b>Tonight —</b> The solstice falls at 12:50 PM today; tonight is the year&#8217;s longest night. The waxing gibbous Moon, about 93% lit, rose at 2:22 PM — and tonight&#8217;s sky is clear, though widespread frost and freezing fog may close it locally.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]
# Zen: NO Dec 21 briefing pick in ~/workspace/briefings/zen-quotes-used.md at build time (log ends Dec 20) — carry Dec 20 box forward unchanged per PUBLISHING.md; flagged in report.
# Album: NO Dec 21 pick in Music Buddy's KNOWLEDGE.md / homepage at build time — carry Dec 20 album forward unchanged; flagged in report.

safety='''
    <div class="item"><p><b>Winter Storm Warning — the Sierra above 3,000 feet, through today 4:00 PM.</b> The National Weather Service warning (Sacramento, issued Dec 20, 11:02 AM, still in force at this morning&#8217;s check) covers the Sierra Nevada of El Dorado, Amador, Calaveras and Tuolumne counties between 3,000 and 5,000 feet and above 5,000 feet, including Highways 50 and 80&#8217;s Sierra stretches. It expires at 4:00 PM today as the storm pulls out. <b>Fiddletown itself carries no alert</b> and stays on the rain side this morning, turning clear and frosty tonight. The crest is already paying for the snow: chain control stands on eleven open crossings (below), I-80 westbound is closed at Truckee, and US-50 westbound was held for a collision — Sierra travel today means chains, patience, or staying home.</p><p class="meta">Source: National Weather Service Sacramento — Winter Storm Warning for the Sierra Nevada above 3,000 feet, checked 6:00 AM PT, Dec 21 · NWS forecast for the Fiddletown point (grid STO 66,60)</p></div>
    <div class="item"><p><b>Chains and closures on the crest — I-80 westbound closed at Truckee; US-50 westbound held at Sierra Ave.</b> Caltrans&#8217; 6:06 AM report: <b>I-80 westbound is closed at Truckee and the Nevada state line due to spinouts</b>, eastbound is closed to all tractor-semitrailer combinations at Applegate due to multiple spinouts, trucks are screened for maximum chains, and chains are required on all vehicles except four-wheel-drive with snow tires from east of Baxter to east of Truckee. On <b>US-50</b>, westbound traffic was <b>held at Sierra Ave (El Dorado County) at 5:43 AM due to a traffic collision</b>, and chains are required from Sly Park to Meyers. On <b>SR-88</b>, chains are required on all vehicles except four-wheel-drive with snow tires <b>from Cook&#8217;s Station to 3.5 miles east of Woodfords</b>; the CHP board&#8217;s Amador chain-control posting reads R2 on SR-88 this morning and reports the <b>Carson Spur open again at 3:57 AM</b> after a 3:01 AM avalanche-control closure. <b>SR-4</b> requires chains from Avery to the Mt Reba Turnoff, below its winter closure, and the CHP posting reads R2 on SR-4 as well.</p><p class="meta">Source: Caltrans road reports for I-80, US-50, SR-88 &amp; SR-4, checked 6:04–6:06 AM PT, Dec 21 · <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:04 AM PT, Dec 21 (board updated 6:03:58 AM)</p></div>
    <div class="item"><p><b>CHP — nothing in the beat on the Stockton board this morning.</b> The board carries three postings: a no-injury traffic collision in Stockton at <a href="https://maps.apple.com/?ll=38.0526,-121.2195&amp;q=N+Golfview+Rd+%2F+E+Eight+Mile+Rd">N Golfview Rd / E Eight Mile Rd</a> (5:31 AM), and the two chain-control postings covered above. Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Drytown or Volcano, and nothing stands on SR-49, SR-124, SR-104, SR-26 or SR-16 in the beat.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:04 AM PT, Dec 21 (board updated 6:03:58 AM)</p></div>
    <div class="item"><p><b>Roads — Caltrans reports no restrictions on SR-49, SR-124, SR-104, SR-26 or SR-16 in the beat at the morning read.</b> A dense-fog advisory stands on SR-16 west of the beat (Colusa/Yolo line to the Yolo/Sacramento line). SR-88&#8217;s foothill stretch below Cook&#8217;s Station is unrestricted; its chain line stands at Cook&#8217;s Station (above). The full 21-crossing table stands below: <b>seven crossings closed for the winter, eleven carrying chain control, one fully open, and two Nevada-side crossings marked check before you go</b>.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 6:04–6:06 AM PT, Dec 21 · CHP CAD Traffic — Stockton center, read 6:04 AM PT, Dec 21</p></div>
    <div class="item"><p><b>Weather — no alert in effect for Fiddletown; rain and fog this morning, high near 43, then clear and frosty tonight.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b> — the Winter Storm Warning above covers the Sierra crest, not the foothills. <b>Today:</b> a chance of rain early, then rain and areas of fog into early afternoon, partly sunny, high near 43 falling to about 41. <b>Tonight:</b> clear, widespread frost and widespread freezing fog, low near 27 rising to about 29 overnight. <b>Tuesday:</b> widespread frost before 10 AM, then sunny, high near 45. Protect pipes, plants and pets tonight — it is the year&#8217;s longest night and a hard frost.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 6:00 AM PT, Dec 21</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:04 AM PT, Dec 21</p></div>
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 21 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A quiet solstice Monday.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (541 published rows read this morning). No timed event in the beat stands in the database for today — the day belongs to Jackson&#8217;s two season-long light displays, best after dark, and tonight is the longest night of the year to see them by. The solstice itself falls at 12:50 PM.</p>\n'
cards=today_intro
for slug in ["tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Tue Dec 22:</b> <b>Coffee &amp; Conversations</b> at the Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · Jackson&#8217;s season-long light displays run on.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 21</p></div>
    <div class="item"><p><b>Wed Dec 23:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 21</p></div>
    <div class="item"><p><b>Thu Dec 24 — Christmas Eve:</b> <b>Christmas Eve Service</b> at Fiddletown Community Church, 14474 Jibboom Street, Fiddletown, 2:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 21</p></div>
    <div class="item"><p><b>Fri Dec 25 — Christmas Day:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 21</p></div>
    <div class="item"><p><b>Sat Dec 26:</b> <b>Community Observatory Public Viewing Night</b>, Placerville, 7:30 PM · Jackson&#8217;s season-long light displays run on.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 21</p></div>
    <div class="item"><p><b>Sun Dec 27:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 21</p></div>
    <div class="item"><p><b>Mon Dec 28:</b> no dated event in the beat stands in the database for the day yet — Jackson&#8217;s season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 21</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. The day&#8217;s standing notices are scheduled, not posted — the Sierra Winter Storm Warning through 4 PM, chain control across the crest, and tonight&#8217;s hard frost, all covered above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 21</p></div>
  '''
html=replace_block(html,"community-wire",wire)

s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Mon Dec 21 — a quiet Monday for the car desk.</b> No meet or show stands in the events database for today; Saturday&#8217;s Amador Cars &amp; Coffee in Jackson carried the weekend, and the next meet is Sat Jan 2. The season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
# fix stale next-meet dates in standing items
blk=blk.replace('Next meets: Sat Dec 19 and Sat Jan 2','Next meets: Sat Jan 2 and Sat Jan 16')
blk=blk.replace('Next meet, Sat Dec 19 — a 3rd Saturday — it&#8217;s the Palladio in Folsom','Next meet, Sat Dec 26 — a 4th Saturday — it&#8217;s the Palladio in Folsom')
html=html[:s0]+blk+html[e0:]

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>No winery event stands in the database for today.</b> Ahead: Tapas Tuesday at Krissie Vineyards tomorrow, Tue Dec 22 — in The Week Ahead.</p><p class="meta">Source: the winery desk · Checked Dec 21</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December (its last were the Oct 30 winemaker dinner and Big Crush); Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 21</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

christmas='''
    <p class="meta" style="margin-bottom:6px">THE SEASON BEYOND THE FOOTHILLS · THE OLD GOLD RUSH TOWNS, ONE LINE EACH · FROM THE GAZETTE&#8217;S EVENTS DATABASE</p>
    <p>The foothills&#8217; own celebrations stay in Today in the Foothills, above. This is the wider ring — how the Gold Rush towns down the Mother Lode and over the ridge are doing Christmas this year.</p>
    <p style="margin-top:6px"><b>The town celebrations wrapped yesterday, Sun Dec 20</b> — Christmas Town Sonora, Miners Christmas at Columbia and Nevada City&#8217;s Victorian Christmas all closed their seasons with the weekend.</p>
    <p style="margin-top:6px"><b>From Fri Dec 4</b> · <a href="https://railtown1897.org/visit/events/polar"><b>Polar Express at Railtown 1897</b></a> — the Santa train out of Jamestown, 4:30 PM departures on select dates through the season.</p>
    <p style="margin-top:6px"><b>Nightly through Dec 31</b> · Jackson&#8217;s Tunnel of Lights and Great Christmas Light Show carry the foothills&#8217; season — in Today in the Foothills, above.</p>
    <p class="meta" style="margin-top:8px">The full season, town by town, lives in the <a href="https://events.fiddletowngazette.com/">Gold Country events database →</a></p>
  '''
html=replace_block(html,"gold-country-christmas",christmas,tag="section")

history='''
    <div class="hist-hl"><p>⭐ <b>1849: California&#8217;s first governor addresses its first legislature.</b> The desk dug the record back to 1848, as it does every morning; no Fiddletown or Amador item dated December 21 turned up, so today&#8217;s gold panel carries the California find, said plainly. On <b>December 21, 1849</b>, Peter Hardeman Burnett — sworn in the day before as California&#8217;s first elected civilian governor — delivered his first message to the first legislature at San Jose (Journal of the Senate, Dec 21, 1849). He raised whether laws should be enacted before Congress admitted California, and set the session&#8217;s agenda: admission to the Union, taxation, a judiciary, and the division of California into counties — the work that by February 1850 drew the first 27 counties, the map the Mother Lode camps would be governed from.</p></div>
    <p><b>1812 — The La Purísima earthquake (Dec 21)</b> — an earthquake destroys the church of Mission La Purísima Concepción near present-day Lompoc; the mission is rebuilt at its present site across the valley.</p>
    <p><b>1620 — The Pilgrims land at Plymouth (Dec 21)</b> — Mayflower passengers come ashore at present-day Plymouth, Massachusetts, to establish Plymouth Colony — a date this paper notes with a smile, sharing a name with our own Plymouth, the Shenandoah Valley town down the road.</p>
    <p><b>1937 — Snow White premieres in Los Angeles (Dec 21)</b> — Walt Disney&#8217;s <i>Snow White and the Seven Dwarfs</i>, the first full-length cel-animated feature, premieres at the Carthay Circle Theatre.</p>
    <p><b>1968 — Apollo 8 launches (Dec 21)</b> — Frank Borman, James Lovell and William Anders launch on the first crewed mission to leave Earth orbit and orbit the Moon, arriving in lunar orbit on Christmas Eve.</p>
    <p class="meta" style="margin-top:8px">Sources: California Legislature history (leginfo.ca.gov — Burnett&#8217;s message, Journal of the Senate for Dec 21, 1849) · History of Amador County chronology (La Purísima, Dec 21, 1812) · on-this-day entries (Dec 21) · Checked Dec 21, 2026 · Staged in history/2026-12-21.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 20</h2>','<h2>📜 This Day in History — Dec 21</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 36 · Mon Dec 21, 2026</p>
    <h3 style="margin:4px 0 6px">Madame Josephine Felix</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Josephine Felix arrived from France in 1852, one of the first settlers in Salt Spring Valley. Soon widowed, she established a waystation at the junction of the Angels and Central Ferry Roads. She wed neighbor Alban Hettick and the couple developed a prosperous farm on the Madame Felix Ranch where she died in 1880. She figured prominently in the social life of the valley and was so respected that mining district, post office and telephone exchange were named for her.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.021217,-120.695633&amp;q=Madame+Josephine+Felix">Rock Creek Road, 4.2 miles north of California Highway 4, near Copperopolis</a> — in Salt Spring Valley, Calaveras County. Erected by E Clampus Vitus, Matuca Chapter 1849.</p>
    <p>A waystation keeper the whole valley named itself after: mining district, post office and telephone exchange all carried Madame Felix&#8217;s name — the kind of standing a person earns one traveler, one meal and one fair dealing at a time. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/madame-josephine-felix.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=58929">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-21.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn in the south-southwest at 8 PM, the waxing gibbous Moon high in the sky"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — in the south-southwest at 8 PM, up all evening. The Moon is a waxing gibbous, about 93% lit, high in the sky at 8 PM.</p>
    <p>🌔 <b>Moon:</b> waxing gibbous — about 93% lit. It rose at 2:22 PM today and rides most of the night (moonset 4:42 AM).</p>
    <p><b>Planets up:</b> Saturn takes the evening — in the south-southwest all night. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable — today is the winter solstice:</b> the solstice moment fell at 12:50 PM today, making tonight the year&#8217;s longest night in the foothills. The Ursid meteors peak around Dec 21–22, though the bright Moon washes out all but the brightest.</p>
    <p><b>Viewing note (honest):</b> tonight is <b>clear, with widespread frost and widespread freezing fog, low near 27</b> — the sky reopens after the storm, but freezing fog may close it locally. Where the fog stays out, Saturn and the bright Moon are the show; dress for the frost.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 21, 2026 · Staged in sky/2026-12-21.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:16 AM · Sunset 4:45 PM — a 9-hour-29-minute day, the shortest of the year; the winter solstice falls today, Mon Dec 21, at 12:50 PM PT, and tonight is the year&#8217;s longest night.</p>
    <p>Moon: waxing gibbous — about 93% lit. It rose at 2:22 PM today and rides most of the night (moonset 4:42 AM).</p>
    <p>📅 Solstice Monday in the foothills. Today, Mon Dec 21, the foothills run on PST (standard time) until March. Ahead on the civic clock: the Winter Storm Warning covers the Sierra through 4 PM today, Christmas Eve falls Thursday (the Fiddletown Community Church service is at 2 PM), and Christmas Day falls on Friday.</p>
    <p>Day 355 of 2026 · 10 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

# Sierra passes — fresh reads Dec 21, 6:04-6:06 AM
s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest has changed shape this evening:.*?</p>','<p>The crest is in full winter shape this morning: <b>seven crossings are closed for the winter, eleven carry chain control, one reads fully open, and two are marked check before you go</b>. The storm did it: <b>SR-88 over Carson Pass carries chain control</b> — chains required on all vehicles except four-wheel-drive with snow tires, from Cook&#8217;s Station to 3.5 mi east of Woodfords (Caltrans, 6:04 AM today), with the CHP board&#8217;s Amador posting reading R2 on SR-88 and the Carson Spur reported open again at 3:57 AM after an avalanche-control closure. <b>I-80 over Donner Summit carries chain control — and westbound I-80 is closed at Truckee due to spinouts</b>, eastbound closed to tractor-semitrailer combinations at Applegate. <b>US-50 over Echo Summit carries chain control</b> from Sly Park to Meyers, and its westbound traffic was held at Sierra Ave at 5:43 AM for a collision. Chain control also stands at Morgan, Fredonyer, Beckwourth, Yuba, Little Truckee, Brockway, Luther and Conway. SR-4&#8217;s open lower stretch requires chains from Avery to the Mt Reba Turnoff, below the winter closure. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 6:04–6:06 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
rows={
"Morgan Summit":"<b>Chain control</b> — chains or snow tires are required from 3 mi west of Mad River to Mad River, and chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from Mad River toward Forest Glen and South Fork Mountain (Caltrans, 6:04 AM today)",
"Fredonyer Pass":"<b>Chain control</b> — chains or snow tires are required from Viola to 8 mi west of Old Station /Eskimo Hill/, and from 1.5 mi east of Old Station to the SR-36 junction (Caltrans, 6:04 AM today)",
"Beckwourth Pass":"<b>Chain control</b> — chains or snow tires are required on SR-70 from Vinton to the US-395 junction at Beckwourth Pass, and on the stretches through Blairsden and Portola (Caltrans, 6:04 AM today)",
"Yuba Pass":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from Sierra City to Yuba Pass Summit, and chains or snow tires are required from the summit to the Sierra/Plumas county line (Caltrans, 6:05 AM today); SR-49&#8217;s foothill stretch in the beat is clear",
"Little Truckee Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from 2 mi north of Truckee to 12.2 mi north of Truckee, and chains or snow tires beyond to the Sierra/Plumas county line (Caltrans, 6:05 AM today)",
"Donner Summit":"<b>Chain control — and westbound I-80 is closed at Truckee due to spinouts</b>; eastbound is closed to all tractor-semitrailer combinations at Applegate due to multiple spinouts; trucks are screened at Applegate, Truckee and Mogul for maximum chains, permit loads are prohibited, westbound trucks must stop at the brake-check area 0.5 mi west of Nyack, and chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from east of Baxter to east of Truckee (Caltrans, 6:06 AM today)",
"Donner Pass":"<b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)",
"Mount Rose Summit":"<b>Open</b> — last fresh read Fri Dec 11, 12:11 PM (Nevada 511): open, no chain control on SR-431; no fresher NDOT read could be obtained this morning, so the row carries that read with its time stated",
"Brockway Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from Kings Beach to the I-80 junction (Caltrans, 6:06 AM today)",
"Spooner Summit":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Mon Dec 21; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit",
"Daggett Pass":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Mon Dec 21; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted",
"Echo Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from Sly Park to Meyers (Caltrans, 6:06 AM today); westbound traffic was held at Sierra Ave at 5:43 AM today due to a traffic collision",
"Luther Pass":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from the Alpine/El Dorado county line to 2.7 mi south of the US-50 junction (Caltrans, 6:05 AM today)",
"Carson Pass":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from Cook&#8217;s Station to 3.5 mi east of Woodfords (Caltrans, 6:04 AM today); the CHP board&#8217;s Amador posting reads R2 on SR-88 this morning, and the Carson Spur was reported open again at 3:57 AM after a 3:01 AM avalanche-control closure",
"Monitor Pass":"<b>Closed</b> — for the winter, from the US 395 junction to the SR-4 junction (Caltrans, 6:05 AM today)",
"Ebbetts Pass":"<b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction (Caltrans, 6:06 AM today); chain control on the open stretch below — chains required except 4-wheel-drive with snow tires from Avery to the Mt Reba Turnoff (Caltrans, 6:06 AM today)",
"Pacific Grade Summit":"<b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 6:06 AM today)",
"Devil&#8217;s Gate Pass":"<b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 (Caltrans, 6:05 AM today); chains are required on the open lower stretch from Twain Harte to east of Strawberry",
"Sonora Pass":"<b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 6:05 AM today)",
"Conway Summit":"<b>Chain control</b> — chains or snow tires are required on US-395 from 12 mi south of the SR-203 junction to the Nevada state line, this summit&#8217;s stretch included (Caltrans, 6:05 AM today)",
"Tioga Pass":"<b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 6:05 AM today); chains are required on the open lower stretch from east of Groveland to the Yosemite National Park boundary",
}
for name,status in rows.items():
    pat=r'(<tr><td><b>'+re.escape(name)+r'</b>.*?<td>)(.*?)(</td></tr>)'
    blk,n=re.subn(pat, lambda m: m.group(1)+status+m.group(3), blk, count=1, flags=re.S)
    if n==0: raise SystemExit(f"pass row not found: {name}")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Sun Dec 20, 2026.*?</p>|<p class="meta">Sources:.*?Statuses refresh every edition.*?</p>','',blk,flags=re.S,label="old passes source") if 'Statuses refresh every edition' in blk else blk
html=html[:s0]+blk+html[e0:]
# append source line at end of passes block if not present
s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
if "read fresh Mon Dec 21, 2026" not in blk:
    blk=blk.rstrip()+"\n  <p class=\"meta\">Sources: Caltrans road conditions for every California crossing route, read fresh Mon Dec 21, 2026, 6:04–6:06 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:04 AM today (three postings: one Stockton no-injury collision, two chain-control postings) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>\n  "
    html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> What do snowmen eat for breakfast\? …Snowflakes\.</p>','<p><b>Today’s joke:</b> What do you call a reindeer with no eyes? …No idea.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday’s riddle: What has hands but cannot clap\? — Answer: A clock\.</b></p>','<p><b>Yesterday’s riddle: What has a thumb and four fingers, but is not alive? — Answer: A glove.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What has a thumb and four fingers, but is not alive\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What has a head, a tail, is brown, and has no legs?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
