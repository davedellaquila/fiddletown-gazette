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

html=sub(r'<meta name="fg-edition" content="2026-12-04-evening">','<meta name="fg-edition" content="2026-12-05-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Saturday, December 5, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<header class="masthead fx-snow">','<header class="masthead fx-leaves">',html,label="masthead fx")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ☀️ Frost, then patchy fog early; sunny today, high near 50°; mostly cloudy tonight, low 36°; chain control on SR-88 over Carson Pass &amp; SR-89 over Luther Pass; SR-49, SR-124 &amp; SR-104 clear in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> The season&#8217;s biggest Saturday in the foothills — Plymouth&#8217;s Christmas Market, the Steiner Road open house and Mistletoe on Main, on a sunny day after frost <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The foothills wake to <b>frost and patchy fog</b>, then the National Weather Service calls today <b>sunny, high near 50</b>, and tonight <b>mostly cloudy, low near 36</b> — and <b>no NWS alert is in effect</b> for the Fiddletown point. The CHP&#8217;s Stockton board stood <b>completely empty</b> at the morning read — not one incident in the beat — and the crest has loosened: the chains have <b>lifted on I-80 and US-50</b>, and chain control this morning stands only on <b>SR-88 over Carson Pass</b> and <b>SR-89 over Luther Pass</b>, while <b>SR-49, SR-124 and SR-104 read clear</b>. Down here, it is the season&#8217;s biggest Saturday: <b>Plymouth&#8217;s Christmas Market</b> and the <b>Start on Steiner Holiday Open House</b> open at 11:00 AM, <b>Mistletoe on Main Street</b> lights Amador City at 5:00 PM, the <b>Sutter Creek Christmas Open House</b> runs its second night with the <b>Las Posadas Candlelight Walk</b>, and <b>Amador Cars &amp; Coffee</b> starts the day in Jackson — <b>nineteen in-beat events</b> in all, every one built from the events database. Mind the frost on shaded roads early. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;Meditation in the midst of activity is a thousand times superior to meditation in stillness.&#8221;</p>
      <p>For the season&#8217;s busiest Saturday: Hakuin&#8217;s saying turns the usual advice around — the still point is not found by escaping the market crowds and the open-house rounds, but in the middle of them. A foothills Saturday, fully lived, can be its own kind of meditation.</p>
      <p class="meta">— Hakuin · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Roads — chain control stands on SR-88 and Luther Pass; the foothill highways are clear, and the crest chains have lifted on I-80 and US-50.</b> Caltrans&#8217; morning reports (6:01 AM) require <b>chains on all vehicles except 4-wheel-drive with snow tires on SR-88 over Carson Pass</b>, from the Amador County side to 5 miles west of Pickett&#8217;s Junction, and the same requirement on <b>SR-89 over Luther Pass</b>, from Pickett&#8217;s Junction to 2.7 miles south of the US-50 junction. In the beat itself, <b>SR-49, SR-124, SR-104 and SR-26 carry no restrictions</b>. Over the crest, yesterday&#8217;s chain control has <b>lifted on I-80 over Donner Summit and US-50 over Echo Summit</b> (westbound trucks still stop at the brake-check area west of Nyack, and a dense fog advisory stands on US-50 from Sacramento to the El Dorado County line); chain control also stands on the open lower stretches of <b>SR-4 below its winter closure</b> (Cottage Springs to the Mt. Reba turnoff) and <b>SR-108</b> (Pinecrest to east of Strawberry). The CHP board carries <b>no Amador / Calaveras chain-control posting this morning</b> — the SR-88 requirement above rests on Caltrans. The full 21-crossing table stands below, re-read fresh this morning.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, I-80, US-50, SR-4 &amp; SR-108, checked 6:01 AM PT, Dec 5 · CHP CAD Traffic — Stockton center, read 6:07 AM PT, Dec 5</p></div>
    <div class="item"><p><b>Weather — no alert in effect; frost and patchy fog first, then sun.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> areas of frost before 9 AM, then patchy fog, then sunny, high near 50, temperatures falling to around 43 in the afternoon, on a light south wind. <b>Tonight:</b> mostly cloudy, low near 36. <b>Sunday:</b> frost before 8 AM, then partly sunny, high near 50. Mind icy patches on shaded roads early, and cover tender plants again tonight.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 6:00 AM PT, Dec 5</p></div>
    <div class="item"><p><b>CHP board — empty at the morning read.</b> The Stockton center&#8217;s board, updated <b>6:07 AM</b>, lists <b>zero incidents</b> — the empty board was confirmed on repeated checks from 6:02 to 6:07 AM, and the page itself was verified live against other centers. Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Volcano, Pine Grove or Martell, nothing on SR-49, SR-88, SR-124, SR-104 or SR-26, and no chain-control posting stands on the board this morning.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:02–6:07 AM PT, Dec 5</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:07 AM PT, Dec 5</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('/tmp/events_all.json')) if e.get('slug')}
