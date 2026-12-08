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

html=sub(r'<meta name="fg-edition" content="2026-12-07-evening">','<meta name="fg-edition" content="2026-12-08-morning">',html,label="fg-edition")
html=sub(r'<header class="masthead fx-leaves"','<header class="masthead fx-snow"',html,label="masthead fx rotation")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Tuesday, December 8, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ☀️ Sunny today, high near 55°; clear tonight, low 41°; SR-88 over Carson Pass OPEN, no restrictions; no chain control anywhere on the crest; SR-49, SR-124 &amp; SR-104 clear in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> A sunny Tuesday with the whole crest unchained — coffee in Jackson, tapas in Plymouth, and the new moon tonight <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The clear pattern holds for another day. Caltrans&#8217; 6:01 AM reports carry <b>no traffic restrictions on SR-88</b> and <b>no chain control anywhere on the 21-crossing table</b> — Carson Pass stands open, Luther Pass reads open with yesterday&#8217;s maintenance window behind it, and the winter closures (SR-4, SR-108, SR-120, Monitor Pass, the old Donner road) are the only closed crossings. In the beat, <b>SR-49, SR-124, SR-104 and SR-26 carry no restrictions in Amador County</b>, and the CHP Stockton board holds <b>three incidents, none in the beat</b>. The National Weather Service calls for <b>sunny skies, high near 55</b>, and <b>clear tonight, low near 41</b> — and <b>no NWS alert is in effect</b> for the Fiddletown point. The calendar wakes up a little today: <b>Coffee &amp; Conversations</b> at the Chamber in Jackson at 8:00 AM and <b>Tapas Tuesday at Krissie Vineyards</b> in Plymouth at 3:00 PM lead Today in the Foothills, with Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> burning on. Tonight the Moon turns new — a moonless sky for Saturn in the south and the building Geminids. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;The snow falls, each flake in its appropriate place.&#8221;</p>
      <p>For a clear Tuesday with no snow anywhere in the forecast: the saying is not about weather. It is about placement — each thing landing where it belongs. Coffee in Jackson, tapas in Plymouth, the lights on in their season: a day whose pieces are all in their appropriate places asks only that we notice.</p>
      <p class="meta">— Zen proverb · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Roads — no chain control anywhere on the crest; SR-88 over Carson Pass stands open with no restrictions.</b> Caltrans&#8217; morning reports (6:01 AM) carry <b>no traffic restrictions on SR-88</b>, on <b>I-80</b> or on <b>US-50</b>. On SR-89, <b>no chain control stands on Luther Pass</b> — the one-way controlled traffic at the Alpine/El Dorado County line was a Monday window (7:00 AM–4:00 PM, Dec 7) and has ended; <b>Monitor Pass stays closed for the winter</b>. The winter closures hold on SR-4, SR-108 and SR-120; SR-4&#8217;s open lower stretch (Cottage Springs to the Mt. Reba turnoff) still requires chains below its closure, while SR-108&#8217;s report lists no chain control on its open lower stretch. I-80&#8217;s standing items are the westbound truck brake check west of Nyack and dense fog advisories at the Bay Bridge and from the Yolo/Sacramento County line to the Sacramento/Placer County line. In the beat itself, <b>SR-49, SR-124, SR-104 and SR-26 carry no restrictions in Amador County</b> (SR-26&#8217;s one-way controlled traffic is far west, near SR-99 in San Joaquin County, nights through Dec 11). The full 21-crossing table stands below, refreshed this morning from Caltrans reads of every California crossing route.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-36, SR-44, SR-70, SR-267, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 6:01 AM PT, Dec 8 · CHP CAD Traffic — Stockton center, read 6:01 AM PT, Dec 8</p></div>
    <div class="item"><p><b>Weather — no alert in effect; sunny today, clear tonight.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> sunny, high near 55, with temperatures falling to around 50 in the afternoon, on a light northwest wind. <b>Tonight:</b> clear, low near 41. <b>Wednesday:</b> sunny, high near 58. The week&#8217;s first real change still waits offshore — a slight chance of light rain arrives late Thursday night into Friday morning.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 6:00 AM PT, Dec 8</p></div>
    <div class="item"><p><b>CHP board — three incidents at the morning read; none stands in the beat.</b> The Stockton center&#8217;s board, updated <b>6:01 AM</b>, holds <b>three incidents</b>: a solo-vehicle collision into a pole on SR-4 at Hunt Road in the San Andreas area (4:33 AM, Calaveras County — the morning&#8217;s closest incident, outside the beat), defective traffic signals at O&#8217;Byrnes Ferry Road (4:58 AM), and a traffic hazard — pallet debris in the lanes — on southbound I-5 at the Eighth Street off-ramp in Stockton (5:30 AM). No chain-control posting stands on the board this morning, and nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Volcano, Pine Grove or Martell, and nothing on SR-49, SR-88, SR-124, SR-104 or SR-26 as an incident.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:01 AM PT, Dec 8 (board updated 6:01:53 AM)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:01 AM PT, Dec 8</p></div>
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 8 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A Tuesday with two appointments and the season&#8217;s lights.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (495 published rows read this morning). The day opens with <b>Coffee &amp; Conversations</b> in Jackson and closes its timed run with <b>Tapas Tuesday</b> in Plymouth; Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b>, both lit through Dec 31, stand below as the day&#8217;s season cards. Tomorrow&#8217;s look-ahead: <b>Amador All Stars</b> at Feist Wines in Drytown, and the <b>Di Arie wine dinner</b> at Taste in Plymouth, 6:00 PM.</p>\n'
cards=today_intro
for slug in ["coffee-conversations-2026-12-08","tapas-tuesday-krissie-vineyards-2026-12-08","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Wed Dec 9:</b> <b>Amador All Stars</b> at Feist Wines, Drytown · <b>Wine Dinner with Chaim &amp; Elisheva of Di Arie Winery</b>, Taste Restaurant and Wine Bar, Plymouth, 6:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 8</p></div>
    <div class="item"><p><b>Thu Dec 10:</b> no timed events in the beat stand in the events database for Thursday — the season&#8217;s light displays carry the day, and the calendar builds toward the second weekend.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 8</p></div>
    <div class="item"><p><b>Fri Dec 11:</b> <b>La Mesa &#8220;Big Brain&#8221; Trivia Night</b>, Sutter Creek, 5:00 PM · <b>Pizza Festa with the ACUSD High School Band</b> at Domenico Winery, Ione, 5:00 PM · <b>Gill Landry with Kiki Cavazos</b> at Feist Wines, Drytown · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM · <b>Winterdance — a Celtic Christmas</b>, Sutter Creek Theatre, 8:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 8</p></div>
    <div class="item"><p><b>Sat Dec 12:</b> <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Christmas at the Castle</b>, Preston Castle, Ione, 10:00 AM · <b>Vino Noceto Holiday Market</b>, Plymouth, 11:00 AM · <b>Di Arie Holiday Party</b>, Mt Aukum, 11:00 AM · <b>Carols &amp; Cookies</b> at the Fiddletown Community Center, 1:00 PM (see the Center&#8217;s own section below) · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>Sutter Creek Parade of Lights</b>, 6:00 PM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM · <b>Laura Benitez</b> at Feist Wines, Drytown.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 8</p></div>
    <div class="item"><p><b>Sun Dec 13:</b> <b>Scott Harvey Blend Experience</b>, Plymouth, 11:00 AM · <b>Plein Air Vineyards Holiday Lunch</b> at Taste, Plymouth, 12:30 PM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>On The Farce Day of Christmas — Sunday Matinee</b>, Volcano, 2:00 PM · the <b>Geminid Meteor Shower Night</b> at the Community Observatory, Placerville, from 10:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 8</p></div>
    <div class="item"><p><b>Mon Dec 14:</b> no timed events in the beat stand in the events database for Monday — the light displays run on, and the Geminids&#8217; peak night (Dec 13–14) closes the week&#8217;s sky.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 8</p></div>
    <div class="item"><p><b>Tue Dec 15:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 8</p></div>
  '''
html=replace_block(html,"week-events",week)

# Daily Question: un-nest from #dq-intro (intro retires Dec 8 per PUBLISHING.md) + roll to Q8
s0,e0=block_span(html,"dq-intro")
blk=html[s0:e0]
ms,me=block_span(blk,"daily-q")
inner_dq=blk[ms-0:me]  # content between the daily-q div tags, relative slice below recomputed properly
# extract the whole daily-q element from blk
m=re.search(r'<div class="card" id="daily-q"[^>]*>',blk)
el_start=m.start()
# find its matching close: the daily-q element ends right before the dq-intro close; blk ends with '</div>\n' structure — take from el_start to the last '</div>' occurrence that closes daily-q: the segment ends with '</div>\n' for daily-q then blk remainder
seg=blk[el_start:]
# daily-q element = up to the first '\n</div>\n' that closes it: its content has no nested div except dq-choices (one level)
depth=0; end=None
for mm in re.finditer(r'</?div\b[^>]*>',seg):
    if mm.group(0).startswith('</'):
        depth-=1
        if depth==0: end=mm.end(); break
    else: depth+=1
dq_el=seg[:end]
new_dq='''<div class="card" id="daily-q" data-date="2026-12-08" data-q="8">
  <p class="dq-kicker">The Daily Question</p>
  <p class="dq-q">At home: well water or city water?</p>
  <p class="dq-yesterday"><b>Yesterday:</b> Only a few readers weighed in — we&#8217;ll ask that one again another day.</p>
  <div class="dq-choices">
    <button type="button" class="dq-choice" data-t="dq-08-a" aria-pressed="false">Well</button>
    <button type="button" class="dq-choice" data-t="dq-08-b" aria-pressed="false">City</button>
    <button type="button" class="dq-choice" data-t="dq-08-c" aria-pressed="false">Both</button>
  </div>
  <p class="dq-note" role="status" hidden></p>
  <p class="meta dq-fine">A straw poll, not a ballot — one tap counts your answer. No name, no form, nothing stored but the count. Yesterday&#8217;s answer leads this box each morning.</p>
</div>'''
html=html[:s0]+new_dq+html[e0:]

# Community Center: refresh checked date
html=sub(r'(carols-and-cookies-2026">events database</a> published feed · Checked Dec 7)','carols-and-cookies-2026">events database</a> published feed · Checked Dec 8',html,label="cc checked date")

# Car Shows: today line
s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Tue Dec 8 — a quiet Tuesday on the circuit.</b> No meets stand today — the standing meets are Saturday affairs. The next meet morning is <b>Sat Dec 12</b> (Folsom / El Dorado Hills at El Dorado Hills Town Center, and Placerville), with <b>Amador Cars &amp; Coffee</b> back at Raley&#8217;s in Jackson on <b>Sat Dec 19</b>. No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

history='''
    <div class="hist-hl"><p>⭐ <b>The day after Pearl Harbor — 1941: the United States declares war on Japan.</b> The desk dug the record back to 1848, as it does every morning, and reports honestly: no in-beat item for December 8 stands in the local record it could verify. The day belongs to <b>Monday, December 8, 1941</b> — the morning after Pearl Harbor, when Congress, at President Franklin D. Roosevelt&#8217;s asking, declared war on the Empire of Japan, and the foothills&#8217; quiet Sunday of radio news became a country at war. Amador County&#8217;s young men were already lining up at recruiting offices; within the year the county&#8217;s gold mines would be ordered closed as non-essential to the war effort, and the Mother Lode&#8217;s working life would turn on its head.</p></div>
    <p><b>1863 — Lincoln&#8217;s hand extended (Dec 8)</b> — President Abraham Lincoln issues the Proclamation of Amnesty and Reconstruction, offering pardon to Confederates who swear loyalty — the first sketch of how the Union might be put back together.</p>
    <p><b>1963 — A kidnapping at the lake (Dec 8)</b> — Frank Sinatra Jr., 19, is kidnapped from Harrah&#8217;s at Lake Tahoe, on the Sierra&#8217;s own rim; he is released two days later after a $240,000 ransom is paid.</p>
    <p><b>1980 — John Lennon killed (Dec 8)</b> — John Lennon is shot outside the Dakota in New York City, hours after signing an autograph for the man who killed him. He was 40.</p>
    <p class="meta" style="margin-top:8px">Sources: U.S. Congress / National Archives (declaration of war, Dec 8, 1941) · HISTORY / on-this-day timelines (Lincoln proclamation · Sinatra Jr. kidnapping · Lennon) · Checked Dec 8, 2026 · Staged in history/2026-12-08.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 7</h2>','<h2>📜 This Day in History — Dec 8</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 23 · Tue Dec 8, 2026</p>
    <h3 style="margin:4px 0 6px">Robinson&#8217;s Ferry — California Historical Landmark No. 276</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;In 1848 John W. Robinson and Stephen Mead established ferry transport for freight, animals and persons across river. In 1856 Harvey Wood purchased interest and later acquired property which was maintained by Wood family until 1911. Charges were 50 cents for each passenger, horse, jenny or other animal.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.009083,-120.50475&amp;q=Robinson&#8217;s+Ferry">State Highway 49, 5.6 miles south of Angels Camp and 0.3 miles north of New Melones Reservoir</a> — on the left when traveling south, above the Stanislaus River crossing.</p>
    <p>Before the bridges, the rivers were the Mother Lode&#8217;s toll gates, and this was one of the first: Robinson and Mead&#8217;s ferry crossed the Stanislaus at the foot of Carson Hill from 1848, carrying the freight, animals and persons the plaque counts at fifty cents a head. The Wood family kept the crossing from 1856 to 1911. The marker was erected in 1949 by the California Centennial Commission, its base furnished by the Angels Camp Lions Club. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/robinsons-ferry.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=6845">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-08.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the south at 8 PM, no Moon in the evening sky, Jupiter rising late evening, Venus before dawn"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the south at 8 PM, up all evening. There is no Moon in the evening sky — the Moon turns new tonight, rose at 7:10 AM and sets at 4:12 PM, so the sky is as dark as December gives.</p>
    <p>🌑 <b>Moon:</b> new tonight — 0% lit. It rose at 7:10 AM today and sets at 4:12 PM today; the evening sky is moonless.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night. Jupiter rises late in the evening and is brilliant before dawn. Venus is a pre-dawn object only. Mercury is not an evening target tonight.</p>
    <p><b>Notable — the Geminids are building:</b> the year&#8217;s most reliable meteor shower peaks the night of Dec 13–14, and on a moonless, clear night like tonight, early Geminids are a real possibility late.</p>
    <p><b>Viewing note (honest):</b> tonight runs <b>clear, low near 41</b> — a second straight fine viewing night: Saturn clear in the south all evening, and the late, moonless Geminid watch has a fair chance under these skies.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 8, 2026 · Staged in sky/2026-12-08.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:08 AM · Sunset 4:41 PM — a 9-hour-33-minute day, near the shortest of the year.</p>
    <p>Moon: new tonight — 0% lit. It rose at 7:10 AM today and sets at 4:12 PM today; the evening sky is moonless.</p>
    <p>📅 A sunny Tuesday in the foothills. Today, Tue Dec 8, the foothills run on PST (standard time) until March. Ahead on the civic clock: the Di Arie wine dinner at Taste in Plymouth on Wed Dec 9, Carols &amp; Cookies at the Fiddletown Community Center on Sat Dec 12, and the Geminid meteor shower peaks the night of Dec 13–14.</p>
    <p>Day 342 of 2026 · 23 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b>Fortunate Youth — <a href="https://music.apple.com/us/album/its-all-a-jam/1845401861"><i>It&#8217;s All a Jam</i></a> (2013)</b></p>
    <p>A Tuesday record from Dave&#8217;s reggae-rock shelf — Fortunate Youth&#8217;s Hermosa Beach roots-reggae at its warmest, with &#8220;Trippin,&#8221; &#8220;Love Is the Most High&#8221; and &#8220;Sweet Love.&#8221; Easy melody up top, harmonies stacked, and a proper dub bottom end underneath; the Martin Logan sub will earn its keep.</p>
    <p class="meta">Music Buddy's pick for Tuesday, December 8, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    <p class="meta" style="margin-top:8px">Every pick so far stands in <a href="album-archive.html">The Album of the Day Archive</a>.</p>
  '''
html=replace_block(html,"album-of-the-day",album)

# Sierra Passes — standard refresh from this morning's Caltrans reads
s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest stands open into the night:.*?</p>','<p>The crest holds its shape into Tuesday: <b>eleven crossings read fully open, none carries chain control, seven are closed for the winter, and three are marked check before you go</b>. <b>SR-88 over Carson Pass stands open with no restrictions</b> (Caltrans, 6:01 AM today), joining I-80 and US-50, open and unchained. <b>SR-89 over Luther Pass reads open</b> — yesterday&#8217;s one-way maintenance window at the Alpine/El Dorado County line has ended. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road, and SR-4&#8217;s open lower stretch still carries chain control below its closure. This morning&#8217;s table is refreshed from today&#8217;s Caltrans reads of every California crossing route (6:01 AM); the three Nevada-side rows carry their last known status with its read time stated, as they did last night. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
blk=blk.replace('(Caltrans, 5:26 PM today)','(Caltrans, 6:01 AM today)')
blk=blk.replace('SR-89&#8217;s evening reports carry no restriction north of Truckee','SR-89&#8217;s morning reports carry no restriction north of Truckee')
blk=blk.replace('the road&#8217;s controls stand at the Monitor Pass closure, below — the one-way maintenance window near Luther Pass ended at 4:00 PM today','the road&#8217;s controls stand at the Monitor Pass closure, below — the one-way maintenance window near Luther Pass ran Monday and has ended')
blk=blk.replace('no fresher county read this evening','no fresher county read this morning')
blk=blk.replace('NDOT could not be freshly read this evening, Mon Dec 7','NDOT could not be freshly read this morning, Tue Dec 8')
blk=blk.replace('<b>Open</b> — no chain control; the one-way controlled traffic at the Alpine/El Dorado County line ran 7:00 AM to 4:00 PM today (Mon Dec 7) for maintenance and that window has closed','<b>Open</b> — no chain control; the one-way controlled traffic at the Alpine/El Dorado County line ran 7:00 AM to 4:00 PM yesterday (Mon Dec 7) for maintenance and that window has closed')
blk=blk.replace('the evening report lists no chain control on the open lower stretch below the closure','the morning report lists no chain control on the open lower stretch below the closure')
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Tue Dec 8, 2026, 6:01 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:01 AM today (three incidents, none in the beat, no chain-control posting for the Amador patch) · NDOT could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source line")
html=html[:s0]+blk+html[e0:]

# Joke + riddle roll-over (fresh set verified against the full ledger)
html=sub(r'<p><b>Today’s joke:</b> What do elves learn in school\? …The elf-abet\.</p>','<p><b>Today’s joke:</b> Why did the Christmas tree go to the barber? …It needed a trim.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What belongs to you, but everyone else uses it more than you do\? — Answer: Your name\.</b></p>','<p><b>Yesterday&#8217;s riddle: What can fill a room but takes up no space? — Answer: Light.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What can fill a room but takes up no space\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What is full of holes but still holds water?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
