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

html=sub(r'<meta name="fg-edition" content="2026-12-18-evening">','<meta name="fg-edition" content="2026-12-19-morning">',html,label="fg-edition")
html=html.replace('masthead fx-snow','masthead fx-leaves')
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Saturday, December 19, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ☀️ Mostly sunny, high near 61° in the foothills today; a Winter Storm Warning stands over the Sierra Sun–Mon — 10 to 20 inches above 5,000 feet (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> A bright Saturday in the foothills — Cars &amp; Coffee in Jackson, Wreaths Across America at 9, cookies and Barbera in Plymouth, Sweet Sally in Fiddletown tonight — and a Winter Storm Warning over the Sierra for Sunday <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>The calm day of the weekend is today — spend it in the foothills; Sunday belongs to the storm.</p>
<ul class="lead-board">
<li><b>Roads —</b> Caltrans&#8217; 6:02 AM reports carry no restriction on SR-88, SR-49, SR-124, SR-104, SR-26 or SR-16 in the beat, and the week&#8217;s SR-88 tree work ended Friday at 4:00 PM — the foothill roads start the weekend clear.</li>
<li><b>Weather —</b> No alert stands for the Fiddletown point: mostly sunny today, high near 61, mostly cloudy tonight, low near 45. The Sierra above 3,500 feet is now under a <b>Winter Storm Warning, Sunday 10:00 AM through Monday 4:00 PM</b> — 2 to 10 inches above 3,500 feet, 10 to 20 above 5,000, winds gusting to 65 mph. Fiddletown turns to rain Sunday afternoon (100% chance), rain and snow likely Sunday night into Monday.</li>
<li><b>CHP —</b> The Stockton board (updated 6:03 AM) holds two incidents: a collision with an ambulance en route at <b>7500 Lake Amador Dr</b> near Ione (1:06 AM) — the one in-beat incident — and a collision on eastbound SR-120 at the Main St off-ramp in Stockton (5:56 AM), out of the beat. No chain-control posting.</li>
<li><b>Chains —</b> No open crossing carries chain control this morning; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, below its winter closure. Expect crest chain control when Sunday&#8217;s snow arrives.</li>
<li><b>Still ahead today —</b> From the events database below: Wreaths Across America in Jackson at 9, Christmas Cookies and Barbera at Dillian at 11, Holmes at Baker Street West at 2, Cash Blast at Acorn Ridge at 6, Sweet Sally at the Fiddletown Community Center at 7, and the Jackson Santa Patrol&#8217;s final evening.</li>
<li><b>Tonight —</b> The waxing gibbous Moon, about 76% lit, rose at 1:04 PM; skies run mostly cloudy, so the Moon is a sometime thing tonight.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;Sometimes your joy is the source of your smile, but sometimes your smile can be the source of your joy.&#8221;</p>
      <p>A Saturday saying, and a practical one — the smile does not have to wait for a reason. On a bright foothills morning with a full calendar, it can run the other way: smile first, and let the joy catch up.</p>
      <p class="meta">— Thich Nhat Hanh · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Winter Storm Warning — the Sierra above 3,500 feet, Sunday 10:00 AM through Monday 4:00 PM.</b> The National Weather Service upgraded the watch to a warning last night (issued Dec 18, 11:57 PM): moderate to heavy snow above 3,500 feet — <b>2 to 10 inches above 3,500 feet, 10 to 20 inches above 5,000</b>, with locally higher amounts at the peaks, a dusting possible down to 2,000 feet, and winds gusting as high as 65 mph. Snow levels start around 5,000–6,500 feet Sunday morning and lower to 2,000–3,000 feet by Monday morning; the heaviest snow rates — 1 to 2 inches an hour — are expected Sunday evening, and blowing snow could make crest travel very difficult. <b>Fiddletown itself carries no alert</b> and stays mostly on the rain side: rain Sunday afternoon with a 100% chance of precipitation, rain and snow likely Sunday night (low near 34) and Monday. Anyone with Sierra travel Sunday or Monday should plan around the storm, not through it.</p><p class="meta">Source: National Weather Service Sacramento — Winter Storm Warning for the Sierra Nevada of El Dorado, Amador, Calaveras and Tuolumne counties above 3,500 feet, checked 6:00 AM PT, Dec 19 · NWS forecast for the Fiddletown point (grid STO 66,60)</p></div>
    <div class="item"><p><b>CHP — a collision overnight at Lake Amador, with an ambulance en route.</b> The Stockton board carries a traffic collision reported at <b>1:06 AM</b> at <a href="https://maps.apple.com/?ll=38.30086,-120.88568&amp;q=7500+Lake+Amador+Dr">7500 Lake Amador Dr</a>, by Lake Amador near Ione — the board lists it as a collision with an ambulance en route and gives no further detail at the morning read. The board&#8217;s only other incident is a collision on eastbound SR-120 at the Main St off-ramp in Stockton (5:56 AM), out of the beat. Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Drytown or Volcano, nothing stands on SR-49, SR-88, SR-124, SR-104, SR-26 or SR-16 in the beat, and no chain-control posting stands on the board.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:03 AM PT, Dec 19 (board updated 6:03:09 AM) · Incident location pin verified against the named address before print</p></div>
    <div class="item"><p><b>Roads — Caltrans reports no restrictions on SR-88, SR-49, SR-124, SR-104, SR-26 or SR-16 in the beat at the morning read, and no open crossing carries chain control.</b> <b>I-80</b> over Donner Summit and <b>US-50</b> over Echo Summit stand open with no restrictions at the passes, as do SR-89 over Luther Pass, SR-267, SR-70 and SR-44. <b>The winter closures hold</b> on SR-4, SR-108, SR-120 and Monitor Pass, and SR-4&#8217;s open lower stretch (Cottage Springs to the Mt Reba Turnoff) still requires chains on all vehicles except four-wheel-drive with snow tires — the crest&#8217;s only chain requirement. The full 21-crossing table stands below — and all of it is expected to change when Sunday&#8217;s storm reaches the crest.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 6:02 AM PT, Dec 19 · CHP CAD Traffic — Stockton center, read 6:03 AM PT, Dec 19</p></div>
    <div class="item"><p><b>Weather — no alert in effect for Fiddletown; mostly sunny today, high near 61; mostly cloudy tonight, low near 45.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b> — the Winter Storm Warning above covers the Sierra crest, not the foothills. <b>Sunday:</b> rain after 3 PM, high near 58, south winds gusting to 35 mph, chance of precipitation 100%. <b>Sunday night:</b> rain, then rain and snow likely, low near 34. <b>Monday:</b> rain and snow likely, high near 42.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 6:00 AM PT, Dec 19</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:03 AM PT, Dec 19</p></div>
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 19 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A full Saturday — the weekend&#8217;s calm day, and the calendar knows it.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (540 published rows read this morning). Railbikes, Cars &amp; Coffee and the sourdough breakfast all start at 8:00 AM; <b>Wreaths Across America</b> gathers at Sunset View Cemetery at 9:00 AM; <b>Christmas Cookies and Barbera</b> pours at Dillian Wines from 11:00 AM; <b>Sherlock Holmes</b> plays Baker Street West at 2:00 PM; and tonight brings <b>Cash Blast</b> at Acorn Ridge at 6:00 PM, <b>Sweet Sally</b> at the Fiddletown Community Center at 7:00 PM, and the <b>Jackson Santa Patrol</b>&#8217;s fourth and final evening.</p>\n'
cards=today_intro
for slug in ["amador-rail-explorers-2026-12-19","amador-cars-and-coffee-2026-12-19","baked-in-amador-sourdough-breakfast-2026-12-19","wreaths-across-america-2026","amberley-snyder-clinic-ione-2026-12-19","christmas-cookies-and-barbera-2026-12-19","visit-wine-tree-farm-corinne-wines-2026-12-19","sherlock-holmes-and-the-true-believer-2026-12-19","cash-blast-acorn-ridge-2026-12-19","sweet-sally-2026","jackson-santa-patrol-2026","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Sun Dec 20:</b> <b>Amador Rail Explorers</b>, Ione, 8:00 AM · <b>Volcano Farmers Market</b>, Volcano, 9:00 AM · the <b>Amberley Snyder clinic</b> and <b>Wine Tree Farm &amp; Corinne Wines</b> run their second days · <b>Christmas A Cappella at Crush Pizzeria</b>, Plymouth, 3:00 PM · <b>Tamale Class with Chef Erik</b>, Volcano Union Inn, 4:30 PM · <b>Darin Sexton and Highway 49</b> at Feist Wines, Drytown. (Storm day — rain in the foothills, snow on the crest; check the Safety Wire before heading out.)</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 19</p></div>
    <div class="item"><p><b>Mon Dec 21:</b> a quiet Monday on the foothills calendar — no dated event in the beat stands in the database for the day. (Rain and snow likely in the foothills; the Winter Storm Warning runs to 4:00 PM.)</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 19</p></div>
    <div class="item"><p><b>Tue Dec 22:</b> <b>Coffee &amp; Conversations</b> at the Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 19</p></div>
    <div class="item"><p><b>Wed Dec 23:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 19</p></div>
    <div class="item"><p><b>Thu Dec 24 — Christmas Eve:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 19</p></div>
    <div class="item"><p><b>Fri Dec 25 — Christmas Day:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 19</p></div>
    <div class="item"><p><b>Sat Dec 26:</b> <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 19</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. The day&#8217;s standing notices are scheduled, not posted — the Sierra Winter Storm Warning for Sunday and tonight&#8217;s final run of Jackson&#8217;s Santa Patrol, both covered above. Today&#8217;s public business is in Today in the Foothills: Wreaths Across America at 9, cookies and Barbera at 11, and Sweet Sally in Fiddletown at 7.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 19</p></div>
  '''
html=replace_block(html,"community-wire",wire)

s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Sat Dec 19 — meet morning in Jackson.</b> <b>Amador Cars &amp; Coffee</b> fills the Raley&#8217;s lot from 8:00 AM (it stands in the events database, and in Today in the Foothills above). No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>Today&#8217;s pours stand in Today in the Foothills.</b> Christmas Cookies and Barbera at Dillian Wines and the Wine Tree Farm &amp; Corinne Wines visit carry the day, from the events database. Ahead: Darin Sexton and Highway 49 at Feist Wines in Drytown on Sun Dec 20, and Tapas Tuesday at Krissie Vineyards on Tue Dec 22 — all in The Week Ahead.</p><p class="meta">Source: the winery desk · Checked Dec 19</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December (its last were the Oct 30 winemaker dinner and Big Crush); Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 19</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

christmas='''
    <p class="meta" style="margin-bottom:6px">THE SEASON BEYOND THE FOOTHILLS · THE OLD GOLD RUSH TOWNS, ONE LINE EACH · FROM THE GAZETTE&#8217;S EVENTS DATABASE</p>
    <p>The foothills&#8217; own celebrations stay in Today in the Foothills, above. This is the wider ring — how the Gold Rush towns down the Mother Lode and over the ridge are doing Christmas this year.</p>
    <p style="margin-top:6px"><b>Wed Nov 25 – Sun Dec 20</b> · <a href="http://www.visittuolumne.com/eventdetail/2170/christmas-town-sonora-list-of-events-and-activities"><b>Christmas Town Sonora</b></a> — downtown Sonora turns out for the season: Christmas Tree Lane, Santa&#8217;s Village in Courthouse Park, and the lighting of the Red Church.</p>
    <p style="margin-top:6px"><b>TODAY, Sat Dec 19</b> · <a href="https://events.fiddletowngazette.com/?event=miners-christmas-columbia-2026#/event/miners-christmas-columbia-2026"><b>Miners Christmas</b></a> — Columbia State Historic Park, 12:00 PM (runs through Sun Dec 20).</p>
    <p style="margin-top:6px"><b>TODAY, Sat Dec 19</b> · <a href="https://events.fiddletowngazette.com/?event=country-christmas-old-town-auburn-2026-12-19#/event/country-christmas-old-town-auburn-2026-12-19"><b>Country Christmas in Old Town Auburn</b></a> — Old Town Auburn, 5:00 PM.</p>
    <p style="margin-top:6px"><b>From Fri Dec 4</b> · <a href="https://railtown1897.org/visit/events/polar"><b>Polar Express at Railtown 1897</b></a> — the Santa train out of Jamestown, 4:30 PM departures on select dates through the season.</p>
    <p style="margin-top:6px"><b>Sun Dec 20 — the season&#8217;s last</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Nevada City Victorian Christmas</b></a> — downtown Nevada City (Broad &amp; Commercial Streets), 1:30 PM — the season&#8217;s remaining date.</p>
    <p class="meta" style="margin-top:8px">The full season, town by town, lives in the <a href="https://events.fiddletowngazette.com/">Gold Country events database →</a></p>
  '''
html=replace_block(html,"gold-country-christmas",christmas,tag="section")

history='''
    <div class="hist-hl"><p>⭐ <b>1856: Jackson&#8217;s first legal hanging.</b> The desk dug the record back to 1848, as it does every morning, and today&#8217;s local find is a hard one, told straight. On <b>December 19, 1856</b>, Nathan Cottle was hanged in Jackson — the first legal hanging in Jackson and Amador County — for stabbing to death a young miner named Cole. The county was two years old, its courts were new, and the execution was carried out under the law those courts had just been built to keep. The town&#8217;s own history records a grim footnote: Cottle&#8217;s grave was robbed afterward, his body unearthed — a measure of how unsettled the place still was beneath its new institutions.</p></div>
    <p><b>1843 — A Christmas Carol is published (Dec 19)</b> — Charles Dickens&#8217; novella appears in London, written in a matter of weeks: Ebenezer Scrooge, the three ghosts, and Tiny Tim enter the language in time for Christmas, and the book has never been out of print since.</p>
    <p><b>1777 — Washington&#8217;s army reaches Valley Forge (Dec 19)</b> — about 12,000 men of the Continental Army march into winter quarters at Valley Forge, Pennsylvania, beginning the encampment that became the Revolution&#8217;s emblem of endurance.</p>
    <p><b>1972 — Apollo 17 splashes down (Dec 19)</b> — the last Apollo lunar mission returns safely to the Pacific, closing NASA&#8217;s program of crewed Moon landings; no one has walked on the Moon since.</p>
    <p class="meta" style="margin-top:8px">Sources: on-this-day entries (Dec 19) · Jackson town history (malakoff.com, drawing on Amador County Museum Archives material) · Checked Dec 19, 2026 · Staged in history/2026-12-19.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 18</h2>','<h2>📜 This Day in History — Dec 19</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 34 · Sat Dec 19, 2026</p>
    <h3 style="margin:4px 0 6px">Old St. Mary&#8217;s</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Rocklin&#8217;s Irish community started to raise funds to build their own church – it was St. Patrick&#8217;s Day; the year, 1881. Two years later this building was completed. Archbishop Joseph Alemany of San Francisco dedicated the building as St. Mary&#8217;s of the Assumption Catholic Church on August 13, 1883. St. Mary&#8217;s served the Catholic communities of Rocklin and Loomis for 100 years. In 1983 the congregation moved to a new facility, SS. Peter and Paul&#8217;s on Granite Drive. Ownership changed; the building served the Church of Religious Science, and later, the Baptist faith. Ultimately, Rocklin&#8217;s only remaining 19th Century public building fell to disrepair on a Front Street knoll 400 yards south of this spot. Rocklin Historical Society developed a plan to save St. Mary&#8217;s from demolition and restore her. The Keller family donated the building, the City of Rocklin established Heritage Park. On Sept. 17, 2005 hundreds of citizens pulled St. Mary&#8217;s to the park. Two years later on Sept. 21, 2007 a new steeple was lifted into place completing the restoration. More than 400 individuals and organizations had participated in the project. St. Mary&#8217;s was once again ready to serve the community as &#8216;Old St. Mary&#8217;s Chapel&#8217;. Erected by Rocklin Historical Society.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.790933,-121.238567&amp;q=Old+St.+Mary&#8217;s">5251 Front Street, Rocklin</a> — the marker stands on Front Street near Rocklin Road, on the right when traveling east, in Placer County. (The staged record&#8217;s plaque text was truncated; the desk completed it in full from the marker&#8217;s HMdb page before printing, per the standing rule.)</p>
    <p>A church the town literally pulled to safety — hundreds of Rocklin citizens hauled the 1883 building to Heritage Park in 2005 rather than see Rocklin&#8217;s last 19th-century public building demolished. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/old-st-marys.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=23004">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-19.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn in the south at 8 PM, the waxing gibbous Moon up from early afternoon"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — in the south at 8 PM, up all evening. The Moon is a waxing gibbous, about 76% lit, up from 1:04 PM — bright company when the clouds part.</p>
    <p>🌔 <b>Moon:</b> waxing gibbous — about 76% lit. It rose at 1:04 PM today and rides most of the night.</p>
    <p><b>Planets up:</b> Saturn takes the evening — in the south all night. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable — the Geminids are done:</b> the year&#8217;s most reliable meteor shower has faded; tonight&#8217;s bright Moon and building cloud would wash out stragglers in any case.</p>
    <p><b>Viewing note (honest):</b> tonight runs <b>mostly cloudy, low near 45</b> — a poor viewing night. Saturn through a gap in the cloud is the realistic hope; tomorrow&#8217;s storm closes the sky entirely.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 19, 2026 · Staged in sky/2026-12-19.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:16 AM · Sunset 4:44 PM — a 9-hour-28-minute day, at the shortest stretch of the year.</p>
    <p>Moon: waxing gibbous — about 76% lit. It rose at 1:04 PM today and rides most of the night.</p>
    <p>📅 A mostly sunny Saturday in the foothills. Today, Sat Dec 19, the foothills run on PST (standard time) until March. Ahead on the civic clock: the Winter Storm Warning covers the Sierra Sun 10 AM–Mon 4 PM, Wreaths Across America gathers in Jackson this morning, the Santa Patrol makes its final run tonight, and Christmas Day falls on Friday.</p>
    <p>Day 353 of 2026 · 12 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/bill-evans/117975">Bill Evans &amp; Jim Hall</a> — <a href="https://music.apple.com/us/album/undercurrent/724267459"><i>Undercurrent</i></a> (1962)</b></p>
    <p>A Saturday record back at piano-led home base — Evans in duo with guitarist Jim Hall, no rhythm section at all, on &#8220;My Funny Valentine,&#8221; &#8220;Skating in Central Park&#8221; and &#8220;Darn That Dream.&#8221; Two players finishing each other&#8217;s sentences, melody first and close as a whisper; the Quests will put every touch and string right in the room.</p>
    <p class="meta">Music Buddy's pick for Saturday, December 19, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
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
blk=sub(r'<p>The crest reads the same winter shape this evening:.*?</p>','<p>The crest reads the same winter shape this morning: <b>twelve crossings read fully open, seven are closed for the winter, and two are marked check before you go</b>. <b>SR-88 over Carson Pass stands open with no restrictions reported</b> — Caltrans&#8217; 6:02 AM report carries no restriction — and no open crossing carries chain control; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, Cottage Springs to the Mt Reba Turnoff, below the winter closure — the crest&#8217;s only chain requirement. I-80 runs open at Donner Summit and US-50 open at Echo Summit this morning. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. All of that is expected to change tomorrow: the Winter Storm Warning (Safety Wire) brings 10 to 20 inches above 5,000 feet Sunday into Monday, and chain control on the crest should be expected. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 6:02 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
blk=blk.replace('(Caltrans, 5:26 PM today)','(Caltrans, 6:02 AM today)')
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Fri Dec 18, 2026, 5:26 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Sat Dec 19, 2026, 6:02 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:03 AM today (two incidents, one in the beat at Lake Amador, no chain-control posting) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source line")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> What do you call Santa&#8217;s helpers\? …Subordinate Clauses\.</p>','<p><b>Today’s joke:</b> What does a gingerbread man put on his bed? …A cookie sheet.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What kind of room has no doors or windows\? — Answer: A mushroom\.</b></p>','<p><b>Yesterday&#8217;s riddle: What can fill a room without taking up any space? — Answer: Light.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What can fill a room without taking up any space\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What has hands but cannot clap?</p>',html,label="riddle new")

html=html.replace('pancakes. (209) 296-4301.','pancakes. <a href="tel:+12092964301">(209) 296-4301</a>.')
open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
