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

html=sub(r'<meta name="fg-edition" content="2026-12-06-evening">','<meta name="fg-edition" content="2026-12-07-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Monday, December 7, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌤️ Frost before 8 AM, then sunny today, high near 53°; clear tonight, low 39°; SR-88 over Carson Pass OPEN, no restrictions; Luther Pass (SR-89) is the crest&#8217;s only chain control; SR-49, SR-124 &amp; SR-104 clear in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Frost first, then a sunny Monday — Carson Pass open, Luther the crest&#8217;s only chain, and Jackson&#8217;s lights carrying a quiet foothills day <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The week opens the way the weekend closed — quiet and clear at the crest. Caltrans&#8217; 6:02 AM reports carry <b>no traffic restrictions at all on SR-88</b>, so <b>Carson Pass stands open and unchained</b> for a third straight morning, and <b>SR-89 over Luther Pass remains the only chained crossing</b> on the 21-crossing table. In the beat, <b>SR-49, SR-124, SR-104 and SR-26 carry no restrictions in Amador County</b>, and the CHP Stockton board holds <b>three incidents, none in the beat</b>. The National Weather Service calls for <b>areas of frost before 8 AM, then sunny, high near 53</b>, and <b>clear skies tonight, low near 39</b> — and <b>no NWS alert is in effect</b> for the Fiddletown point. The calendar itself takes a breath today: <b>no timed in-beat events stand for Monday</b> in the events database, and the day belongs to Jackson&#8217;s two season-long light displays, the <b>Tunnel of Lights</b> and the <b>Great Christmas Light Show</b>, burning on tonight. Tomorrow brings <b>Coffee &amp; Conversations</b> in Jackson and <b>Tapas Tuesday</b> in Plymouth. Tonight&#8217;s sky is moonless and clear — Saturn high in the south, and the Geminids a week from their peak. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;The obstacle is the path.&#8221;</p>
      <p>For a Monday that starts with frost on the windshield: the saying does not promise the obstacle away — it renames it. The frost, the quiet calendar, the week&#8217;s first small errand — none of it is in the way of the day. It is the day, and the path runs straight through it.</p>
      <p class="meta">— Zen proverb · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Roads — SR-88 over Carson Pass stands open with no restrictions; Luther Pass is the crest&#8217;s only chain control.</b> Caltrans&#8217; morning reports (6:02 AM) carry <b>no traffic restrictions on SR-88</b>, on <b>I-80</b> or on <b>US-50</b>. <b>SR-89 over Luther Pass still requires chains</b> on all vehicles except 4-wheel-drive with snow tires, from Pickett&#8217;s Junction to 2.7 miles south of the US-50 junction, and <b>Monitor Pass stays closed for the winter</b>. The winter closures hold on SR-4, SR-108 and SR-120, and the open lower stretches of SR-4 (Cottage Springs to the Mt. Reba turnoff) and SR-108 (Pinecrest to 13 miles east of Strawberry) still require chains below their closures. I-80&#8217;s standing item is the westbound truck brake check west of Nyack, with a dense fog advisory at the Bay Bridge; US-50 carries a dense fog advisory from Sacramento to the El Dorado County line. In the beat itself, <b>SR-49, SR-124, SR-104 and SR-26 carry no restrictions in Amador County</b> (SR-26&#8217;s one-way controlled traffic is far west, near SR-99 in San Joaquin County, nights through Dec 11). The full 21-crossing table stands below; the week&#8217;s full-fresh-read instruction closed with last night&#8217;s Evening edition, and this morning&#8217;s table is refreshed from today&#8217;s Caltrans reads of every California crossing route.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-36, SR-44, SR-70, SR-267, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 6:02 AM PT, Dec 7 · CHP CAD Traffic — Stockton center, read 6:01 AM PT, Dec 7</p></div>
    <div class="item"><p><b>Weather — no alert in effect; frost early, then sunny; clear tonight.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> areas of frost before 8 AM, then sunny, high near 53, with temperatures falling to around 47 in the afternoon, on a light north-northwest wind. <b>Tonight:</b> clear, low near 39. <b>Tuesday:</b> sunny, high near 55. Mind the frost on shaded roads and bridges on the early drive — it burns off fast in this sun.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 6:00 AM PT, Dec 7</p></div>
    <div class="item"><p><b>CHP board — three incidents at the morning read; none stands in the beat.</b> The Stockton center&#8217;s board, updated <b>6:01 AM</b>, holds <b>three incidents, all in the Stockton area</b>: two entries for one no-injury collision on northbound SR-99 at the Jack Tone Road on-ramp (5:38–5:41 AM, vehicles in the center divider, tow requested) and traffic control at a barn fire on Mundy Lane (5:32 AM). No chain-control posting for the Amador patch stands on the board this morning, and nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Volcano, Pine Grove or Martell, and nothing on SR-49, SR-88, SR-124, SR-104 or SR-26 as an incident.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:01 AM PT, Dec 7 (board updated 6:01:50 AM)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:01 AM PT, Dec 7</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('/tmp/events_all.json')) if e.get('slug')}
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 7 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A quiet Monday in the foothills — the season&#8217;s lights carry the day.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>no timed in-beat events stand today</b>, verified against the feed this morning (491 published rows read). What runs is the season itself: Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b>, both lit through Dec 31, stand below as the day&#8217;s cards. Tomorrow&#8217;s look-ahead: <b>Coffee &amp; Conversations</b> at the Chamber in Jackson, 8:00 AM, and <b>Tapas Tuesday at Krissie Vineyards</b> in Plymouth, 3:00 PM.</p>\n'
cards=today_intro
for slug in ["tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Tue Dec 8:</b> <b>Coffee &amp; Conversations</b>, Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 7</p></div>
    <div class="item"><p><b>Wed Dec 9:</b> <b>Amador All Stars</b> at Feist Wines, Drytown · <b>Wine Dinner with Chaim &amp; Elisheva of Di Arie Winery</b>, Taste Restaurant and Wine Bar, Plymouth, 6:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 7</p></div>
    <div class="item"><p><b>Thu Dec 10:</b> no timed events in the beat stand in the events database for Thursday — the season&#8217;s light displays carry the day, and the calendar builds toward the second weekend.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 7</p></div>
    <div class="item"><p><b>Fri Dec 11:</b> <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 7:00 PM · <b>Gill Landry with Kiki Cavazos</b> at Feist Wines, Drytown · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM · <b>Winterdance — a Celtic Christmas</b>, Sutter Creek Theatre, 8:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 7</p></div>
    <div class="item"><p><b>Sat Dec 12:</b> <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Christmas at the Castle</b>, Preston Castle, Ione, 10:00 AM · <b>Di Arie Holiday Party</b>, Mt Aukum, 11:00 AM · <b>Carols &amp; Cookies</b> at the Fiddletown Community Center, 1:00 PM (see the Center&#8217;s own section below) · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>Sutter Creek Parade of Lights</b>, 6:00 PM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 7</p></div>
    <div class="item"><p><b>Sun Dec 13:</b> <b>Scott Harvey Blend Experience</b>, Plymouth, 11:00 AM · <b>Plein Air Vineyards Holiday Lunch</b> at Taste, Plymouth, 12:30 PM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>On The Farce Day of Christmas — Sunday Matinee</b>, Volcano, 2:00 PM · the <b>Geminid Meteor Shower Night</b> at the Community Observatory, Placerville, from 10:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 7</p></div>
    <div class="item"><p><b>Mon Dec 14:</b> no timed events in the beat stand in the events database for Monday — the light displays run on, and the Geminids&#8217; peak night (Dec 13–14) closes the week&#8217;s sky.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 7</p></div>
  '''
html=replace_block(html,"week-events",week)

# Daily Question roll-over: Q6 result = "only a few readers" line; install Q7
html=sub(r'<div class="card" id="daily-q" data-date="2026-12-06" data-q="6">','<div class="card" id="daily-q" data-date="2026-12-07" data-q="7">',html,label="dq stamp")
html=sub(r'<p class="dq-q">How do you heat the house on a cold night\?</p>','<p class="dq-q">Do you keep a generator?</p>\n  <p class="dq-yesterday"><b>Yesterday:</b> Only a few readers weighed in — we&#8217;ll ask that one again another day.</p>',html,label="dq question+yesterday")
for old,new in [('dq-06-a','dq-07-a'),('dq-06-b','dq-07-b'),('dq-06-c','dq-07-c')]:
    html=sub(r'data-t="%s"'%old,'data-t="%s"'%new,html,label="dq token "+old)
html=sub(r'\s*<button type="button" class="dq-choice" data-t="dq-06-d" aria-pressed="false">A bit of everything</button>','',html,label="dq choice d removed (Q7 has 3 choices)")
for old,new in [('>Wood stove<','>Yes, and it&#8217;s ready<'),('>Propane<','>Yes, somewhere<'),('>Electric<','>No<')]:
    html=sub(re.escape(old),new,html,label="dq chip "+old)
html=sub(r'Today&#8217;s question concerns heating the house on a cold night\.','Today&#8217;s question concerns keeping a generator.',html,label="dq intro line")

# Community Center: next event is now Carols & Cookies, Sat Dec 12
s0,e0=block_span(html,"community-center")
blk=html[s0:e0]
newcard=card(ev["carols-and-cookies-2026"])
newcard=newcard.replace('<div class="ev-time">1:00 PM</div>','<div class="ev-time">Sat Dec 12<br><span>1:00 PM</span></div>').replace('Checked Dec 7','Checked Dec 7')
blk,n=re.subn(r'<article class="ev">.*?</article>',lambda _: newcard,blk,count=1,flags=re.S)
if n==0: raise SystemExit("cc card not found")
html=html[:s0]+blk+html[e0:]

# Car Shows: next meet Sat Dec 12
s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Mon Dec 7 — a quiet Monday on the circuit.</b> No meets stand today — the standing meets are Saturday affairs. The next meet morning is <b>Sat Dec 12</b> (Folsom / El Dorado Hills at El Dorado Hills Town Center, and Placerville), with <b>Amador Cars &amp; Coffee</b> back at Raley&#8217;s in Jackson on <b>Sat Dec 19</b>. No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

# Tasting Room: retire the two Dec 5-6 items (now past)
s0,e0=block_span(html,"tasting-room")
blk=html[s0:e0]
for pat in [r' <div class="item"><p><b>Start On Steiner Holiday Open House.*?</div>',r' <div class="item"><p><b>Fraser Family Vineyards.*?</div>']:
    blk,n=re.subn(pat,'',blk,count=1,flags=re.S)
    if n==0: raise SystemExit("tasting item not found: "+pat[:50])
html=html[:s0]+blk+html[e0:]

# Christmas in the Gold Country: drop past-only lines (Georgetown Dec 5-6, Hangtown Dec 6); Victorian dates forward
for pat,label in [(r'\s*<p style="margin-top:6px"><b>Sat–Sun Dec 5–6</b> · <a href="https://eldoradobuzz\.com/p/christmas-events-el-dorado-county-2026"><b>Georgetown Christmas Market</b></a>.*?</p>','georgetown'),
                  (r'\s*<p style="margin-top:6px"><b>Sun Dec 6</b> · <a href="https://eldoradobuzz\.com/p/christmas-events-el-dorado-county-2026"><b>Hangtown Christmas Parade</b></a>.*?</p>','hangtown')]:
    html,n=re.subn(pat,'',html,count=1,flags=re.S)
    if n==0: raise SystemExit(f"christmas line not found: {label}")
html=sub(r'<b>Dec 6, 9, 13, 16 &amp; 20</b>','<b>Dec 9, 13, 16 &amp; 20</b>',html,label="victorian dates")

history='''
    <div class="hist-hl"><p>⭐ <b>A date that needs no digging — 1941: the news from Pearl Harbor reaches the foothills.</b> The desk dug the record back to 1848, as it does every morning, and reports honestly: no in-beat item for December 7 stands in the local record it could verify. The day belongs, as it always will, to <b>Sunday, December 7, 1941</b> — the morning the Imperial Japanese Navy attacked the U.S. Pacific Fleet at Pearl Harbor, Hawaii, killing 2,403 Americans and bringing the United States into the Second World War the next day. In Amador County the news arrived the way it arrived everywhere in rural California: by radio, on a quiet Sunday, and then by word of mouth up every foothill road. The county&#8217;s young men enlisted in the days and weeks that followed; their names are on the honor rolls and memorials the paper passes all year. Eighty-five years on, the date still stops the presses here first.</p></div>
    <p><b>1787 — Delaware ratifies first (Dec 7)</b> — Delaware becomes the first state to ratify the U.S. Constitution, earning its standing as the First State.</p>
    <p><b>1917 — War widens (Dec 7)</b> — four days after Congress acts, the United States declares war on Austria-Hungary, formally joining the First World War on a second front.</p>
    <p><b>1869 — The James gang&#8217;s first bank (Dec 7)</b> — Jesse and Frank James rob the Daviess County Savings Association in Gallatin, Missouri — the robbery that opens the James brothers&#8217; outlaw career.</p>
    <p><b>1972 — Apollo 17 lifts off (Dec 7)</b> — the last Apollo mission to the Moon launches from Cape Kennedy; Eugene Cernan and Harrison Schmitt will be the last men to walk on its surface.</p>
    <p class="meta" style="margin-top:8px">Sources: National WWII Museum / U.S. Navy histories (Pearl Harbor) · HISTORY / on-this-day timelines (Delaware · Austria-Hungary declaration · James gang · Apollo 17) · Checked Dec 7, 2026 · Staged in history/2026-12-07.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 6</h2>','<h2>📜 This Day in History — Dec 7</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 22 · Mon Dec 7, 2026</p>
    <h3 style="margin:4px 0 6px">Foresthill School Bell</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;The first Foresthill School was established in 1858. This plaque presented on 100th Anniversary. P.T.A.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=39.020867,-120.8124&amp;q=Foresthill+School+Bell">24750 Main Street, Foresthill — on Main Street, 0.1 miles east of Church Street, at the front entrance of the old Foresthill Union Elementary</a>.</p>
    <p>A short plaque with a long memory behind it: Foresthill&#8217;s first school opened in 1858, in the first decade of the gold town on the Forest Hill Divide, and a century later — 1958 — the school&#8217;s Parent Teachers Association marked the anniversary by presenting this plaque, which stands with the school bell at the entrance of the old Foresthill Union Elementary on Main Street. The desk completed the plaque in full from the marker&#8217;s HMdb page before printing, as the feature promises. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/foresthill-school-bell.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=67719">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-07.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the south at 8 PM, no Moon in the evening sky, Jupiter rising late evening, Venus before dawn"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the south at 8 PM, up all evening. There is no Moon in the evening sky — the thin waning crescent rose at 6:10 AM and sets at 3:28 PM, so tonight&#8217;s sky is moonless and dark.</p>
    <p>🌒 <b>Moon:</b> waning crescent — 1% lit, two days from new. It rose at 6:10 AM today and sets at 3:28 PM today; the evening sky is moonless.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night. Jupiter rises late in the evening and is brilliant before dawn. Venus is a pre-dawn object only. Mercury is not an evening target tonight.</p>
    <p><b>Notable — the Geminids are building:</b> the year&#8217;s most reliable meteor shower peaks the night of Dec 13–14, and on a moonless, clear night like tonight, early Geminids are a real possibility late.</p>
    <p><b>Viewing note (honest):</b> tonight runs <b>clear, low near 39</b> — the best viewing sky of the week so far: Saturn should stand clear in the south all evening, and the late, moonless Geminid watch has a fair chance under these skies. Dress for the cold; the frost that started the day is back after dark.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 7, 2026 · Staged in sky/2026-12-07.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:07 AM · Sunset 4:42 PM — a 9-hour-35-minute day, near the shortest of the year.</p>
    <p>Moon: waning crescent — 1% lit. It rose at 6:10 AM today and sets at 3:28 PM today; the evening sky is moonless.</p>
    <p>📅 A sunny Monday in the foothills after early frost. Today, Mon Dec 7, the foothills run on PST (standard time) until March. Ahead on the civic clock: Carols &amp; Cookies at the Fiddletown Community Center on Sat Dec 12, and the Geminid meteor shower peaks the night of Dec 13–14.</p>
    <p>Day 341 of 2026 · 24 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b>Wynton Kelly — <a href="https://music.apple.com/gb/album/kelly-blue/826382990"><i>Kelly Blue</i></a> (1959)</b></p>
    <p>A Monday record back at piano-trio home base — Wynton Kelly with Paul Chambers and Jimmy Cobb, the Kind of Blue rhythm section, on &#8220;Kelly Blue,&#8221; &#8220;Green Dolphin Street&#8221; and &#8220;Willow Weep for Me.&#8221; Bluesy, swinging and melody first; Kelly&#8217;s touch will glow on the Quests.</p>
    <p class="meta">Music Buddy's pick for Monday, December 7, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    <p class="meta" style="margin-top:8px">Every pick so far stands in <a href="album-archive.html">The Album of the Day Archive</a>.</p>
  '''
html=replace_block(html,"album-of-the-day",album)

# Sierra Passes — standard refresh (the week's full-fresh-read instruction closed with the Dec 6 Evening edition)
html=sub(r'<p>The desk re-read <b>all 21 crossings fresh this evening</b>.*?</p>','<p>The crest holds its shape into the new week: <b>ten crossings read fully open, one carries chain control, seven are closed for the winter, and three are marked check before you go</b>. <b>SR-88 over Carson Pass stands open with no restrictions</b> (Caltrans, 6:02 AM today), joining I-80 and US-50, open and unchained. <b>SR-89 over Luther Pass remains the only chained crossing</b>; the winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road, and SR-4&#8217;s and SR-108&#8217;s open lower stretches still carry chain control below their closures. This morning&#8217;s table is refreshed from today&#8217;s Caltrans reads of every California crossing route (6:02 AM); the three Nevada-side rows carry their last known status with its read time stated, as they did last night. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
html=sub(r'\(Caltrans, 5:27 PM today\)','(Caltrans, 6:02 AM today)',html,label="passes row time 1")
html=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Sun Dec 6, 2026, 5:27 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Mon Dec 7, 2026, 6:02 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:01 AM today (three incidents, none in the beat, no chain-control posting for the Amador patch) · NDOT could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

# The Team Named for Us — retire in the Mon Dec 7 Morning build (per PUBLISHING.md)
html,n=re.subn(r'\s*<h2>🏈 The Team Named for Us</h2> <div class="card" id="team-named-for-us">.*?</div>','',html,count=1,flags=re.S)
if n==0: raise SystemExit("49ers card not found")

# Joke + riddle roll-over
html=sub(r'<p><b>Today’s joke:</b> Why did the banana go to the doctor\? …Because it wasn&#8217;t peeling well\.</p>','<p><b>Today’s joke:</b> What do elves learn in school? …The elf-abet.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What has words, but never speaks\? — Answer: A book\.</b></p>','<p><b>Yesterday&#8217;s riddle: What belongs to you, but everyone else uses it more than you do? — Answer: Your name.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What belongs to you, but everyone else uses it more than you do\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What can fill a room but takes up no space?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