byname={}
for e in json.load(open('/tmp/events_all.json')):
    byname.setdefault((e['name'],e['start_date']),e)
def esc(t):
    return (t or '').replace('&','&amp;').replace('’','&#8217;').replace('‘','&#8216;').replace('“','&#8220;').replace('”','&#8221;').replace('–','&#8211;')
def fmt_time(t):
    if not t: return "All day"
    h=int(t[:2]); m=t[3:5]; ap="AM" if h<12 else "PM"; h12=h%12 or 12
    return f"{h12}:{m} {ap}"
def card(e,desc_override=None):
    slug=e.get('slug'); name=esc(e['name']); venue=esc(e['location']); host=esc(e.get('host_org') or 'host not named in the record')
    desc=esc((desc_override if desc_override is not None else (e.get('short_description') or e.get('description') or '')).strip())
    if len(desc)>260: desc=desc[:257].rsplit(' ',1)[0]+'…'
    time=fmt_time(e.get('start_time'))
    mq=venue.replace(' ','+').replace(',','%2C').replace('&','%26')
    if slug:
        srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 5 · Host: {host}'
    else:
        srcline=f'Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 5 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>The season&#8217;s biggest Saturday — nineteen in-beat events today.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>nineteen in-beat events stand today</b>, listed below as cards in time order, verified against the feed this morning. Plymouth carries the day — the <b>Christmas Market</b> and the <b>Start on Steiner Holiday Open House</b> both open at 11:00 AM — Amador City lights <b>Mistletoe on Main Street</b> at 5:00 PM, and Sutter Creek runs its <b>Christmas Open House</b> second night with the <b>Las Posadas Candlelight Walk</b>. Tomorrow&#8217;s look-ahead: the <b>Start on Steiner</b> second day, the <b>Volcano Farmers Market</b>, the <b>Holiday Extravaganza</b> in Pine Grove at 3:00 PM, and <b>Game Day</b> at the Fiddletown Community Center at 3:00 PM.</p>\n'
cards=today_intro
for slug in ["baked-in-amador-sourdough-breakfast-2026-12-05","amador-cars-and-coffee-2026-12-05","besties-vendor-event","plymouth-christmas-market-2026","start-on-steiner-holiday-open-house-2026-12-05","tiny-tims-christmas-carol-2026-12-05","mistletoe-on-main-street"]:
    cards+="\n"+card(ev[slug])
