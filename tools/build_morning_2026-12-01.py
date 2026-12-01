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

html=sub(r'<meta name="fg-edition" content="2026-11-30-evening">','<meta name="fg-edition" content="2026-12-01-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Tuesday, December 1, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
# Masthead fx — Christmas window: N = 3*4 + 0 = 12; 12 mod 5 = 2 -> fx-leaves
html=sub(r'<header class="masthead fx-[a-z]+">','<header class="masthead fx-leaves">',html,label="masthead fx")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ⛓ Chain control (R2) on SR-88 over Carson Pass; rain likely in the foothills this morning, high 56°, clearing tonight, low 43°; SR-49, SR-124, SR-104 &amp; SR-26 clear in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Giving Tuesday in the foothills — chain control back on Carson Pass, morning rain that clears by dark, and six events on the calendar <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> It is <b>Giving Tuesday</b> in the foothills, and the weather is doing two things at once. Down here the morning brings <b>rain likely before 4 PM (chance 60%), high near 56</b>, then the sky clears tonight — <b>partly cloudy, low near 43</b> — and <b>no National Weather Service alert is in effect</b> for the Fiddletown point. Up high, winter is back on the home crossing: <b>chain control is in effect on SR-88 over Carson Pass</b> — Caltrans&#8217; 6:02 AM report requires <b>chains on all vehicles except four-wheel-drive with snow tires, from 6.3 miles east of Peddler Hill to 5 miles west of Picketts Junction</b> (R2; the CHP board carries the same control, Peddler Vista to Red Lake Creek). The board&#8217;s one beat collision is a <b>deer strike on SR-88 at SR-104</b> at 5:38 AM — no injuries, the vehicle driveable. Every other route the paper checks in the beat — <b>SR-49, SR-124 and SR-104 — reports no restrictions</b>; SR-26&#8217;s only control is nighttime construction far west in San Joaquin County. The day&#8217;s events, built only from the events database, run to <b>six in-beat events</b>: <b>Coffee &amp; Conversations</b> in Jackson at 8:00 AM, the <b>Fiddletown Community Center&#8217;s Giving Tuesday porch donations</b> at 1:30 PM, <b>Tapas Tuesday at Krissie Vineyards</b> at 3:00 PM, the <b>FNRW at Amador Giving Tuesday</b> in Martell at 4:00 PM, and Jackson&#8217;s two season-long light displays burning through the wet morning. Carry chains over the crest; down here, the umbrella can retire by evening. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;All things are perfectly resolved in the Unborn.&#8221;</p>
      <p>Bankei&#8217;s &#8220;Unborn&#8221; is his word for the mind before worry gets to work on it — and in plain words for a Giving Tuesday morning: most of what the day asks of us is already settled before we start fretting. Give what you meant to give, drive the pass the way the signs say, and let the rest resolve itself.</p>
      <p class="meta">— Bankei · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Roads — CHAIN CONTROL on SR-88 over Carson Pass this morning (R2).</b> Caltrans&#8217; morning report (6:02 AM) reads: <b>chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels, from 6.3 miles east of Peddler Hill (Amador Co) to 5 miles west of Picketts Junction (Alpine Co)</b>. The CHP board carries the same control as R2, Peddler Vista to Red Lake Creek (Incident 0026, posted 3:31 AM). Every other route the paper checks in the beat is clear: <b>SR-49, SR-124 and SR-104 all report no traffic restrictions</b> in the foothills — no closures and no one-way control. SR-26&#8217;s only control is one-way traffic for nighttime construction from the SR-99 junction east 10.7 miles in San Joaquin County (8 PM–5 AM, through Dec 4), well west of the beat. Farther north, SR-49 also carries chain control from Bassetts to Sattley in Sierra County — that is Yuba Pass, not the foothills stretch.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-49, SR-124, SR-104 &amp; SR-26, checked 6:02 AM PT, Dec 1 · CHP CAD Traffic — Stockton center, read 6:03 AM PT, Dec 1</p></div>
    <div class="item"><p><b>Weather — no alert in effect; rain this morning, clearing tonight.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> rain likely before 4 PM, mostly cloudy, high near 56 with temperatures falling to around 53 in the afternoon — chance of precipitation 60%, less than a tenth of an inch expected, on a light north-northwest wind. <b>Tonight:</b> partly cloudy, low near 43 rising to around 46 overnight. Wednesday turns sunny before rain returns Thursday (90%).</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 6:00 AM PT, Dec 1</p></div>
    <div class="item"><p><b>CHP board — four incidents at the morning read; a deer strike on SR-88 at SR-104.</b> The Stockton center&#8217;s board, updated <b>6:03 AM</b>, holds <b>four incidents</b>. In the beat: a <b>no-injury collision on <a href="https://maps.apple.com/?ll=38.34336,-120.87808&amp;q=SR-88%20%2F%20SR-104">SR-88 / SR-104</a></b> (Incident 0033, reported 5:38 AM, Amador area) — a black Kia Telluride struck a deer just east of the SR-104 junction; the vehicle is driveable and crews could not locate the deer. Also in the beat: the <b>SR-88 chain control</b> (Incident 0026; see Roads above). The other two are outside the beat: <b>unknown-injury collisions in Tracy</b> — at W Bethany Rd / Reeves Rd (Incident 0038, 5:53 AM) and Hansen Rd / Byron Rd (Incident 0034, 5:42 AM). No closure is posted anywhere on the board.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:03 AM PT, Dec 1</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:03 AM PT, Dec 1</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('/tmp/events_all.json')) if e.get('slug')}
def esc(t):
    return (t or '').replace('&','&amp;').replace('’','&#8217;').replace('‘','&#8216;').replace('“','&#8220;').replace('”','&#8221;').replace('–','&#8211;')
def fmt_time(t):
    if not t: return "All day"
    h=int(t[:2]); m=t[3:5]; ap="AM" if h<12 else "PM"; h12=h%12 or 12
    return f"{h12}:{m} {ap}"
def card(slug):
    e=ev[slug]; name=esc(e['name']); venue=esc(e['location']); host=esc(e.get('host_org') or 'host not named in the record')
    desc=esc((e.get('short_description') or e.get('description') or '').strip())
    if len(desc)>260: desc=desc[:257].rsplit(' ',1)[0]+'…'
    time=fmt_time(e.get('start_time'))
    mq=venue.replace(' ','+').replace(',','%2C').replace('&','%26')
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 1 · Host: {host}</p></div></article>')

today_intro='<p><b>Giving Tuesday — six in-beat events today.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>six in-beat events stand today</b>, listed below as cards in time order, verified against the feed this morning. The day belongs to Giving Tuesday: coffee with the Chamber in Jackson at 8:00 AM, donations and hot chocolate on the <b>Fiddletown Community Center</b> porch at 1:30 PM (the Amador Community Foundation matches a percentage of today&#8217;s gifts), Tapas Tuesday at <b>Krissie Vineyards</b> in Shenandoah Valley at 3:00 PM, and the <b>Fiddletown Neighborhood Radio Watch</b> at the county Giving Tuesday gathering in Martell at 4:00 PM. Running underneath it all, Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> stay lit through Dec 31 — at their best tonight, once the morning rain clears.</p>\n'
cards=today_intro
for s in ["coffee-conversations-2026-12-01","giving-tuesday-porch-donations-fiddletown-community-center-2026","tapas-tuesday-krissie-vineyards-2026-12-01","fnrw-amador-giving-tuesday-2026","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]: cards+="\n"+card(s)
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Wed Dec 2:</b> <b>Amador All Stars</b> at Feist Wines, Drytown · <b>Christmas in Ioneberry R.F.D.</b>, Cornerstone Church, Ione, 5:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 1</p></div>
    <div class="item"><p><b>Thu Dec 3:</b> the <b>Amador City Holiday Market</b> opens (Dec 3–6) · <b>Christmas in Ioneberry R.F.D.</b>, Ione, 5:30 PM · the <b>Fiddletown Community Center&#8217;s Annual Meeting</b>, 5:30 PM (see the Center&#8217;s own section below).</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 1</p></div>
    <div class="item"><p><b>Fri Dec 4:</b> <b>CE Barrel Racing — Cowboy Christmas Tree Race</b>, Ed Hughes Memorial Arena, Ione · <b>Christmas in Ioneberry R.F.D.</b>, Ione, 5:30 PM · <b>Ione Hometown Christmas</b>, downtown Ione, 5:00 PM · <b>Sutter Creek Christmas Open House</b> opens, downtown Sutter Creek, 6:00 PM (runs Fri–Sat) · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 1</p></div>
    <div class="item"><p><b>Sat Dec 5:</b> <b>Amador Cars &amp; Coffee</b>, Raley&#8217;s, Jackson, 8:00 AM · <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Besties Vendor Event</b>, American Legion Hall, Jackson, 10:00 AM · <b>Plymouth Christmas Market</b>, Main Street, Plymouth, 11:00 AM · <b>Start on Steiner Holiday Open House</b> opens, Plymouth, 11:00 AM · <b>Holiday Wreath Making at Fraser Family Vineyards</b>, Plymouth, 11:00 AM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>Mistletoe on Main Street</b>, Amador City, 5:00 PM · <b>Sutter Creek Las Posadas Candlelight Walk</b>, 6:00 PM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>Summer Night City — ABBA Tribute</b>, Jackson Rancheria, 7:00 PM · <b>Sha Na Now</b>, Sutter Creek Theatre, 7:00 PM · <b>Stealing the Covers</b> at Feist Wines, Drytown, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 1</p></div>
    <div class="item"><p><b>Sun Dec 6:</b> <b>Volcano Farmers Market</b>, Main Street, Volcano, 9:00 AM · <b>Start on Steiner Holiday Open House</b> second day, Plymouth, 11:00 AM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>On The Farce Day of Christmas — Sunday Matinee</b>, Volcano, 2:00 PM · <b>2026 Holiday Extravaganza</b>, Community Church of Pine Grove, 3:00 PM · <b>Game Day!</b> at the Fiddletown Community Center, 3:00 PM (see the Center&#8217;s own section below).</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 1</p></div>
    <div class="item"><p><b>Mon Dec 7 — a quiet Monday:</b> no timed events in the beat stand in the events database for Monday — the season&#8217;s light displays run on, and the calendar rests before its second weekend.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 1</p></div>
    <div class="item"><p><b>Tue Dec 8:</b> <b>Coffee &amp; Conversations</b>, Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 1</p></div>
  '''
html=replace_block(html,"week-events",week)

s0,e0=block_span(html,"community-center")
blk=html[s0:e0].replace("Checked Nov 30","Checked Dec 1").replace("Checked Nov 29","Checked Dec 1")
html=html[:s0]+blk+html[e0:]

s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Tue Dec 1 — a quiet Tuesday on the circuit.</b> The standing meets are Saturday affairs, so no meet runs today. Next up: <b>Amador Cars &amp; Coffee, Sat Dec 5</b> at Raley&#8217;s in Jackson, and the Folsom / El Dorado Hills meet the same morning (El Dorado Hills Town Center — Dec 5 is a 1st Saturday). No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
blk=blk.replace('Next meet, Sat Dec 5 — a 1st Saturday — it&#8217;s El Dorado Hills Town Center.','Next meet, Sat Dec 5 — a 1st Saturday — it&#8217;s El Dorado Hills Town Center.')
html=html[:s0]+blk+html[e0:]

christmas='''
    <p class="meta" style="margin-bottom:6px">THE SEASON BEYOND THE FOOTHILLS · THE OLD GOLD RUSH TOWNS, ONE LINE EACH · FROM THE GAZETTE&#8217;S EVENTS DATABASE</p>
    <p>The foothills&#8217; own celebrations stay in Today in the Foothills, above. This is the wider ring — how the Gold Rush towns down the Mother Lode and over the ridge are doing Christmas this year.</p>
    <p style="margin-top:6px"><b>Wed Nov 25 – Sun Dec 20</b> · <a href="http://www.visittuolumne.com/eventdetail/2170/christmas-town-sonora-list-of-events-and-activities"><b>Christmas Town Sonora</b></a> — downtown Sonora turns out for the season: Christmas Tree Lane, Santa&#8217;s Village in Courthouse Park, and the lighting of the Red Church.</p>
    <p style="margin-top:6px"><b>Fridays through Dec 18</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Grass Valley Cornish Christmas</b></a> — the 58th annual, on Mill &amp; Main Streets, Grass Valley, 6:00–9:00 PM every Friday.</p>
    <p style="margin-top:6px"><b>Fri–Sat Dec 4–5</b> · <a href="https://craftfairs.app/fair/ca/mariposa/soroptimist-christmas-craft-fair"><b>Mariposa Christmas Craft Fair</b></a> — the Soroptimist International of Mariposa annual fair at the Mariposa County Fairgrounds, from 9:00 AM.</p>
    <p style="margin-top:6px"><b>Fri Dec 4</b> · <a href="https://www.visittuolumne.com/events"><b>Twain Harte Winter Wonderland Parade</b></a> — downtown Twain Harte: tree lighting and sing-along 5:30 PM, parade at 6:00 PM.</p>
    <p style="margin-top:6px"><b>Fri Dec 4</b> · <a href="https://www.cabinunderthetrees.com/notes-from-the-pines-winter-cabin-bear-valley-christmas"><b>Murphys Christmas Open House</b></a> — downtown Murphys closes its streets for the evening, 5:00–8:00 PM, free.</p>
    <p style="margin-top:6px"><b>Fri–Sat Dec 4–5</b> · <a href="https://www.visittuolumne.com/events"><b>Columbia Lamplight Tours</b></a> — an 1850s Christmas by lamplight at Columbia State Historic Park.</p>
    <p style="margin-top:6px"><b>From Fri Dec 4</b> · <a href="https://railtown1897.org/visit/events/polar"><b>Polar Express at Railtown 1897</b></a> — the Santa train out of Jamestown, 4:30 PM departures on select dates through the season.</p>
    <p style="margin-top:6px"><b>Sat Dec 5</b> · <a href="https://www.visitplacer.com/events/?start_date=&amp;end_date=&amp;cost=free"><b>Auburn Festival of Lights Parade</b></a> — downtown Auburn&#8217;s evening lights parade, 5:30 PM.</p>
    <p style="margin-top:6px"><b>Sat–Sun Dec 5–6</b> · <a href="https://eldoradobuzz.com/p/christmas-events-el-dorado-county-2026"><b>Georgetown Christmas Market</b></a> — downtown Georgetown&#8217;s market.</p>
    <p style="margin-top:6px"><b>Sun Dec 6</b> · <a href="https://eldoradobuzz.com/p/christmas-events-el-dorado-county-2026"><b>Hangtown Christmas Parade</b></a> — Broadway &amp; Main St, Placerville, 1:00 PM.</p>
    <p style="margin-top:6px"><b>Dec 6, 9, 13, 16 &amp; 20</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Nevada City Victorian Christmas</b></a> — downtown Nevada City (Broad &amp; Commercial Streets) — five dates across the season.</p>
    <p style="margin-top:6px"><b>Sat Dec 12</b> · <a href="https://eldoradobuzz.com/p/christmas-events-el-dorado-county-2026"><b>Christmas in Coloma</b></a> — Christmas where gold was found: Marshall Gold Discovery State Historic Park, 10:00 AM–4:00 PM.</p>
    <p class="meta" style="margin-top:8px">The full season, town by town, lives in the <a href="https://events.fiddletowngazette.com/">Gold Country events database →</a></p>
  '''
html=replace_block(html,"gold-country-christmas",christmas,tag="section")

history='''
    <div class="hist-hl"><p>⭐ <b>Snowbound on the crest, 180 years ago today — 1846: Patrick Breen&#8217;s diary at Donner Lake.</b> The desk dug the record back to the Gold Rush&#8217;s doorstep, as it does every morning, and today the Sierra itself answers. Trapped by snow at the lake that now bears the Donner name, Irish immigrant <b>Patrick Breen</b> writes in his diary for <b>Tuesday, December 1, 1846</b>: still snowing, wind west, snow about five and a half to six feet deep — &#8220;difficult to get wood, no going from the house&#8221; — the party&#8217;s cattle nearly all killed or lost in the snow, with no hope of finding them alive. It is the winter of 1846–47 told from inside it, on the same crest where this morning&#8217;s chain controls run. Breen, his wife Margaret and their seven children all lived to reach California.</p></div>
    <p><b>1913 — Ford&#8217;s moving assembly line (Dec 1)</b> — the Ford Motor Company introduces the first moving assembly line at Highland Park, Michigan, cutting the time to build a Model T chassis from over twelve hours to about an hour and a half.</p>
    <p><b>1955 — Rosa Parks keeps her seat (Dec 1)</b> — in Montgomery, Alabama, Rosa Parks refuses to give up her bus seat to a white passenger and is arrested; the 381-day Montgomery bus boycott follows, and a young pastor named Martin Luther King, Jr. steps onto the national stage.</p>
    <p><b>1959 — The Antarctic Treaty is signed (Dec 1)</b> — twelve nations, including the United States and the Soviet Union, sign in Washington, reserving Antarctica for peaceful scientific research — the first arms-control agreement of the Cold War.</p>
    <p><b>1990 — The Channel Tunnel breaks through (Dec 1)</b> — British and French tunnellers meet beneath the English Channel, joining Britain to the European mainland by land for the first time since the Ice Age.</p>
    <p class="meta" style="margin-top:8px">Sources: Diary of Patrick Breen (Academy of Pacific Coast History / Bancroft Library text — the Dec 1, 1846 entry, via donnerpartydiary.com) · HISTORY / on-this-day timelines (Ford assembly line · Rosa Parks · Antarctic Treaty · Channel Tunnel) · Checked Dec 1, 2026 · Staged in history/2026-12-01.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Nov 30</h2>','<h2>📜 This Day in History — Dec 1</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 16 · Tue Dec 1, 2026</p>
    <h3 style="margin:4px 0 6px">Lower Fairchild Building — County/Local marker, Placerville</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;F.A. Gerbode began construction of this building for W.A. (Will) Fairchild in 1903. Family legend says that when excavation began, enough gold was found to finance the project which totaled $16,000. The building&#8217;s two stories, much like today, housed two stores on the first floor, including Fairchild&#8217;s Pharmacy, and 15 office rooms on the second floor. In the early days, Fairchild&#8217;s Pharmacy featured an elaborate marble-topped soda fountain. Here also customers could purchase &#8216;Real Photo Postcards&#8217; that Will and his wife &#8216;Frankie&#8217; (Frances) had commissioned. Their vast array of collectable post cards lined a large area of one of the store&#8217;s entry walls and depicted scenes of El Dorado County businesses, homes, landmarks and notable citizens. Another popular item was Fairchild&#8217;s barb wire oil, said to speed the cure of everything from saddle galls to chapped hands. Frances Fairchild was interested in culture and art of the local Native American tribes and acquired a large number of Maidu and Miwok baskets which lined nearly the entire promenade of the store&#8217;s walls. Erected by Heritage Association of El Dorado County.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.729283,-120.800867&amp;q=Lower%20Fairchild%20Building">On Main Street, Placerville, on the right when traveling west — at or near 429 Main Street</a> — the two-story 1903 Fairchild Building itself, still holding its corner of Placerville&#8217;s Main Street.</p>
    <p>A building paid for, legend says, by the gold dug out of its own foundation hole: Will Fairchild&#8217;s pharmacy sold soda-fountain drinks, postcards of the whole county, and a barb-wire oil that promised to cure nearly anything — while Frances Fairchild filled its walls with Maidu and Miwok baskets. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures. (The catalog record&#8217;s plaque text is cut short; the desk completed it in full from the marker&#8217;s HMdb page before printing, as the standing rule requires.)</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/lower-fairchild-building.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=35579">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-01.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn about 52 degrees up in the south at 8 PM, no Moon in the evening sky, Jupiter and Mars rising late evening, Venus before dawn"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — about 52° up in the south at 8 PM, up all evening. There is no Moon in the evening sky — the waning crescent does not rise until about 1:00 AM, so the early sky is properly dark. Pegasus rides high overhead, and Cassiopeia climbs in the northeast.</p>
    <p>🌒 <b>Moon:</b> waning crescent — about 40% lit, one night past last quarter. It sets at 12:45 PM today and rises about 1:00 AM Wednesday.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night (sets about 2:00 AM). Jupiter rises about 10:45 PM and Mars about 11:00 PM, both brilliant before dawn. Venus is a pre-dawn object only (it rises about 3:45 AM Wednesday). Mercury is not an evening target tonight.</p>
    <p><b>Notable — the Geminids are building:</b> the year&#8217;s most reliable meteor shower peaks the night of Dec 13–14, and early Geminids are possible on any clear late night this week — tonight&#8217;s moonless evening is the week&#8217;s darkest start.</p>
    <p><b>Viewing note (honest):</b> today brings <b>rain likely before 4 PM (60%)</b>, but tonight turns <b>partly cloudy, low near 43</b> — the rain clears out this afternoon, so by 8 PM Saturn should show between clouds, and the moonless dark is the real prize after midnight.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 1, 2026 · Staged in sky/2026-12-01.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:01 AM · Sunset 4:42 PM — a 9-hour-41-minute day, and shrinking.</p>
    <p>Moon: waning crescent — about 40% lit, one night past last quarter. It sets at 12:45 PM today and rises about 1:00 AM Wednesday; the evening sky is moonless.</p>
    <p>📅 A Giving Tuesday in the foothills. Today, Tue Dec 1, the foothills run on PST (standard time) until March. Ahead on the civic clock: the Plymouth subdivision EIR scoping meeting Thu Dec 3 at 6:00 PM, and the Fiddletown Community Center&#8217;s Annual Meeting the same evening at 5:30 PM.</p>
    <p>Day 335 of 2026 · 30 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b>Horace Silver — <a href="https://music.apple.com/us/album/song-for-my-father-the-rudy-van-gelder-edition-remastered/724730628"><i>Song for My Father</i></a> (1964)</b></p>
    <p>Back to piano-led home base for a Tuesday — Silver&#8217;s hard bop is melody and swing first, with the bossa-tinged title track, &#8220;The Kicker&#8221; and the trio piece &#8220;Lonely Woman.&#8221; Warm, earthy and instantly hummable; the Quests will love its Blue Note space.</p>
    <p class="meta">Music Buddy's pick for Tuesday, December 1, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    <p class="meta" style="margin-top:8px">Every pick so far stands in <a href="album-archive.html">The Album of the Day Archive</a>.</p>
  '''
html=replace_block(html,"album-of-the-day",album)

# Sierra Passes — FULL fresh rebuild (standing instruction through Sun Dec 6 Evening)
html=sub(r'<p>The desk re-read <b>all 21 crossings fresh this evening</b>.*?</p>','<p>The desk re-read <b>all 21 crossings fresh this morning</b> — and winter is working the high country again: <b>SR-88 carries R2 chain control over Carson Pass</b> (Caltrans, 6:02 AM today — see the Safety Wire), <b>I-80 carries chain control over Donner Summit</b> (chains required except 4-wheel-drive with snow tires, Kingvale to the Donner Lake Interchange, with trucks screened at Applegate and Mogul), and <b>SR-49 carries chain control over Yuba Pass</b> (Bassetts to Sattley, in Sierra County). The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road; US-395&#8217;s high-wind advisory still runs from Bishop to the Nevada line, Conway Summit&#8217;s stretch included; and the three Nevada-side passes stay marked Check before you go — NDOT could not be freshly read this morning, so those rows carry their last known status with its read time stated, never a silent carry. Eight crossings read fully open. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
rows=[
 (r'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td>.*?</td></tr>',
  '<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td><b>Open</b> — no restrictions at the pass (Caltrans, 6:03 AM today); one-way controlled traffic on SR-36&#8217;s coast stretch in Humboldt County (slide removal and emergency work)</td></tr>'),
 (r'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td>.*?</td></tr>',
  '<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td><b>Open</b> — no restrictions reported on SR-44 (Caltrans, 6:04 AM today)</td></tr>'),
 (r'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td>.*?</td></tr>',
  '<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td><b>Open</b> — no restrictions reported on SR-70 (Caltrans, 6:03 AM today)</td></tr>'),
 (r'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td>.*?</td></tr>',
  '<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td><b>Chain control</b> — chains required on all vehicles except 4-wheel-drive with snow tires, from Bassetts to Sattley (Sierra Co) (Caltrans, 6:02 AM today)</td></tr>'),
 (r'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td><b>Open</b> — no restrictions reported on SR-89 north of Truckee (Caltrans, 6:03 AM today)</td></tr>'),
 (r'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Chain controls</b> — chains required on all vehicles except 4-wheel-drive with snow tires, from Kingvale to the Donner Lake Interchange eastbound and from the Donner Lake Interchange to 4.7 mi west of Kingvale westbound; trucks screened at Applegate (eastbound) and at Mogul, west of Reno (westbound), and must have maximum chains in their possession to proceed; permit loads prohibited (Caltrans, 6:02 AM today)</td></tr>'),
 (r'<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td><b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)</td></tr>'),
 (r'<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Tue Dec 1; last known (Nov 30): no current condition report for SR-431 (segments last updated Nov 3–21), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td>.*?</td></tr>',
  '<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td><b>Open</b> — no restrictions reported on SR-267 (Caltrans, 6:03 AM today)</td></tr>'),
 (r'<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Tue Dec 1; last known (Nov 30): no fresh NDOT report for the Nevada side; Caltrans lists no restrictions on US-50 this morning (a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line)</td></tr>'),
 (r'<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Tue Dec 1; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td>.*?</td></tr>',
  '<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td><b>Open</b> — no restrictions reported on US-50 at the pass (Caltrans, 6:02 AM today); a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line</td></tr>'),
 (r'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td><b>Open</b> — no restrictions reported on SR-89 (Caltrans, 6:03 AM today; the SR-89 report&#8217;s only closure is Monitor Pass, below)</td></tr>'),
 (r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td>.*?</td></tr>',
  '<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Chain control</b> — R2 on SR-88 from 6.3 mi east of Peddler Hill to 5 mi west of Picketts Jct: chains required on all vehicles except 4-wheel-drive with snow tires on all 4 wheels (Caltrans, 6:02 AM today; CHP CAD carries the same control, Peddler Vista to Red Lake Creek)</td></tr>'),
 (r'<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td><b>Closed</b> — for the winter, US 395 to SR-4 (Caltrans, 6:03 AM today)</td></tr>'),
 (r'<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, Mt. Reba turnoff to SR-89 (Caltrans, 6:02 AM today); chain control on the open stretch below the closure — chains required except 4-wheel-drive with snow tires, from 2 mi west of the Mt Reba Turnoff to the turnoff</td></tr>'),
 (r'<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 6:02 AM today)</td></tr>'),
 (r'<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, 6 mi east of Strawberry to US 395 (Caltrans, 6:02 AM today)</td></tr>'),
 (r'<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 6:02 AM today); chain control on the open lower stretch — chains required on all vehicles except 4-wheel-drive with snow tires, 5 mi west of Long Barn to 6 mi east of Strawberry</td></tr>'),
 (r'<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td>.*?</td></tr>',
  '<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td><b>Open</b> — a high wind advisory is in effect on US-395 from Bishop to the Nevada State Line, this summit&#8217;s stretch included: travel is not recommended for campers, trailers, or permit loads; regular cars unaffected (Caltrans, 6:02 AM today)</td></tr>'),
 (r'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td>.*?</td></tr>',
  '<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td><b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 6:02 AM today)</td></tr>'),
]
for pat,repl in rows:
    html=sub(pat,repl,html,flags=re.S,label="pass row "+pat[12:40])
html=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Mon Nov 30, 2026, 5:26–5:27 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Tue Dec 1, 2026, 6:02–6:04 AM PT for this Morning Edition · CHP CAD Traffic (SR-88 chain-control posting + the SR-88/SR-104 collision, read 6:03 AM today) · NDOT could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

html=sub(r'<p><b>Today’s joke:</b> Why did the bicycle fall over\? …Because it was two-tired\.</p>','<p><b>Today’s joke:</b> What do you call a snowman with a six-pack? …An abdominal snowman.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What has many keys but can&#8217;t open a single lock\? — Answer: A piano\.</b></p>','<p><b>Yesterday&#8217;s riddle: The more of me you take, the more you leave behind. What am I? — Answer: Footsteps.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> The more of me you take, the more you leave behind\. What am I\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What can you catch, but never throw?</p>',html,label="riddle today")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
