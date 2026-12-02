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

html=sub(r'<meta name="fg-edition" content="2026-12-01-evening">','<meta name="fg-edition" content="2026-12-02-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Wednesday, December 2, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ⛓ Chain control on SR-88 over Carson Pass (Kirkwood to Picketts Jct); sunny in the foothills today, high 60°, low 46° tonight; SR-49, SR-124, SR-104 &amp; SR-26 clear in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> A sunny Wednesday in the foothills — chain control back on Carson Pass, an empty CHP board, and four events on the calendar <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> Wednesday is the dry day between storms. Down here the National Weather Service calls it <b>sunny, high near 60</b>, then <b>partly cloudy tonight, low near 46</b> with patchy fog possible in the small hours — and <b>no NWS alert is in effect</b> for the Fiddletown point. Tomorrow the rain returns in earnest: <b>Thursday brings rain after 7 AM with a 100% chance of precipitation</b>. Up high, winter has quietly re-armed the home crossing: <b>chain control is in effect on SR-88 over Carson Pass</b> — Caltrans&#8217; 6:01 AM report requires <b>chains on all vehicles except four-wheel-drive with snow tires, from Kirkwood to 5 miles west of Picketts Junction</b>. The CHP Stockton board, read at 6:02 AM, is <b>completely empty — zero incidents</b> — the quietest board the desk can remember. Every other route the paper checks in the beat — <b>SR-49, SR-124 and SR-104 — reports no restrictions</b>; SR-26&#8217;s only control is nighttime construction far west in San Joaquin County. The day&#8217;s events, built only from the events database, run to <b>four in-beat events</b>: the <b>Amador All Stars</b> at Feist Wines in Drytown, <b>Christmas in Ioneberry R.F.D.</b> at Cornerstone Church in Ione at 5:30 PM, and Jackson&#8217;s two season-long light displays. Enjoy the sun today; carry chains over the crest, and get ready for a wet Thursday. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;Before enlightenment, chop wood, carry water. After enlightenment, chop wood, carry water.&#8221;</p>
      <p>The old Zen proverb for a plain sunny Wednesday: the work does not change when our understanding of it does. The wood still needs chopping and the water still needs carrying — before any great insight, and after it too. Do the ordinary tasks in front of you, and do them the same either way.</p>
      <p class="meta">— Zen proverb · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Roads — CHAIN CONTROL on SR-88 over Carson Pass this morning.</b> Caltrans&#8217; morning report (6:01 AM) reads: <b>chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels, from Kirkwood (Amador Co) to 5 miles west of Picketts Junction (Alpine Co)</b> — the control is back after lifting yesterday afternoon. Every other route the paper checks in the beat is clear: <b>SR-49, SR-124 and SR-104 all report no traffic restrictions</b> in the foothills — no closures and no one-way control. SR-26&#8217;s only control is one-way traffic for nighttime construction from the SR-99 junction east 10.7 miles in San Joaquin County (8 PM–5 AM, through Dec 4), well west of the beat. On I-80 over Donner Summit there is <b>no chain requirement</b> this morning; all westbound trucks must still stop at the brake-check area west of Nyack. On SR-108&#8217;s open lower stretch, chains are required from 5 miles west of Long Barn to 6 miles east of Strawberry.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-49, SR-124, SR-104, SR-26, I-80 &amp; SR-108, checked 6:01 AM PT, Dec 2 · CHP CAD Traffic — Stockton center, read 6:02 AM PT, Dec 2</p></div>
    <div class="item"><p><b>Weather — no alert in effect; a sunny day, and Thursday&#8217;s rain is certain.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> sunny, high near 60, temperatures easing to around 55 in the afternoon, on a light south-southeast wind. <b>Tonight:</b> partly cloudy, low near 46, with patchy fog possible between 1 AM and 5 AM. <b>Thursday:</b> rain after 7 AM, high near 52, chance of precipitation 100% — the week&#8217;s wet day, after today&#8217;s dry window to get ready in. Rain chances linger into Friday morning before the weekend dries out.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 6:00 AM PT, Dec 2</p></div>
    <div class="item"><p><b>CHP board — zero incidents at the morning read.</b> The Stockton center&#8217;s board, updated <b>6:02 AM</b>, holds <b>no incidents at all — &#8220;Number of Incidents: 0&#8221;</b>. Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Volcano, Pine Grove or Martell, and the board carries no chain-control posting of its own this morning — the SR-88 control above is Caltrans&#8217;. The desk verified the empty board was real: another dispatch center checked alongside it was listing incidents normally.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:02 AM PT, Dec 2</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:02 AM PT, Dec 2</p></div>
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
def card(e):
    slug=e.get('slug'); name=esc(e['name']); venue=esc(e['location']); host=esc(e.get('host_org') or 'host not named in the record')
    desc=esc((e.get('short_description') or '').strip())
    if len(desc)>260: desc=desc[:257].rsplit(' ',1)[0]+'…'
    time=fmt_time(e.get('start_time'))
    mq=venue.replace(' ','+').replace(',','%2C').replace('&','%26')
    if slug:
        srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 2 · Host: {host}'
    else:
        srcline=f'Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 2 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A sunny Wednesday — four in-beat events today.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>four in-beat events stand today</b>, listed below as cards in time order, verified against the feed this morning. The <b>Amador All Stars</b> play their weekly showcase at Feist Wines in Drytown, and at 5:30 PM <b>Christmas in Ioneberry R.F.D.</b> takes the stage at Cornerstone Church in Ione. Running underneath it all, Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> stay lit through Dec 31 — at their best tonight under a clear, moonless sky. Tomorrow&#8217;s look-ahead: the <b>Amador City Holiday Market</b> opens (Dec 3–6), Ioneberry returns at 5:30 PM, and the <b>Fiddletown Community Center holds its Annual Meeting</b> — board at 4:30 PM, membership meeting and elections at 5:30 PM.</p>\n'
cards=today_intro
cards+="\n"+card(ev["amador-all-stars-2026-12-02"])
cards+="\n"+card(byname[("Christmas in Ioneberry R.F.D.","2026-12-02")])
cards+="\n"+card(ev["tunnel-of-lights-jackson-2026"])
cards+="\n"+card(ev["great-christmas-light-show-jackson-2026"])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Thu Dec 3:</b> the <b>Amador City Holiday Market</b> opens (Dec 3–6) · <b>Christmas in Ioneberry R.F.D.</b>, Cornerstone Church, Ione, 5:30 PM · the <b>Fiddletown Community Center&#8217;s Annual Meeting</b> — board 4:30 PM, membership meeting &amp; elections 5:30 PM (see the Center&#8217;s own section below).</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 2</p></div>
    <div class="item"><p><b>Fri Dec 4:</b> <b>CE Barrel Racing — Cowboy Christmas Tree Race</b>, Ed Hughes Memorial Arena, Ione · <b>Ione Hometown Christmas</b>, downtown Ione, 5:00 PM · <b>Christmas in Ioneberry R.F.D.</b>, Ione, 5:30 PM · <b>Sutter Creek Christmas Open House</b> opens, downtown Sutter Creek, 6:00 PM (runs Fri–Sat) · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 2</p></div>
    <div class="item"><p><b>Sat Dec 5:</b> <b>Amador Cars &amp; Coffee</b>, Raley&#8217;s, Jackson, 8:00 AM · <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Besties Vendor Event</b>, American Legion Hall, Jackson, 10:00 AM · <b>Plymouth Christmas Market</b>, Plymouth, 11:00 AM · <b>Start on Steiner Holiday Open House</b> opens, Plymouth, 11:00 AM · <b>Holiday Wreath Making at Fraser Family Vineyards</b>, Plymouth · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>Mistletoe on Main Street</b>, Amador City, 5:00 PM · <b>Sutter Creek Las Posadas Candlelight Walk</b>, 6:00 PM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>Summer Night City — ABBA Tribute</b>, Jackson Rancheria, 7:00 PM · <b>Sha Na Now</b>, Sutter Creek Theatre, 7:00 PM · <b>Stealing the Covers</b> at Feist Wines, Drytown, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 2</p></div>
    <div class="item"><p><b>Sun Dec 6:</b> <b>Volcano Farmers Market</b>, Main Street, Volcano, 9:00 AM · <b>Start on Steiner Holiday Open House</b> second day, Plymouth, 11:00 AM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>On The Farce Day of Christmas — Sunday Matinee</b>, Volcano, 2:00 PM · <b>2026 Holiday Extravaganza</b>, Community Church of Pine Grove, 3:00 PM · <b>Game Day!</b> at the Fiddletown Community Center, 3:00 PM (see the Center&#8217;s own section below).</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 2</p></div>
    <div class="item"><p><b>Mon Dec 7 — a quiet Monday:</b> no timed events in the beat stand in the events database for Monday — the season&#8217;s light displays run on, and the calendar rests before its second weekend.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 2</p></div>
    <div class="item"><p><b>Tue Dec 8:</b> <b>Coffee &amp; Conversations</b>, Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 2</p></div>
    <div class="item"><p><b>Wed Dec 9:</b> <b>Amador All Stars</b> at Feist Wines, Drytown · <b>Wine Dinner with Chaim &amp; Elisheva of Di Arie Winery</b>, Taste Restaurant and Wine Bar, Plymouth, 5:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 2</p></div>
  '''
html=replace_block(html,"week-events",week)

s0,e0=block_span(html,"community-center")
blk=html[s0:e0].replace("Checked Dec 1","Checked Dec 2").replace("Checked Nov 30","Checked Dec 2")
html=html[:s0]+blk+html[e0:]

s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Wed Dec 2 — a quiet Wednesday on the circuit.</b> The standing meets are Saturday affairs, so no meet runs today. Next up: <b>Amador Cars &amp; Coffee, Sat Dec 5</b> at Raley&#8217;s in Jackson, and the Folsom / El Dorado Hills meet the same morning (El Dorado Hills Town Center — Dec 5 is a 1st Saturday). No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

history='''
    <div class="hist-hl"><p>⭐ <b>Snowbound on the crest, 180 years ago today — 1846: Patrick Breen&#8217;s diary at Donner Lake, day two.</b> The desk dug the record back to the Gold Rush&#8217;s doorstep, as it does every morning, and the Sierra answers for a second straight day. Snowbound at the lake that now bears the Donner name, Irish immigrant <b>Patrick Breen</b> writes in his diary for <b>Wednesday, December 2, 1846</b>: &#8220;Continues to snow wind W sun shineing hazily thro the clouds dont snow quite as fast as it has done snow must be over six feet deep bad fire this morning.&#8221; The sun shining hazily through the storm, the snow past six feet, a bad fire in a cabin the party could not leave — the winter of 1846–47 in a single sentence, on the same crest where chain control runs again this morning over Carson Pass. Breen, his wife Margaret and their seven children all lived to reach California.</p></div>
    <p><b>1804 — Napoleon crowns himself (Dec 2)</b> — at Notre-Dame in Paris, Napoleon Bonaparte takes the crown and places it on his own head, becoming Emperor of the French in the presence of Pope Pius VII.</p>
    <p><b>1823 — The Monroe Doctrine (Dec 2)</b> — in his annual message to Congress, President James Monroe warns European powers against new colonization or interference in the Americas — the statement that becomes the Monroe Doctrine.</p>
    <p><b>1859 — John Brown is hanged (Dec 2)</b> — the abolitionist John Brown is executed at Charles Town, Virginia, for his raid on the federal armory at Harpers Ferry — a death that hardens both sides on the road to the Civil War.</p>
    <p><b>1942 — The first self-sustaining nuclear chain reaction (Dec 2)</b> — Enrico Fermi&#8217;s team brings Chicago Pile-1 to criticality in a squash court under the University of Chicago&#8217;s Stagg Field stands — the Atomic Age begins, quietly, at about half a watt.</p>
    <p class="meta" style="margin-top:8px">Sources: Diary of Patrick Breen (Academy of Pacific Coast History / Bancroft Library text — the Dec 2, 1846 entry) · HISTORY / on-this-day timelines (Napoleon coronation · Monroe Doctrine · John Brown · Fermi / Chicago Pile-1) · Checked Dec 2, 2026 · Staged in history/2026-12-02.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 1</h2>','<h2>📜 This Day in History — Dec 2</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 17 · Wed Dec 2, 2026</p>
    <h3 style="margin:4px 0 6px">Georgetown Community United Methodist Church — Native Sons/Daughters marker, Georgetown</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;During the 1850&#8217;s the Methodists were the first to serve in the mining towns of El Dorado County. Some ministers traveled on horseback from one mining town to another with a Bible and a Colt Revolver. Known as Georgetown Methodist Episcopal Church, the cornerstone was laid March 3, 1889 at the Northwest corner of Church and Placer Streets. In 1937 the name was changed, and on August 18, 1961 the church was moved to its present site. Erected 1989 by El Dorado Parlor 186, Native Daughters of the Golden West.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.91035,-120.8363&amp;q=Georgetown%20Community%20United%20Methodist%20Church">Reached from Church Street north of School Street, Georgetown — the marker stands in the parking lot across from the church building, at or near 2853 Church Street</a>.</p>
    <p>Ministers on horseback with a Bible and a Colt revolver — that is the Gold Country ministry of the 1850s in one image. Georgetown&#8217;s Methodists laid their cornerstone in 1889, renamed the church in 1937, and in 1961 moved the building itself to the site it holds today; the Native Daughters of the Golden West set this marker in 1989. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/georgetown-community-united-methodist-church.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=55075">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-02.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn about 52 degrees up in the south at 8 PM, no Moon in the evening sky, Jupiter and Mars rising late evening, Venus before dawn"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — about 52° up in the south at 8 PM, up all evening. There is no Moon in the evening sky — the waning crescent rose at 12:53 AM and set at 1:01 PM, so the evening is moonless and dark. Pegasus rides high overhead, and Cassiopeia climbs in the northeast.</p>
    <p>🌒 <b>Moon:</b> waning crescent — 33% lit. It rose at 12:53 AM today and sets at 1:01 PM today; it does not return until about 1:57 AM Thursday.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night (sets about 1:52 AM). Jupiter rises about 10:25 PM and Mars about 10:52 PM, both brilliant before dawn. Venus is a pre-dawn object only (it rises about 3:33 AM Thursday). Mercury is not an evening target tonight.</p>
    <p><b>Notable — the Geminids are building:</b> the year&#8217;s most reliable meteor shower peaks the night of Dec 13–14, and early Geminids are possible on any clear late night this week — tonight&#8217;s moonless evening is another dark one.</p>
    <p><b>Viewing note (honest):</b> today is <b>sunny, high near 60</b>, and tonight turns <b>partly cloudy, low near 46</b>, with patchy fog possible only between 1 AM and 5 AM — the evening itself should be clear enough for Saturn at 8 PM. Look early; the fog is a small-hours worry, not an evening one.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 2, 2026 · Staged in sky/2026-12-02.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:02 AM · Sunset 4:42 PM — a 9-hour-39-minute day, and shrinking.</p>
    <p>Moon: waning crescent — 33% lit. It rose at 12:53 AM today and sets at 1:01 PM today; the evening sky is moonless, and the crescent does not return until about 1:57 AM Thursday.</p>
    <p>📅 A sunny Wednesday in the foothills. Today, Wed Dec 2, the foothills run on PST (standard time) until March. Ahead on the civic clock: the Fiddletown Community Center&#8217;s Annual Meeting Thu Dec 3 — board at 4:30 PM, membership meeting and elections at 5:30 PM.</p>
    <p>Day 336 of 2026 · 29 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/al/artist/joe-satriani/466941">Joe Satriani</a> — <a href="https://music.apple.com/us/album/surfing-with-the-alien/405602019"><i>Surfing with the Alien</i></a> (1987)</b></p>
    <p>A Wednesday record from Dave&#8217;s classic-rock shelf — Satriani&#8217;s guitar sings the melodies outright, with &#8220;Surfing with the Alien,&#8221; &#8220;Satch Boogie&#8221; and the tender &#8220;Always with Me, Always with You.&#8221; Virtuosity you can hum; the Quests will track every bend and harmonic.</p>
    <p class="meta">Music Buddy's pick for Wednesday, December 2, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    <p class="meta" style="margin-top:8px">Every pick so far stands in <a href="album-archive.html">The Album of the Day Archive</a>.</p>
  '''
html=replace_block(html,"album-of-the-day",album)

# Sierra Passes — FULL fresh rebuild (standing instruction through Sun Dec 6 Evening)
html=sub(r'<p>The desk re-read <b>all 21 crossings fresh this evening</b>.*?</p>','<p>The desk re-read <b>all 21 crossings fresh this morning</b> — and the crest has shifted overnight: <b>SR-88 carries chain control over Carson Pass again</b> (Caltrans, 6:01 AM today — chains required on all vehicles except 4-wheel-drive with snow tires, from Kirkwood to 5 miles west of Picketts Junction; see the Safety Wire), while <b>SR-49 over Yuba Pass and I-80 over Donner Summit both read clear of chain control this morning</b> — I-80&#8217;s only standing order is the westbound truck brake check west of Nyack. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road; SR-108&#8217;s open lower stretch still carries chain control (Long Barn to Strawberry); and the three Nevada-side passes stay marked Check before you go — NDOT could not be freshly read this morning, so those rows carry their last known status with its read time stated, never a silent carry. Ten crossings read fully open. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
rows=[
 (r'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td>.*?</td></tr>',
  '<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td><b>Open</b> — no restrictions at the pass (Caltrans, 6:01 AM today); one-way controlled traffic on SR-36&#8217;s coast stretch in Humboldt County (slide removal and emergency work)</td></tr>'),
 (r'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td>.*?</td></tr>',
  '<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td><b>Open</b> — no restrictions reported on SR-44 (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td>.*?</td></tr>',
  '<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td><b>Open</b> — no restrictions at the pass (Caltrans, 6:01 AM today); nighttime one-way controlled traffic on SR-70 near the Plumas/Lassen county line for utility work (7 PM–7 AM, through Dec 4)</td></tr>'),
 (r'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td>.*?</td></tr>',
  '<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td><b>Open</b> — no restrictions reported on SR-49 (Caltrans, 6:01 AM today); yesterday&#8217;s Bassetts-to-Sattley chain control is off</td></tr>'),
 (r'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td><b>Open</b> — no restrictions reported on SR-89 north of Truckee (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Open</b> — no chain requirement posted this morning (Caltrans, 6:01 AM today); all westbound trucks are required to stop at the brake-check area 0.5 mi west of Nyack, to reduce the risk of brake fires</td></tr>'),
 (r'<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td><b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)</td></tr>'),
 (r'<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Wed Dec 2; last known (Nov 30): no current condition report for SR-431 (segments last updated Nov 3–21), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td>.*?</td></tr>',
  '<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td><b>Open</b> — no restrictions reported on SR-267 (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Wed Dec 2; last known (Nov 30): no fresh NDOT report for the Nevada side; Caltrans lists no restrictions on US-50 this morning (a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line)</td></tr>'),
 (r'<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Wed Dec 2; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td>.*?</td></tr>',
  '<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td><b>Open</b> — no restrictions reported on US-50 at the pass (Caltrans, 6:01 AM today); a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line</td></tr>'),
 (r'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td><b>Open</b> — no restrictions reported on SR-89 (Caltrans, 6:01 AM today; the SR-89 report&#8217;s only closure is Monitor Pass, below)</td></tr>'),
 (r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td>.*?</td></tr>',
  '<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Chain control</b> — chains required on all vehicles except 4-wheel-drive with snow tires on all 4 wheels, from Kirkwood to 5 mi west of Picketts Jct (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td><b>Closed</b> — for the winter, US 395 to SR-4 (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, Mt. Reba turnoff to SR-89 (Caltrans, 6:01 AM today); no chain control is posted on the open stretch below the closure this morning</td></tr>'),
 (r'<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, 6 mi east of Strawberry to US 395 (Caltrans, 6:01 AM today)</td></tr>'),
 (r'<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 6:01 AM today); chain control on the open lower stretch — chains required on all vehicles except 4-wheel-drive with snow tires, 5 mi west of Long Barn to 6 mi east of Strawberry</td></tr>'),
 (r'<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td>.*?</td></tr>',
  '<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td><b>Open</b> — no restrictions reported on US-395 in the northern area, this summit&#8217;s stretch included (Caltrans, 6:01 AM today); chains or snow tires are required far south in Mono County, from 8 mi north of SR-203 to 7 mi south of Lee Vining</td></tr>'),
 (r'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td>.*?</td></tr>',
  '<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td><b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 6:01 AM today)</td></tr>'),
]
for pat,repl in rows:
    html=sub(pat,repl,html,flags=re.S,label="pass row "+pat[12:40])
html=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Tue Dec 1, 2026.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Wed Dec 2, 2026, 6:01 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:02 AM today (board empty; no chain-control posting of its own) · NDOT could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

html=sub(r'<p><b>Today’s joke:</b> What do you call a snowman with a six-pack\? …An abdominal snowman\.</p>','<p><b>Today’s joke:</b> Why do cows have hooves instead of feet? …Because they lactose.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: The more of me you take, the more you leave behind\. What am I\? — Answer: Footsteps\.</b></p>','<p><b>Yesterday&#8217;s riddle: What can you catch, but never throw? — Answer: A cold.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What can you catch, but never throw\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What runs but never walks, has a mouth but never talks, and has a bed but never sleeps?</p>',html,label="riddle today")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