cards+="\n"+card(byname[("Christmas in Ioneberry R.F.D.","2026-12-05")],"Cornerstone Church of Ione's Christmas dinner theater, inspired by The Andy Griffith Show — doors open 5:30 PM, tickets $30 at cornerstoneione.org/dinnertheater.")
for slug in ["sutter-creek-open-house-2026","sutter-creek-las-posadas-candlelight-walk-2026","cash-blast-acorn-ridge-2026-12-05","summer-night-city-abba-tribute-2026-12-05","stealing-the-covers-feist-wines","sha-na-now","on-the-farce-day-of-christmas-2026-12-05","amador-city-holiday-market-2026","holiday-wreath-making-fraser-2026","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Sun Dec 6:</b> <b>Volcano Farmers Market</b>, Main Street, Volcano, 9:00 AM · <b>Start on Steiner Holiday Open House</b> second day, Plymouth, 11:00 AM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>On The Farce Day of Christmas — Sunday Matinee</b>, Volcano, 2:00 PM · <b>2026 Holiday Extravaganza</b>, Community Church of Pine Grove, 3:00 PM · <b>Game Day!</b> at the Fiddletown Community Center, 3:00 PM (see the Center&#8217;s own section below).</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 5</p></div>
    <div class="item"><p><b>Mon Dec 7 — a quiet Monday:</b> no timed events in the beat stand in the events database for Monday — the season&#8217;s light displays run on, and the calendar rests before its second full week.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 5</p></div>
    <div class="item"><p><b>Tue Dec 8:</b> <b>Coffee &amp; Conversations</b>, Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 5</p></div>
    <div class="item"><p><b>Wed Dec 9:</b> <b>Amador All Stars</b> at Feist Wines, Drytown · <b>Wine Dinner with Chaim &amp; Elisheva of Di Arie Winery</b>, Taste Restaurant and Wine Bar, Plymouth, 5:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 5</p></div>
    <div class="item"><p><b>Thu Dec 10:</b> no timed events in the beat stand in the events database for Thursday — the season&#8217;s light displays carry the day, and the calendar builds toward the second weekend.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 5</p></div>
    <div class="item"><p><b>Fri Dec 11:</b> <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 7:00 PM · <b>Gill Landry with Kiki Cavazos</b> at Feist Wines, Drytown · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM · <b>Winterdance — a Celtic Christmas</b>, Sutter Creek Theatre, 8:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 5</p></div>
    <div class="item"><p><b>Sat Dec 12:</b> <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Di Arie Holiday Party</b>, Mt Aukum, 11:00 AM · <b>Carols &amp; Cookies</b> at the Fiddletown Community Center, 1:00 PM (see the Center&#8217;s own section below) · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>Sutter Creek Parade of Lights</b>, 6:00 PM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 5</p></div>
  '''
html=replace_block(html,"week-events",week)

# Community Center: refresh checks
s0,e0=block_span(html,"community-center")
blk=html[s0:e0].replace("Checked Dec 4","Checked Dec 5")
html=html[:s0]+blk+html[e0:]

# Car Shows: today's item
s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Sat Dec 5 — meet morning.</b> <b>Amador Cars &amp; Coffee</b> runs this morning at Raley&#8217;s in Jackson (1st Saturday, 8:00 AM — it also stands as a card in Today in the Foothills), and the <b>Folsom / El Dorado Hills</b> meet runs 7:00–9:30 AM at El Dorado Hills Town Center (Dec 5 is a 1st Saturday), with <b>Placerville Cars &amp; Coffee</b> on Saturday morning at Hangtown Village Square. No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

# Christmas in the Gold Country: drop the two Dec 4-only lines (past after today)
for pat,label in [(r'<p style="margin-top:6px"><b>Fri Dec 4</b> · <a href="https://www\.visittuolumne\.com/events"><b>Twain Harte Winter Wonderland Parade</b></a>.*?</p>\s*','twain harte'),
                  (r'<p style="margin-top:6px"><b>Fri Dec 4</b> · .*?<b>Murphys Christmas Open House</b>.*?</p>\s*','murphys')]:
    html,n=re.subn(pat,lambda _: '',html,count=1,flags=re.S)
    if n==0: raise SystemExit(f"christmas line not found: {label}")

history='''
    <div class="hist-hl"><p>⭐ <b>From our own hills&#8217; founding story, 178 years ago today — 1848: President Polk confirms California&#8217;s gold to Congress, and the rush is on.</b> The desk dug the record back to 1848, as it does every morning, and today the dig strikes the vein itself. In his fourth annual message to Congress on <b>Tuesday, December 5, 1848</b>, President <b>James K. Polk</b> tells the nation that the accounts of gold in California &#8220;are of such an extraordinary character as would scarcely command belief were they not corroborated by the authentic reports of officers in the public service&#8221; — laying before Congress Col. Richard Mason&#8217;s official report, with some 4,000 men already digging. James Marshall&#8217;s January discovery at Sutter&#8217;s Mill had reached the East Coast as rumor; the President&#8217;s word makes it fact — and the rush that follows in 1849 builds Fiddletown and every Mother Lode town on the map.</p></div>
    <p><b>1933 — Prohibition ends (Dec 5)</b> — Utah ratifies the 21st Amendment, the 36th state to do so, repealing national Prohibition after nearly fourteen years.</p>
    <p><b>1955 — The Montgomery bus boycott begins (Dec 5)</b> — four days after Rosa Parks&#8217;s arrest, Black riders in Montgomery, Alabama stay off the city buses; the boycott runs 381 days and ends with desegregated buses. The AFL and CIO also merge this day, forming the AFL-CIO.</p>
    <p><b>1945 — Flight 19 vanishes over the Atlantic (Dec 5)</b> — five Navy torpedo bombers on a training flight out of Fort Lauderdale disappear with all 14 airmen; a rescue seaplane sent after them is lost too, feeding the Bermuda Triangle legend.</p>
    <p><b>1901 — Walt Disney is born in Chicago (Dec 5)</b> — the animator who builds an empire on a mouse, born above his father&#8217;s carpentry shop on Tripp Avenue.</p>
    <p class="meta" style="margin-top:8px">Sources: Polk&#8217;s Fourth Annual Message, Dec 5, 1848 (American Presidency Project / Teaching American History) · Congressional Record, Oct 9, 1998 · HISTORY / on-this-day timelines (Prohibition repeal · Montgomery boycott · Flight 19 · Disney) · Checked Dec 5, 2026 · Staged in history/2026-12-05.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 4</h2>','<h2>📜 This Day in History — Dec 5</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 20 · Sat Dec 5, 2026</p>
    <h3 style="margin:4px 0 6px">Indian Gulch</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Indian Gulch was one of the earliest settlements in Mariposa County. Originally called Santa Cruz. The town adapted the new name when the post office opened as another Santa Cruz already existed. James Morton was the first postmaster. During its heyday, Indian Gulch had several hundred residents. The Catholic Church, school, hotels and saloons flourished. J. G. J. Moray, a Frenchman, opened the first mercantile store, The French Company. The later notorious Joaquin Murietta was employed here. Another prominent merchant, Antonio Chichizola, later moved to San Francisco and became the first president of the Bank of Italy, now the Bank of America. Andrew Cathay settled here in 1852, before starting the farming community of Cathey&#8217;s Valley. The last descendent of pioneer family, Angie Solari, died-1980. Erected 1995 by Matuca Chapter 1849, E Clampus Vitus.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=37.438883,-120.19695&amp;q=Indian+Gulch">On Indian Gulch Extension, 0.2 miles south of Indian Gulch Road, on the right when traveling south — about 4 miles south of Hornitos, just outside the Santa Cruz Cemetery</a>.</p>
    <p>One of Mariposa County&#8217;s earliest settlements, and a town with remarkable threads running out of it: Joaquin Murrieta worked here before his legend began, and merchant Antonio Chichizola went on to found what became the Bank of America. The staged catalog text was cut short at the Angie Solari line; the desk completed the plaque in full from the marker&#8217;s HMdb page before printing, as the feature promises. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/indian-gulch.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=38671">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-05.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn about 52 degrees up in the south at 8 PM, no Moon in the evening sky, Jupiter and Mars rising late evening, Venus before dawn"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — about 52° up in the south at 8 PM, up all evening. There is no Moon in the evening sky — the waning crescent rose at 4:04 AM and sets at 2:18 PM, so tonight&#8217;s sky is moonless and dark.</p>
    <p>🌒 <b>Moon:</b> waning crescent — 9% lit. It rose at 4:04 AM today and sets at 2:18 PM today; the evening sky is moonless.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night (sets about 1:30 AM). Jupiter rises about 10:30 PM and Mars about 10:30 PM, both brilliant before dawn. Venus is a pre-dawn object only (it rises about 3:30 AM Sunday). Mercury is not an evening target tonight.</p>
    <p><b>Notable — the Geminids are building:</b> the year&#8217;s most reliable meteor shower peaks the night of Dec 13–14, and on a moonless night like tonight, early Geminids are a real possibility late — if the clouds hold off.</p>
    <p><b>Viewing note (honest):</b> today runs <b>sunny after morning frost and patchy fog, high near 50</b>, but tonight turns <b>mostly cloudy, low near 36</b> — so catch Saturn early in the evening before the clouds build; the late Geminid watch may be clouded out.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 5, 2026 · Staged in sky/2026-12-05.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:05 AM · Sunset 4:41 PM — a 9-hour-36-minute day, and shrinking.</p>
    <p>Moon: waning crescent — 9% lit. It rose at 4:04 AM today and sets at 2:18 PM today; the evening sky is moonless.</p>
    <p>📅 A sunny Saturday in the foothills after frost. Today, Sat Dec 5, the foothills run on PST (standard time) until March. Ahead on the civic clock: Plymouth&#8217;s Christmas Market and the Start on Steiner Holiday Open House headline today, and Game Day returns to the Fiddletown Community Center on Sunday at 3:00 PM.</p>
    <p>Day 339 of 2026 · 26 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/stick-figure/156507231">Stick Figure</a> — <a href="https://music.apple.com/us/album/set-in-stone/1045767173"><i>Set in Stone</i></a> (2015)</b></p>
    <p>A Saturday record from Dave&#8217;s reggae-dub shelf — Scott Woodruff&#8217;s Stick Figure before World on Fire, deep and melodic, with &#8220;Fire on the Horizon,&#8221; &#8220;In This Love,&#8221; &#8220;Smokin&#8217; Love&#8221; with Collie Buddz and &#8220;Choice Is Yours&#8221; with Slightly Stoopid. Easy melody up top and a proper dub bottom end underneath; the Martin Logan sub will earn its keep.</p>
    <p class="meta">Music Buddy's pick for Saturday, December 5, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    <p class="meta" style="margin-top:8px">Every pick so far stands in <a href="album-archive.html">The Album of the Day Archive</a>.</p>
  '''
html=replace_block(html,"album-of-the-day",album)

# Sierra Passes — FULL fresh rebuild (standing instruction through Sun Dec 6 Evening)
html=sub(r'<p>The desk re-read <b>all 21 crossings fresh this (morning|evening|midday)</b>.*?</p>','<p>The desk re-read <b>all 21 crossings fresh this morning</b> — and the crest has loosened: <b>nine crossings read fully open, two carry chain control, seven are closed for the winter, and three are marked check before you go</b>. Yesterday&#8217;s chains have <b>lifted on I-80 over Donner Summit, US-50 over Echo Summit and SR-49 over Yuba Pass</b>; chain control stands on <b>SR-88 over Carson Pass</b> and <b>SR-89 over Luther Pass</b> (Caltrans, 6:01 AM today), with more chains on the open lower stretches below the SR-4 and SR-108 winter closures. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road; and the three Nevada-side passes are marked Check before you go — NDOT could not be freshly read this morning, so those rows carry their last known status with its read time stated, never a silent carry. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
rows=[
 (r'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td>.*?</td></tr>',
  '<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td><b>Open</b> — no restrictions at the pass (Caltrans, 6:01 AM today); SR-36&#8217;s only controls are one-way traffic far west in Humboldt County for slide removal and bridge construction</td></tr>'),
 (r'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td>.*?</td></tr>',
  '<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td><b>Open</b> — no restrictions reported on SR-44 (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td>.*?</td></tr>',
  '<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td><b>Open</b> — no restrictions reported on SR-70 (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td>.*?</td></tr>',
  '<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td><b>Open</b> — no restrictions reported on SR-49 in either its central or northern area (Caltrans, 6:01 AM today) — yesterday&#8217;s chain control at the pass has lifted; SR-49&#8217;s foothill stretch in the beat reads clear</td></tr>'),
 (r'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td><b>Open</b> — SR-89&#8217;s reports this morning carry no restriction north of Truckee (Caltrans, 6:01 AM today); the road&#8217;s controls stand at Luther Pass and the Monitor Pass closure, below</td></tr>'),
 (r'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Open</b> — no chain control reported on I-80 (Caltrans, 6:01 AM today); all westbound trucks are required to stop at the brake-check area 0.5 mi west of Nyack</td></tr>'),
 (r'<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td><b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)</td></tr>'),
 (r'<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Sat Dec 5; last known (Fri Dec 4 morning, Nevada 511): chain control on the summit stretches — chains required on all vehicles except 4-wheel-drive with snow tires</td></tr>'),
 (r'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td>.*?</td></tr>',
  '<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td><b>Open</b> — no restrictions reported on SR-267 (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Sat Dec 5; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit; on the California side, US-50&#8217;s chain control has lifted this morning (see Echo Summit)</td></tr>'),
 (r'<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Sat Dec 5; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td>.*?</td></tr>',
  '<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td><b>Open</b> — no chain control reported on US-50 (Caltrans, 6:01 AM today) — yesterday&#8217;s chains over the summit have lifted; a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line</td></tr>'),
 (r'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td><b>Chain control</b> — chains or snow tires are required, and chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels, from Pickett&#8217;s Junction to 2.7 mi south of the US-50 junction, across the pass (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td>.*?</td></tr>',
  '<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from the Amador County side to 5 mi west of Pickett&#8217;s Junction, across the pass (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td><b>Closed</b> — for the winter, from the US 395 junction to the SR-4 junction (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction (Caltrans, 6:01 AM today); chain control on the open lower stretch — chains required from Cottage Springs to the Mt. Reba turnoff</td></tr>'),
 (r'<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 6:01 AM today); chain control on the open lower stretch — chains required on all vehicles except 4-wheel-drive with snow tires, from Pinecrest to 13 mi east of Strawberry</td></tr>'),
 (r'<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td>.*?</td></tr>',
  '<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td><b>Open</b> — no restrictions reported on US-395 in the northern area, this summit&#8217;s stretch included (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td>.*?</td></tr>',
  '<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td><b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 6:01 AM today)</td></tr>'),
]
for pat,repl in rows:
    html=sub(pat,repl,html,flags=re.S,label="pass row "+pat[12:40])
html=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Sat Dec 5, 2026, 6:01 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:02–6:07 AM today (the board stood empty — zero incidents, and no Amador / Calaveras chain-control posting; the SR-88 and SR-89 chain rows rest on Caltrans) · NDOT could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

html=sub(r'<p><b>Today’s joke:</b> Why don’t eggs tell jokes\? …They’d crack each other up\.</p>','<p><b>Today’s joke:</b> Why did the picture go to jail? …Because it was framed.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What has one eye but can&#8217;t see\? — Answer: A needle\.</b></p>','<p><b>Yesterday&#8217;s riddle: What has a head and a tail but no body? — Answer: A coin.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What has a head and a tail but no body\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What has words, but never speaks?</p>',html,label="riddle today")

# Daily Question roll-over: Dec 4 Q4 result (few-readers line, already in the box — Q4 returns to bench); today Q5
html=sub(r'<div class="card" id="daily-q" data-date="2026-12-04" data-q="4">','<div class="card" id="daily-q" data-date="2026-12-05" data-q="5">',html,label="dq attrs")
html=sub(r'<p class="dq-q">Eggnog: yes or no\?</p>','<p class="dq-q">Your favorite Christmas event in the county?</p>',html,label="dq question")
old_choices='''    <button type="button" class="dq-choice" data-t="dq-04-a" aria-pressed="false">Yes</button>
    <button type="button" class="dq-choice" data-t="dq-04-b" aria-pressed="false">No</button>
    <button type="button" class="dq-choice" data-t="dq-04-c" aria-pressed="false">What&#8217;s eggnog?</button>'''
new_choices='''    <button type="button" class="dq-choice" data-t="dq-05-a" aria-pressed="false">The tree lighting</button>
    <button type="button" class="dq-choice" data-t="dq-05-b" aria-pressed="false">The parade</button>
    <button type="button" class="dq-choice" data-t="dq-05-c" aria-pressed="false">A church concert</button>
    <button type="button" class="dq-choice" data-t="dq-05-d" aria-pressed="false">The craft fairs</button>'''
if old_choices not in html: raise SystemExit("dq choices not found")
html=html.replace(old_choices,new_choices,1)

# NEW badge removals due today (four-day rule): Book Club + From Our Readers
html=sub(r'<h2>📚 The Fiddletown Book Club <span class="gz-new">NEW</span></h2>','<h2>📚 The Fiddletown Book Club</h2>',html,label="book club badge")
html=sub(r'<h2>✉️ From Our Readers <span class="gz-new">NEW</span></h2>','<h2>✉️ From Our Readers</h2>',html,label="readers badge")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
