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

html=sub(r'<meta name="fg-edition" content="2026-12-03-evening">','<meta name="fg-edition" content="2026-12-04-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Friday, December 4, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ☀️ Mostly sunny today, high near 49°; clear tonight, low 34°, frost late; chain control is BACK on SR-88 (Ham&#8217;s Station–Woodfords) &amp; across the crest; SR-49, SR-124 &amp; SR-104 clear in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> The sun is back in the foothills — but chain control returns to SR-88 and the high passes, and Ione throws its Hometown Christmas tonight <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> Thursday&#8217;s rain has moved on. The National Weather Service calls today <b>mostly sunny, high near 49</b>, then a <b>clear, cold night, low near 34, with areas of frost after 3 AM</b> — and <b>no NWS alert is in effect</b> for the Fiddletown point. The crest, though, is telling a colder story: <b>chain control is back on SR-88</b> this morning — Caltrans requires chains from <b>Ham&#8217;s Station to 1 mile west of Woodfords</b> (the CHP chain posting reads R2, Ham&#8217;s to Crystal Springs) — and chains are likewise required over <b>Donner Summit, Echo Summit, Luther Pass and Yuba Pass</b>, while the foothill stretches of <b>SR-49, SR-124 and SR-104 read clear</b>. Anyone heading over the top today carries chains. Down here, the day belongs to Ione: the <b>CE Barrel Racing Cowboy Christmas Tree Race</b> runs at the Ed Hughes Arena, <b>Ione Hometown Christmas</b> lights up Main Street at 5:00 PM, <b>Christmas in Ioneberry R.F.D.</b> is on stage at 5:30 PM, and the <b>Sutter Creek Christmas Open House</b> opens at 6:00 PM — <b>nine in-beat events</b> in all, every one built from the events database. Frost tonight; dress the pipes and the plants. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;Sitting quietly, doing nothing, spring comes, and the grass grows by itself.&#8221;</p>
      <p>For a clear Friday after the rain: the saying is winter&#8217;s version of patience — nothing in the foothills is hurrying today, the frost will do its work tonight, and the grass, in its own season, will do its. A day for sitting quietly between the storm and the weekend.</p>
      <p class="meta">— Zen proverb · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Roads — chain control is BACK on SR-88; the foothill highways are clear.</b> Caltrans&#8217; morning reports (6:03 AM) require <b>chains on all vehicles except 4-wheel-drive with snow tires from Ham&#8217;s Station (Amador Co) to 1 mile west of Woodfords (Alpine Co)</b> — the high stretch over Carson Pass — and the CHP chain-control posting for Amador / Calaveras reads <b>SR-88 R2, Ham&#8217;s Station to Crystal Springs</b> (updated 4:59 AM). In the beat itself, <b>SR-49, SR-124 and SR-104 carry no restrictions</b>. SR-26&#8217;s nighttime one-way construction control west of the beat (SR-99 junction east 10.7 miles, 8 PM–5 AM) runs its last scheduled night tonight, through Dec 4. Over the crest: <b>I-80 chain control Baxter–Truckee both directions</b>, with eastbound single-drive-axle semis towing doubles turned back at Applegate for spinouts; <b>US-50 chains from Pollock Pines to Meyers</b>; <b>SR-89 chains over Luther Pass and north of Truckee</b>; <b>SR-49 chains at Yuba Pass</b>. The full 21-crossing table stands below, re-read fresh this morning.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-49, SR-124, SR-104, SR-26, I-80, US-50 &amp; SR-89, checked 6:03–6:04 AM PT, Dec 4 · CHP CAD Traffic — Stockton center, read 6:04 AM PT, Dec 4</p></div>
    <div class="item"><p><b>Weather — no alert in effect; a clear, frosty turn.</b> At the morning check (6:02 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> mostly sunny, high near 49, temperatures falling to around 44 in the afternoon, on a light north-northeast wind; chance of precipitation about 10%. <b>Tonight:</b> clear, low near 34, with <b>areas of frost after 3 AM</b>. <b>Saturday:</b> frost before 9 AM, then sunny, high near 50. The storm is done; the cold it left behind is the story — cover tender plants and mind icy patches on shaded roads early.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 6:02 AM PT, Dec 4</p></div>
    <div class="item"><p><b>CHP board — four incidents at the morning read; none stands in the beat.</b> The Stockton center&#8217;s board, updated <b>6:04 AM</b>, holds <b>four incidents</b>. The only one touching the foothills is the standing <b>chain-control posting for Amador / Calaveras</b> (Incident 0081) — its latest line, 4:59 AM, reads SR-88 R2 from Ham&#8217;s Station to Crystal Springs, with the Carson Spur open; it is a chain posting, not an incident scene. The board&#8217;s other three stand well west of the beat — a collision with an ambulance responding on E. Liberty Rd in the Stockton area, a minor-injury collision on SR-120 at Manteca, and traffic control for backed-up semis at a Tracy distribution center. Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Volcano, Pine Grove or Martell, and nothing on SR-49, SR-124, SR-104 or SR-26.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:04 AM PT, Dec 4</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:04 AM PT, Dec 4</p></div>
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
        srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 4 · Host: {host}'
    else:
        srcline=f'Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 4 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>Ione&#8217;s big Friday — eight in-beat events today.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>nine in-beat events stand today</b>, listed below as cards in time order, verified against the feed this morning. Ione carries the day: the <b>Cowboy Christmas Tree Race</b> at the arena, <b>Hometown Christmas</b> on Main Street at 5:00 PM and <b>Ioneberry R.F.D.</b> on stage at 5:30 PM; the <b>Sutter Creek Christmas Open House</b> opens at 6:00 PM, and Jackson and Volcano both have Christmas plays tonight. Tomorrow&#8217;s look-ahead: the season&#8217;s biggest Saturday — <b>Plymouth&#8217;s Christmas Market</b>, the <b>Start on Steiner Holiday Open House</b>, <b>Mistletoe on Main Street</b> in Amador City, the <b>Las Posadas Candlelight Walk</b> in Sutter Creek, and <b>Amador Cars &amp; Coffee</b> in Jackson.</p>\n'
cards=today_intro
cards+="\n"+card(ev["ione-hometown-christmas-2026-12-04"])
cards+="\n"+card(byname[("Christmas in Ioneberry R.F.D.","2026-12-04")],"Cornerstone Church of Ione's Christmas dinner theater, inspired by The Andy Griffith Show — doors open 5:30 PM, tickets $30 at cornerstoneione.org/dinnertheater.")
cards+="\n"+card(ev["sutter-creek-open-house-2026"])
cards+="\n"+card(ev["tiny-tims-christmas-carol-2026-12-04"])
cards+="\n"+card(ev["on-the-farce-day-of-christmas-2026-12-04"])
cards+="\n"+card(ev["ce-barrel-racing-cowboy-christmas-tree-2026-12-04"])
cards+="\n"+card(ev["amador-city-holiday-market-2026"])
cards+="\n"+card(ev["tunnel-of-lights-jackson-2026"])
cards+="\n"+card(ev["great-christmas-light-show-jackson-2026"])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Sat Dec 5:</b> <b>Amador Cars &amp; Coffee</b>, Raley&#8217;s, Jackson, 8:00 AM · <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Besties Vendor Event</b>, American Legion Hall, Jackson, 10:00 AM · <b>Plymouth Christmas Market</b>, Plymouth, 11:00 AM · <b>Start on Steiner Holiday Open House</b> opens, Plymouth, 11:00 AM · <b>Holiday Wreath Making at Fraser Family Vineyards</b>, Plymouth · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>Christmas in Ioneberry R.F.D.</b>, Ione, 5:30 PM · <b>Mistletoe on Main Street</b>, Amador City, 5:00 PM · <b>Sutter Creek Christmas Open House</b> second night, 6:00 PM · <b>Sutter Creek Las Posadas Candlelight Walk</b>, 6:00 PM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>Summer Night City — ABBA Tribute</b>, Jackson Rancheria, 7:00 PM · <b>Sha Na Now</b>, Sutter Creek Theatre, 7:00 PM · <b>Stealing the Covers</b> at Feist Wines, Drytown, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 4</p></div>
    <div class="item"><p><b>Sun Dec 6:</b> <b>Volcano Farmers Market</b>, Main Street, Volcano, 9:00 AM · <b>Start on Steiner Holiday Open House</b> second day, Plymouth, 11:00 AM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>On The Farce Day of Christmas — Sunday Matinee</b>, Volcano, 2:00 PM · <b>2026 Holiday Extravaganza</b>, Community Church of Pine Grove, 3:00 PM · <b>Game Day!</b> at the Fiddletown Community Center, 3:00 PM (see the Center&#8217;s own section below).</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 4</p></div>
    <div class="item"><p><b>Mon Dec 7 — a quiet Monday:</b> no timed events in the beat stand in the events database for Monday — the season&#8217;s light displays run on, and the calendar rests before its second full week.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 4</p></div>
    <div class="item"><p><b>Tue Dec 8:</b> <b>Coffee &amp; Conversations</b>, Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 4</p></div>
    <div class="item"><p><b>Wed Dec 9:</b> <b>Amador All Stars</b> at Feist Wines, Drytown · <b>Wine Dinner with Chaim &amp; Elisheva of Di Arie Winery</b>, Taste Restaurant and Wine Bar, Plymouth, 5:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 4</p></div>
    <div class="item"><p><b>Thu Dec 10:</b> no timed events in the beat stand in the events database for Thursday — the season&#8217;s light displays carry the day, and the calendar builds toward the second weekend.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 4</p></div>
    <div class="item"><p><b>Fri Dec 11:</b> <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 7:00 PM · <b>Gill Landry with Kiki Cavazos</b> at Feist Wines, Drytown · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM · <b>Winterdance — a Celtic Christmas</b>, Sutter Creek Theatre, 8:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 4</p></div>
  '''
html=replace_block(html,"week-events",week)

# Community Center: the Annual Meeting ran Dec 3 — retire its card; refresh checks
s0,e0=block_span(html,"community-center")
blk=html[s0:e0]
blk,n=re.subn(r'<article class="ev">.*?FCC Annual Meeting.*?</article>','',blk,count=1,flags=re.S)
if n==0: raise SystemExit("fcc annual meeting card not found")
blk=blk.replace("Checked Dec 3 (evening)","Checked Dec 4")
html=html[:s0]+blk+html[e0:]

s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Fri Dec 4 — a quiet Friday on the circuit.</b> The standing meets are Saturday affairs, so no meet runs today. Next up: <b>Amador Cars &amp; Coffee, Sat Dec 5</b> at Raley&#8217;s in Jackson, and the Folsom / El Dorado Hills meet the same morning (El Dorado Hills Town Center — Dec 5 is a 1st Saturday). No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

# Community Wire freshness: the Plymouth EIR scoping meeting ran Dec 3 — its date has passed, retire it
s0,e0=block_span(html,"community-wire")
blk=html[s0:e0]
newblk,n=re.subn(r'<div class="item"><p><b>Plymouth posts a subdivision EIR scoping meeting.*?</div>','',blk,count=1,flags=re.S)
if n==0: raise SystemExit("plymouth EIR wire item not found")
html=html[:s0]+newblk+html[e0:]

# Tasting Room freshness: Start on Steiner online sales closed Dec 3
html=sub(r'a \$10 ticket \(either day; online sales close <b>Thu Dec 3</b>, a limited number at the door\)','a $10 ticket (either day; online sales have closed — a limited number at the door)',html,label="steiner ticket")

history='''
    <div class="hist-hl"><p>⭐ <b>A first for San Francisco, 48 years ago today — 1978: Dianne Feinstein is sworn in as the city&#8217;s first woman mayor.</b> The desk dug the record back to 1848, as it does every morning, and found no Fiddletown or Amador item dated Dec 4 it could verify — so today&#8217;s gold panel is honestly a California story. A week after Mayor George Moscone and Supervisor Harvey Milk were assassinated at City Hall, <b>Dianne Feinstein</b> — president of the Board of Supervisors, who had found Moscone&#8217;s body and announced the killings to a stunned press corps — takes the oath as acting mayor on <b>Monday, December 4, 1978</b>, the first woman to hold the office. She goes on to win two full terms in the job and, in 1992, a seat in the U.S. Senate.</p></div>
    <p><b>1881 — The Los Angeles Times publishes its first edition (Dec 4)</b> — a four-page daily, then called the Los Angeles Daily Times; it grows into California&#8217;s paper of record.</p>
    <p><b>1872 — The <i>Mary Celeste</i> is found drifting, her crew gone (Dec 4)</b> — the brig Dei Gratia finds the American brigantine under sail in the Atlantic, cargo and provisions intact; her captain, his wife and child and a crew of seven are never found — the sea&#8217;s most famous unsolved disappearance.</p>
    <p><b>1956 — The Million Dollar Quartet jams at Sun Studio (Dec 4)</b> — Elvis Presley, Jerry Lee Lewis, Carl Perkins and Johnny Cash gather around the piano in Memphis for the one session all four ever played together.</p>
    <p><b>1867 — The Grange is founded (Dec 4)</b> — Oliver Hudson Kelley founds the Order of the Patrons of Husbandry, the farmers&#8217; fraternity whose halls still dot the foothills.</p>
    <p class="meta" style="margin-top:8px">Sources: HISTORY / on-this-day timelines (Feinstein sworn in · LA Times first edition · Mary Celeste · Million Dollar Quartet · Grange founding) · Checked Dec 4, 2026 · Staged in history/2026-12-04.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 3</h2>','<h2>📜 This Day in History — Dec 4</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 19 · Fri Dec 4, 2026</p>
    <h3 style="margin:4px 0 6px">The Hermit of Emerald Bay</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Captain Richard &#8216;Dick&#8217; Barter found his way to Lake Tahoe in the 1860s. Barter spent the long winters in Emerald Bay as the sole caretaker of a summer villa owned by Ben Holladay, Jr.… An Island Tomb: The near death experience prompted Barter to select Fannette Island as his final resting place. He excavated a tomb on the island&#8217;s summit and erected a small chapel over it. Despite his preparations, Barter never made it to the tomb. While rowing home one night in 1873, his dinghy was caught in a wild storm. This time, his dinghy flipped and his body was never recovered. (Emerald Bay State Park interpretive panel; no erector named on the HMdb page.)&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.946717,-120.098733&amp;q=The+Hermit+of+Emerald+Bay">Reached from Emerald Bay Road (State Highway 89), on the right when traveling north — the marker stands at the Inspiration Point Rest Area, South Lake Tahoe</a>.</p>
    <p>Barter&#8217;s story is the plaque&#8217;s own: a sea captain who survived one wreck on the lake, dug his own tomb on Fannette Island against the next one, and was lost to the lake anyway in 1873 — the tomb on the island&#8217;s summit still stands empty. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/the-hermit-of-emerald-bay.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=275493">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-04.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn about 52 degrees up in the south at 8 PM, no Moon in the evening sky, Jupiter and Mars rising late evening, Venus before dawn"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — about 52° up in the south at 8 PM, up all evening. There is no Moon in the evening sky — the waning crescent rose at 3:06 AM and sets at 1:48 PM, so tonight&#8217;s clear sky is moonless and dark.</p>
    <p>🌒 <b>Moon:</b> waning crescent — 14% lit. It rose at 3:06 AM today and sets at 1:48 PM today; the evening sky is moonless.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night (sets about 2:00 AM). Jupiter rises about 11:00 PM and Mars about 11:00 PM, both brilliant before dawn. Venus is a pre-dawn object only (it rises about 4:00 AM Saturday). Mercury is not an evening target tonight.</p>
    <p><b>Notable — the Geminids are building:</b> the year&#8217;s most reliable meteor shower peaks the night of Dec 13–14, and on a clear, moonless night like tonight, early Geminids are a real possibility late.</p>
    <p><b>Viewing note (honest):</b> today is <b>mostly sunny, high near 49</b>, and tonight runs <b>clear, low near 34, with areas of frost after 3 AM</b> — the best sky of the week so far. Saturn is up at 8 PM and the evening is moonless; dress for frost and give the Geminids a look late.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 4, 2026 · Staged in sky/2026-12-04.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:04 AM · Sunset 4:42 PM — a 9-hour-37-minute day, and shrinking.</p>
    <p>Moon: waning crescent — 14% lit. It rose at 3:06 AM today and sets at 1:48 PM today; the evening sky is moonless.</p>
    <p>📅 A clear, cold Friday in the foothills. Today, Fri Dec 4, the foothills run on PST (standard time) until March. Ahead on the civic clock: Plymouth&#8217;s Christmas Market and the Start on Steiner Holiday Open House headline Saturday, and Game Day returns to the Fiddletown Community Center on Sunday at 3:00 PM.</p>
    <p>Day 338 of 2026 · 27 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b>Thievery Corporation — <a href="https://music.apple.com/us/album/the-richest-man-in-babylon/1875052085"><i>The Richest Man in Babylon</i></a> (2002)</b></p>
    <p>A Friday record from Dave&#8217;s flow-jazz shelf — Thievery Corporation folding dub, bossa and reggae into one unhurried groove, with &#8220;Heaven&#8217;s Gonna Burn Your Eyes,&#8221; &#8220;Until the Morning&#8221; and &#8220;All That We Perceive.&#8221; Made for easing into the weekend; the sub will carry the dub bottom end while the Quests float the voices.</p>
    <p class="meta">Music Buddy's pick for Friday, December 4, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    <p class="meta" style="margin-top:8px">Every pick so far stands in <a href="album-archive.html">The Album of the Day Archive</a>.</p>
  '''
html=replace_block(html,"album-of-the-day",album)

# Sierra Passes — FULL fresh rebuild (standing instruction through Sun Dec 6 Evening)
html=sub(r'<p>The desk re-read <b>all 21 crossings fresh this (morning|evening)</b>.*?</p>','<p>The desk re-read <b>all 21 crossings fresh this morning</b> — and the crest has turned wintry again behind yesterday&#8217;s rain: <b>chain control stands on eight crossings this morning</b>. SR-88 over Carson Pass requires chains from Ham&#8217;s Station to Woodfords (Caltrans, 6:03 AM today; the CHP posting reads R2, Ham&#8217;s to Crystal Springs), I-80 over Donner Summit is under chain control Baxter–Truckee with eastbound doubles turned back at Applegate for spinouts, and chains are likewise required at Echo Summit, Luther Pass, Yuba Pass, Morgan Summit, Fredonyer Pass and Little Truckee Summit. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road; SR-108&#8217;s and SR-4&#8217;s open lower stretches carry chain control below their closures; and the three Nevada-side passes stay marked Check before you go — NDOT could not be freshly read this morning, so those rows carry their last known status with its read time stated, never a silent carry. Three crossings read fully open. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
rows=[
 (r'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td>.*?</td></tr>',
  '<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td><b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive with snow tires from Mineral to 9 mi east of Mineral, at the pass (Caltrans, 6:03 AM today); chains are also required far west, from west of Mad River to west of the SR-3 junction</td></tr>'),
 (r'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td>.*?</td></tr>',
  '<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td><b>Chain control</b> — chains or snow tires are required from Bogard Ranger Station to the SR-36 junction, across the pass (Caltrans, 6:03 AM today)</td></tr>'),
 (r'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td>.*?</td></tr>',
  '<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td><b>Open</b> — no restrictions at the pass (Caltrans, 6:03 AM today); nighttime one-way controlled traffic on SR-70 near the Plumas/Lassen county line for utility work (7 PM–7 AM, through Dec 4)</td></tr>'),
 (r'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td>.*?</td></tr>',
  '<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td><b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive with snow tires from Sierra City to Yuba Pass Summit, and chains or snow tires from Sattley to Sierraville (Caltrans, 6:03 AM today); SR-49&#8217;s foothill stretch in the beat reads clear</td></tr>'),
 (r'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td><b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive with snow tires from Truckee to 12.2 mi north of Truckee, across the summit (Caltrans, 6:04 AM today)</td></tr>'),
 (r'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive with snow tires from 2.1 mi east of Baxter to Truckee, both directions (Caltrans, 6:04 AM today); I-80 eastbound is closed at Applegate to single-drive-axle tractor-semitrailers towing double trailers, due to spinouts; trucks are screened at Cisco (eastbound) and Mogul (westbound) and must carry maximum chains, permit loads are prohibited, and all westbound trucks must stop at the brake-check area west of Nyack</td></tr>'),
 (r'<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td><b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)</td></tr>'),
 (r'<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Fri Dec 4; last known (Nov 30): no current condition report for SR-431 (segments last updated Nov 3–21), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td>.*?</td></tr>',
  '<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td><b>Open</b> — no restrictions reported on SR-267 (Caltrans, 6:03 AM today)</td></tr>'),
 (r'<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Fri Dec 4; last known (Nov 30): no fresh NDOT report for the Nevada side; on the California side, US-50 carries chain control from Pollock Pines to Meyers this morning (see Echo Summit)</td></tr>'),
 (r'<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Fri Dec 4; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td>.*?</td></tr>',
  '<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td><b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive with snow tires from 3 mi east of Pollock Pines to Meyers, across the summit (Caltrans, 6:03 AM today); a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line</td></tr>'),
 (r'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td><b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive with snow tires from Picketts Junction to 2.7 mi south of the US-50 junction, across the pass (Caltrans, 6:04 AM today)</td></tr>'),
 (r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td>.*?</td></tr>',
  '<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive with snow tires from Ham&#8217;s Station (Amador Co) to 1 mi west of Woodfords (Alpine Co), across the pass (Caltrans, 6:03 AM today); the CHP chain posting reads SR-88 R2, Ham&#8217;s Station to Crystal Springs, with the Carson Spur open</td></tr>'),
 (r'<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td><b>Closed</b> — for the winter, US 395 to SR-4 (Caltrans, 6:04 AM today)</td></tr>'),
 (r'<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, Mt. Reba turnoff to SR-89 (Caltrans, 6:03 AM today); chain control on the open lower stretch — chains required from 4.5 mi east of Arnold to the Mt. Reba turnoff</td></tr>'),
 (r'<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 6:03 AM today)</td></tr>'),
 (r'<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, 6 mi east of Strawberry to US 395 (Caltrans, 6:03 AM today)</td></tr>'),
 (r'<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 6:03 AM today); chain control on the open lower stretch — chains required on all vehicles except 4-wheel-drive with snow tires, 5 mi west of Long Barn to 6 mi east of Strawberry</td></tr>'),
 (r'<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td>.*?</td></tr>',
  '<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td><b>Open</b> — no restrictions reported on US-395 in the northern area, this summit&#8217;s stretch included (Caltrans, 6:04 AM today); chains or snow tires are required far south in Mono County, from north of Bishop to the SR-158 junction stretches</td></tr>'),
 (r'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td>.*?</td></tr>',
  '<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td><b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 6:04 AM today)</td></tr>'),
]
for pat,repl in rows:
    html=sub(pat,repl,html,flags=re.S,label="pass row "+pat[12:40])
html=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Fri Dec 4, 2026, 6:03–6:04 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:04 AM today (the Amador / Calaveras chain-control posting, SR-88 R2 Ham&#8217;s Station to Crystal Springs) · NDOT could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

html=sub(r'<p><b>Today’s joke:</b> What do you call cheese that isn&#8217;t yours\? …Nacho cheese\.</p>','<p><b>Today’s joke:</b> Why did the scarecrow win an award? …Because he was outstanding in his field.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What runs but never walks, has a mouth but never talks, and has a bed but never sleeps\? — Answer: A river\.</b></p>','<p><b>Yesterday&#8217;s riddle: What has one eye but can&#8217;t see? — Answer: A needle.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What has one eye but can&#8217;t see\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What has keys but can&#8217;t open a single lock?</p>',html,label="riddle today")

# Daily Question roll-over: Dec 3 Q3 result (few-readers line, already in the box — Q3 returns to bench); today Q4
html=sub(r'<div class="card" id="daily-q" data-date="2026-12-03" data-q="3">','<div class="card" id="daily-q" data-date="2026-12-04" data-q="4">',html,label="dq attrs")
html=sub(r'<p class="dq-q">White lights or colored lights\?</p>','<p class="dq-q">Eggnog: yes or no?</p>',html,label="dq question")
old_choices='''    <button type="button" class="dq-choice" data-t="dq-03-a" aria-pressed="false">White</button>
    <button type="button" class="dq-choice" data-t="dq-03-b" aria-pressed="false">Colored</button>
    <button type="button" class="dq-choice" data-t="dq-03-c" aria-pressed="false">Both</button>'''
new_choices='''    <button type="button" class="dq-choice" data-t="dq-04-a" aria-pressed="false">Yes</button>
    <button type="button" class="dq-choice" data-t="dq-04-b" aria-pressed="false">No</button>
    <button type="button" class="dq-choice" data-t="dq-04-c" aria-pressed="false">What&#8217;s eggnog?</button>'''
if old_choices not in html: raise SystemExit("dq choices not found")
html=html.replace(old_choices,new_choices,1)

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
