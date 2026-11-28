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

html=sub(r'<meta name="fg-edition" content="2026-11-27-evening">','<meta name="fg-edition" content="2026-11-28-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Saturday, November 28, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<header class="masthead fx-leaves">','<header class="masthead fx-snow">',html,label="masthead fx (formula: Nov 28 Morning = fx-snow)")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🎄 Small Business Saturday in the foothills: partly sunny, 65°; tonight partly cloudy, low 50°; Sunday rain likely, thunderstorms possible; roads clear — no restrictions on SR-49, SR-88, SR-124 or SR-104; one CHP collision in Stockton, none in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Small Business Saturday, foothills style — the season&#8217;s fullest day: a foundry open day, Jackson&#8217;s Christmas Delights finale, and the Rockin&#8217; Rousers under the big fiddle tonight, with Sunday&#8217;s storm still a day away <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> Small Business Saturday in the foothills, and the fullest day of the season so far. At the morning checks, <b>no National Weather Service alert is in effect</b> for the Fiddletown point; <b>Caltrans&#8217; morning reports list no restrictions on SR-49, SR-88, SR-124, or SR-104</b> — no closures and <b>no chain control</b>; and the <b>CHP Stockton board, read at 6:08 AM, holds a single incident</b> — a no-injury collision on Hwy 99 at Eight Mile Rd in Stockton, well west of the beat (see the Safety Wire). The day&#8217;s events, built only from the events database, run to <b>seventeen in-beat events spanning today</b>: <b>Baked in Amador&#8217;s Sourdough Breakfast</b> in Volcano at 8:00 AM, <b>Knight Foundry&#8217;s Open Day</b> in Sutter Creek, <b>Jackson&#8217;s Christmas Delights finale</b> tonight — the <b>Festival of Trees at 6:00 PM</b>, the <b>Tunnel of Lights</b> lit through Dec 31 — <b>Lacy J Dalton&#8217;s Country Christmas</b> in Sutter Creek at 7:00 PM, and the <b>Rockin&#8217; Rousers at the Fiddletown Community Center</b> (doors 6 PM; see its own section below). <b>Today:</b> partly sunny, high near 65. <b>Tonight:</b> partly cloudy, low near 50. Enjoy it — Sunday turns wet, with rain likely and thunderstorms possible (see the Safety Wire and the Outlook panel below). <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;Nature does not hurry, yet everything is accomplished.&#8221;</p>
      <p>For the busiest shopping Saturday of the year, in plain words: the foothills keep their own pace. The foundry opens when it opens, the trees light when they light, and everything on today&#8217;s long list gets done in its turn — no hurry required.</p>
      <p class="meta">— Zen tradition · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Weather — no alert in effect this morning; Sunday&#8217;s storm is the weekend&#8217;s weather event.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> partly sunny, high near 65. <b>Tonight:</b> partly cloudy, low near 50. Then the turn: <b>Sunday brings rain likely, then showers and thunderstorms</b> — south-southeast wind 3 to 12 mph with <b>gusts as high as 29 mph</b>, and the chance of precipitation at 99–100% through Sunday night, when gusts may reach 31 mph and rainfall runs between three quarters of an inch and an inch. Rain likely continues Monday. Nothing about today needs battening down — but loose outdoor holiday decorations are worth a thought before Sunday&#8217;s gusts.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 6:00 AM PT, Nov 28</p></div>
    <div class="item"><p><b>Roads — clear on every route the paper checks, on Small Business Saturday morning.</b> Caltrans&#8217; morning reports list <b>no traffic restrictions</b> on <b>SR-49, SR-88, SR-124, or SR-104</b> — no closures, no one-way control, and <b>no chain control</b> anywhere on the four. Small Business Saturday traffic is the only slowdown to expect, around Plymouth and Shenandoah through the day and on Jackson&#8217;s Main Street tonight.</p><p class="meta">Source: Caltrans road reports for SR-49, SR-88, SR-124 &amp; SR-104, checked 6:08 AM PT, Nov 28</p></div>
    <div class="item"><p><b>CHP board — one incident at the morning read, down in Stockton.</b> The Stockton center&#8217;s board, updated <b>6:09 AM</b>, holds <b>one incident</b>: a <b>no-injury traffic collision on <a href="https://maps.apple.com/?ll=38.05774,-121.30999&amp;q=N%20Hwy-99%20%2F%20Eight%20Mile%20Rd">N Hwy-99 at Eight Mile Rd</a></b> in Stockton (Incident 0049, reported 4:57 AM, on the northbound frontage just north of Eight Mile Rd). That is the Hwy 99 corridor in Stockton — <b>nothing in Fiddletown, Plymouth, Jackson, or Sutter Creek, and nothing on SR-49, SR-88, SR-124, or SR-104</b>.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:08–6:10 AM PT, Nov 28</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the main column).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:08–6:10 AM PT, Nov 28</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('/tmp/events_all.json'))}
def esc(t):
    return (t or '').replace('&','&amp;').replace('’','&#8217;').replace('‘','&#8216;').replace('“','&#8220;').replace('”','&#8221;').replace('–','&#8211;')
def fmt_time(t):
    if not t: return "All day"
    h=int(t[:2]); m=t[3:5]; ap="AM" if h<12 else "PM"; h12=h%12 or 12
    return f"{h12}:{m} {ap}" if m!="00" else f"{h12}:00 {ap}"
def card(slug):
    e=ev[slug]; name=esc(e['name']); venue=esc(e['location']); host=esc(e.get('host_org') or 'host not named in the record')
    desc=esc((e.get('short_description') or e.get('description') or '').strip())
    if len(desc)>260: desc=desc[:257].rsplit(' ',1)[0]+'…'
    time=fmt_time(e.get('start_time'))
    mq=venue.replace(' ','+').replace(',','%2C').replace('&','%26')
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Nov 28 · Host: {host}</p></div></article>')

today_intro='<p><b>Small Business Saturday — the season&#8217;s fullest day, and it is all local.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>seventeen in-beat events span today</b>, listed below as cards, verified against the feed this morning, Christmas-season events first within each hour. The morning opens in Volcano with <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast at 8:00 AM</b>; Plymouth&#8217;s <b>49er RV Village Christmas Market</b> and <b>Knight Foundry&#8217;s Open Day</b> in Sutter Creek follow at 10:00 AM, and Gibson&#8217;s <b>Soup Cook Off</b> fills Pioneer at noon. Tonight the season turns on in Jackson — <b>Christmas Delights&#8217; final night</b>, the <b>Festival of Trees at 6:00 PM</b>, the <b>Tunnel of Lights</b> lit through Dec 31, free skating at the <b>South Pole Skating Rink</b> — while Sutter Creek hears <b>Lacy J Dalton&#8217;s Country Christmas at 7:00 PM</b>, Volcano stages <b>On The Farce Day of Christmas</b>, and Acorn Ridge runs <b>Cash Blast</b> into <b>Karaoke @ the Ridge</b>. At home, <b>Geoffrey Miller and the Rockin&#8217; Rousers</b> play the Fiddletown Community Center tonight — doors 6 PM — in the Center&#8217;s own section below, not carded here. <b>Tomorrow, Sun Nov 29:</b> a quiet, wet Sunday — Tiny Tim and the Farce matinee in the afternoon (see The Week Ahead).</p>\n'
cards=today_intro
order=["baked-in-amador-sourdough-breakfast-2026-11-28",
"49er-rv-village-christmas-market-2026",
"knight-foundry-open-day-2026-11-28",
"black-friday-wine-sale-avio-vineyards-2026",
"gibsons-roadhouse-soup-cook-off-2026-11-28",
"tiny-tims-christmas-carol-2026-11-28",
"festival-of-trees-jackson-2026",
"cash-blast-acorn-ridge-2026-11-28",
"lacy-j-dalton-country-christmas-2026-11-28",
"on-the-farce-day-of-christmas-2026-11-28",
"karaoke-at-the-ridge-2026-11-28",
"christmas-delights-jackson-2026",
"south-pole-skating-rink-jackson-2026-11-27",
"tunnel-of-lights-jackson-2026",
"great-christmas-light-show-jackson-2026",
"terre-rouge-easton-black-friday-weekend-2026",
"golden-leaves-thanksgiving-weekend-2026"]
for s in order: cards+="\n"+card(s)
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Today, Sat Nov 28 — Small Business Saturday:</b> <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>49er RV Village Christmas Market</b>, Plymouth, 10:00 AM · <b>Knight Foundry Open Day</b>, Sutter Creek, 10:00 AM · <b>Soup Cook Off at Gibson&#8217;s Roadhouse</b>, Pioneer, 12:00 PM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Baker Street West, Jackson, 2:00 PM · <b>Festival of Trees</b>, Jackson, 6:00 PM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>Lacy J Dalton&#8217;s Country Christmas Show</b>, Sutter Creek Theatre, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM · <b>Karaoke @ the Ridge</b>, Acorn Ridge Casino, from 8:00 PM — and <b>Geoffrey Miller and the Rockin&#8217; Rousers</b> at the Fiddletown Community Center, doors 6:00 PM (see the Center&#8217;s own section below). See Today in the Foothills for the cards.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 28</p></div>
    <div class="item"><p><b>Sun Nov 29 — a quiet, wet Sunday:</b> <b>Tiny Tim&#8217;s Christmas Carol</b>, Baker Street West, Jackson, 2:00 PM · <b>On The Farce Day of Christmas — Sunday Matinee</b>, Cobblestone Theatre, Volcano, 2:00 PM · the <b>49er RV Village Christmas Market</b>&#8217;s second day, Plymouth, 10:00 AM · the last day of Avio&#8217;s and Terre Rouge &amp; Easton&#8217;s Black Friday weekend sales · <b>Karaoke @ the Ridge</b> runs its second night at Acorn Ridge. Further out the same morning, the driving club DWA! runs its <b>Morning Motors</b> gathering in Santa Cruz at 8:00 AM — a coastal run, listed here because DWA! is a standing source. Rain likely all day, on the forecast.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 28</p></div>
    <div class="item"><p><b>Tue Dec 1 — Giving Tuesday in Fiddletown:</b> <b>Coffee &amp; Conversations</b>, Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Giving Tuesday Porch Donations</b> with hot cocoa on the Fiddletown Community Center porch, 1:30 PM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · <b>FNRW at Amador Giving Tuesday</b>, Catherine Drexel Hall, Martell, 4:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 28</p></div>
    <div class="item"><p><b>Wed Dec 2:</b> <b>Amador All Stars</b> at Feist Wines, Drytown. <b>Thu Dec 3:</b> the <b>Fiddletown Community Center&#8217;s Annual Meeting</b>, 5:30 PM, and the <b>Amador City Holiday Market</b> opens (Dec 3–6).</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 28</p></div>
    <div class="item"><p><b>Fri Dec 4:</b> <b>Ione Hometown Christmas</b>, downtown Ione, 5:00 PM · <b>Sutter Creek Christmas Open House</b>, downtown Sutter Creek, 6:00 PM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 28</p></div>
    <div class="item"><p><b>Sat Dec 5:</b> <b>Amador Cars &amp; Coffee</b>, Raley&#8217;s, Jackson, 8:00 AM · <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Plymouth Christmas Market</b>, Main Street, Plymouth, 11:00 AM · <b>Start on Steiner Holiday Open House</b> opens, Plymouth, 11:00 AM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>Sutter Creek Las Posadas Candlelight Walk</b>, 6:00 PM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>Summer Night City — ABBA Tribute</b>, Jackson Rancheria, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 28</p></div>
  '''
html=replace_block(html,"week-events",week)

html=sub(r'<p style="margin-bottom:8px">One date to circle at the hall this month — it came in on a flyer from the Center, via Nan:</p>','<p style="margin-bottom:8px">Tonight at the hall — it came in on a flyer from the Center, via Nan:</p>',html,label="fcc intro")

christmas='''
    <p class="meta" style="margin-bottom:6px">THE SEASON BEYOND THE FOOTHILLS · THE OLD GOLD RUSH TOWNS, ONE LINE EACH · FROM THE GAZETTE&#8217;S EVENTS DATABASE</p>
    <p>The foothills&#8217; own celebrations stay in Today in the Foothills, above. This is the wider ring — how the Gold Rush towns down the Mother Lode and over the ridge are doing Christmas this year.</p>
    <p style="margin-top:6px"><b>Wed Nov 25 – Sun Dec 20</b> · <a href="http://www.visittuolumne.com/eventdetail/2170/christmas-town-sonora-list-of-events-and-activities"><b>Christmas Town Sonora</b></a> — downtown Sonora turns out for the season: Christmas Tree Lane, Santa&#8217;s Village in Courthouse Park, and the lighting of the Red Church.</p>
    <p style="margin-top:6px"><b>Fri Nov 27 – Sun Nov 29</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Country Christmas Faire</b></a> — the Nevada County Fairgrounds, Grass Valley — the season&#8217;s big craft faire, through Sunday.</p>
    <p style="margin-top:6px"><b>Fri–Sat Nov 27–28</b> · <a href="https://www.visittuolumne.com/events"><b>Sonora Christmas Artisan Fair</b></a> — Mother Lode Fairgrounds, Sonora, 10:00 AM–4:00 PM — today is its last day.</p>
    <p style="margin-top:6px"><b>Sat Nov 28</b> · <a href="https://www.exploreauburnca.com/events-calendar"><b>Downtown Auburn Christmas Tree Lighting</b></a> — Central Square, Auburn, 3:30–7:00 PM; Santa arrives at 5:30 PM to light the tree.</p>
    <p style="margin-top:6px"><b>Sat Nov 28</b> · <a href="https://www.visitplacer.com/events/?start_date=&amp;end_date=&amp;cost=free"><b>Christmas at the Carnegie</b></a> — Carnegie Arts Center, Auburn, 4:30–7:00 PM: live music and a sing-along, firepit s&#8217;mores, a kids&#8217; craft table, hot cocoa.</p>
    <p style="margin-top:6px"><b>Sun Nov 29</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Nevada City Winter Craft Fair</b></a> — Miners Foundry, Nevada City, 10:00 AM–5:00 PM: the 15th annual, 70+ local makers.</p>
    <p style="margin-top:6px"><b>Fridays through Dec 18</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Grass Valley Cornish Christmas</b></a> — the 58th annual, on Mill &amp; Main Streets, Grass Valley, 6:00–9:00 PM every Friday.</p>
    <p style="margin-top:6px"><b>Fri Dec 4</b> · <a href="https://www.visittuolumne.com/events"><b>Twain Harte Winter Wonderland Parade</b></a> — downtown Twain Harte: tree lighting and sing-along 5:30 PM, parade at 6:00 PM.</p>
    <p style="margin-top:6px"><b>Fri Dec 4</b> · <a href="https://www.cabinunderthetrees.com/notes-from-the-pines-winter-cabin-bear-valley-christmas"><b>Murphys Christmas Open House</b></a> — downtown Murphys closes its streets for the evening, 5:00–8:00 PM, free.</p>
    <p style="margin-top:6px"><b>Fri–Sat Dec 4–5</b> · <a href="https://www.visittuolumne.com/events"><b>Columbia Lamplight Tours</b></a> — an 1850s Christmas by lamplight at Columbia State Historic Park.</p>
    <p style="margin-top:6px"><b>Sat Dec 5</b> · <a href="https://www.visitplacer.com/events/?start_date=&amp;end_date=&amp;cost=free"><b>Auburn Festival of Lights Parade</b></a> — downtown Auburn&#8217;s evening lights parade.</p>
    <p style="margin-top:6px"><b>Sat Dec 5</b> · <a href="https://www.visittuolumne.com/events"><b>Georgetown Christmas Market</b></a> — downtown Georgetown&#8217;s market.</p>
    <p style="margin-top:6px"><b>Sun Dec 6</b> · <a href="https://eldoradobuzz.com/p/christmas-events-el-dorado-county-2026"><b>Hangtown Christmas Parade</b></a> — Broadway &amp; Main St, Placerville.</p>
    <p style="margin-top:6px"><b>Dec 6, 9, 13, 16 &amp; 20</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Nevada City Victorian Christmas</b></a> — downtown Nevada City (Broad &amp; Commercial Streets) — five dates across the season.</p>
    <p style="margin-top:6px"><b>Sat Dec 12</b> · <a href="https://eldoradobuzz.com/p/christmas-events-el-dorado-county-2026"><b>Christmas in Coloma</b></a> — Christmas where gold was found: Marshall Gold Discovery State Historic Park, 10:00 AM–4:00 PM.</p>
    <p class="meta" style="margin-top:8px">The full season, town by town, lives in the <a href="https://events.fiddletowngazette.com/">Gold Country events database →</a></p>
  '''
html=replace_block(html,"gold-country-christmas",christmas,tag="section")

history='''
    <div class="hist-hl"><p>⭐ <b>From our own hills — 1873: a house burns at Buckeye.</b> The county&#8217;s own annals — Mason&#8217;s <i>History of Amador County</i> (1881) — keep the day in a single line: <b>&#8220;November 28. Mrs. Good&#8217;s house at Buckeye burned.&#8221;</b> Buckeye was a small settlement on the Jackson Valley side of the county, and the annals give the fire one line and no more — no cause, no word of whether anyone was hurt. The desk prints it exactly as recorded: on this date 153 years ago, a foothill neighbor lost her house to fire, two days before snow fell around Ione. Some days the local find is a headline; some days it is one honest line, and the line is enough.</p></div>
    <p><b>1895 — The first American automobile race (Nov 28)</b> — the Chicago Times-Herald race runs from Chicago to Evanston and back through the snow, some 54 miles, and J. Frank Duryea wins in about ten hours, averaging near 7 mph. A fitting first for a Cars &amp; Coffee Saturday in car country.</p>
    <p><b>1925 — The Grand Ole Opry makes its radio debut (Nov 28)</b> — Nashville station WSM airs its Barn Dance, the broadcast that becomes the Opry and carries country music into American living rooms for a century.</p>
    <p><b>1942 — The Cocoanut Grove fire, Boston (Nov 28)</b> — fire sweeps the crowded Cocoanut Grove nightclub and kills 492 people, the deadliest nightclub fire in American history. The reforms that follow — outward-swinging doors, lit exit signs, flammability rules — are written in its ashes, and they protect crowds to this day.</p>
    <p><b>1943 — The Tehran Conference opens (Nov 28)</b> — President Franklin D. Roosevelt, Prime Minister Winston Churchill, and Soviet leader Joseph Stalin meet in Tehran, Iran, for the first time, to coordinate the war against Germany — the meeting that sets the course toward D-Day.</p>
    <p><b>1964 — Mariner 4 launches toward Mars (Nov 28)</b> — NASA&#8217;s Mariner 4 lifts off from Cape Kennedy; the following summer it flies past Mars and sends home the first close-up photographs of another planet.</p>
    <p><b>1520 — Magellan reaches the Pacific (Nov 28)</b> — Ferdinand Magellan&#8217;s expedition passes through the strait at the southern tip of South America that now bears his name and enters the vast ocean he names the Pacific.</p>
    <p class="meta" style="margin-top:8px">Sources: Mason, <i>History of Amador County, California</i> (Thompson &amp; West, 1881), chronological annals · USA Today, &#8220;Today in history, November 28&#8221; · Wikipedia (November 28) · on-this-day timelines (first auto race · Grand Ole Opry · Cocoanut Grove · Tehran · Mariner 4 · Magellan) · Checked Nov 28, 2026 · Staged in history/2026-11-28.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Nov 27</h2>','<h2>📜 This Day in History — Nov 28</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 13 · Sat Nov 28, 2026</p>
    <h3 style="margin:4px 0 6px">The Fire Queen — E Clampus Vitus marker, Auburn</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;She was known around town as &#8216;Queen.&#8217; Emily Edwards Casement was a beautiful creole woman who once ran a saloon, dance hall and place of doubtful repute in San Francisco in the 1850s and 1860s. She gained her nickname from responding to a massive fire in 1851 and to another one in 1855 where she dragged four men from a burning building. In 1880, she lived in and had a house of ill-fame just up the street from this location. She made many friends in town, including many upright citizens. When she died in Colfax in 1885, she left her money to many charities and to the children of Auburn and Colfax citizens. Erected 2020 by E Clampus Vitus, Lord Sholto Douglas Chapter #3 and Placer County Historical Society.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.896017,-121.078917&amp;q=The%20Fire%20Queen">On Washington Street just east of Park Street, Auburn</a> — on the left when traveling east, by the post office (Auburn CA 95603).</p>
    <p>Some plaques commemorate mines and courthouses; this one commemorates nerve. Emily Edwards Casement earned &#8220;the Fire Queen&#8221; the hard way — running toward two San Francisco fires, in 1851 and 1855, and dragging four men out of a burning building — then lived her later years up this street in Auburn and left what she had to charity and to the town&#8217;s children. The plaque tells her story whole, so the feature runs plaque-only today; the Placer County Historical Society — which raised the marker with the Clampers in 2020 — keeps a longer account, linked from her HMdb record below. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/the-fire-queen.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=266236">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-11-28.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn about 52 degrees up in the south at 8 PM, the waning gibbous Moon rising about 9:25 PM in the east-northeast, Jupiter and Mars rising late evening, Venus before dawn"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — about 52° up in the south at 8 PM, up all evening. The waning gibbous Moon rises about 9:25 PM in the east-northeast and climbs all night. Pegasus rides high overhead, and Cassiopeia climbs in the northeast.</p>
    <p>🌖 <b>Moon:</b> waning gibbous — about 73% lit, shrinking toward last quarter. It rises about 9:25 PM and is up the rest of the night.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night (sets about 2:30 AM). Jupiter rises about 11:00 PM and Mars about 11:30 PM, both brilliant before dawn. Venus is a pre-dawn object only (it rises about 4:00 AM Sunday). Mercury is not an evening target tonight.</p>
    <p><b>Notable — the Leonids wind down:</b> the Leonid meteors fade after their Nov 17–18 peak — a few fast streaks still possible in the dark hours before moonrise, though the bright Moon will wash out all but the brightest once it is up. The Taurids&#8217; slow, bright fireballs remain possible on any clear stretch.</p>
    <p><b>Viewing note (honest):</b> tonight is <b>partly cloudy, low near 50</b> — a fair night, and the best of the weekend, with Sunday turning wet. Saturn is high from dark, and the sky stays moonless until the gibbous Moon clears the ridge about 9:25 PM, so the early-evening window is the dark one. Dress warm; the ridge cools fast after sunset.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · International Meteor Organization / EarthSky / NASA (Leonids) · NWS Sacramento (conditions) · Checked Nov 28, 2026 · Staged in sky/2026-11-28.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:00 AM · Sunset 4:42 PM — a 9-hour-42-minute day, and shrinking.</p>
    <p>Moon: waning gibbous — about 73% lit, shrinking toward last quarter. It rises about 9:25 PM and is up the rest of the night.</p>
    <p>📅 Small Business Saturday in the foothills. Today, Sat Nov 28, the foothills run on PST (standard time) until March. Amador County schools are back Monday after the holiday break. Ahead on the civic clock: Giving Tuesday on Tue Dec 1, with the Fiddletown Community Center&#8217;s porch donations at 1:30 PM, and the Center&#8217;s Annual Meeting Thu Dec 3 at 5:30 PM.</p>
    <p>Day 332 of 2026 · 33 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/gb/artist/bill-evans-trio/151188147">Bill Evans Trio</a> — <a href="https://music.apple.com/no/album/moon-beams/778298897"><i>Moon Beams</i></a> (1962)</b></p>
    <p>Back to home base for a Saturday — Evans&#8217; first trio record after Scott LaFaro&#8217;s death, an all-ballad set with Chuck Israels and Paul Motian: &#8220;Polka Dots and Moonbeams,&#8221; &#8220;I Fall in Love Too Easily&#8221; and &#8220;Very Early.&#8221; Melody first, played close and quiet; the Quests will put every touch in the room.</p>
    <p class="meta">Music Buddy's pick for Saturday, November 28, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    <p class="meta" style="margin-top:8px">Every pick so far stands in <a href="album-archive.html">The Album of the Day Archive</a>.</p>
  '''
html=replace_block(html,"album-of-the-day",album)

# Sierra Passes — intro + every row refreshed from this morning's reads
html=sub(r'<p>The desk re-checked the home crossing this evening.*?</p>','<p>The desk re-checked the crossings this morning — <b>SR-88 carries no chain control</b> and no restriction of any kind: Caltrans&#8217; 6:08 AM web report lists no restrictions on SR-88, and the CHP CAD board (updated 6:09 AM today) holds one incident, down in Stockton — none on SR-88 (see the Safety Wire). The whole table was refreshed from this morning&#8217;s Caltrans reads and Nevada 511: the winter closures hold on SR-4, SR-108, SR-120, and Monitor Pass; every other crossing reads open; and the Nevada-side passes are marked Check before you go where NDOT posts no current condition report. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
rows={
"Morgan Summit":"<b>Open</b> — no restrictions at the pass; one-way controlled traffic on SR-36&#8217;s coast stretch near US 101 (slide removal)",
"Fredonyer Pass":"<b>Open</b> — no restrictions reported on SR-44",
"Beckwourth Pass":"<b>Open</b> — no restrictions reported on SR-70",
"Yuba Pass":"<b>Open</b> — no restrictions reported on SR-49",
"Little Truckee Summit":"<b>Open</b> — no restrictions reported on SR-89 north of Truckee",
"Donner Summit":"<b>Open</b> — no chain control on I-80; westbound trucks stop at the Nyack brake check",
"Donner Pass":"<b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18)",
"Mount Rose Summit":"<b>Check before you go</b> — NDOT lists no current condition report for SR-431 this morning (segments last updated Nov 3–21); no chain control or closure posted",
"Brockway Summit":"<b>Open</b> — no restrictions reported on SR-267",
"Spooner Summit":"<b>Check before you go</b> — no fresh NDOT read for the Nevada side this morning; Caltrans lists no restrictions on US-50",
"Daggett Pass":"<b>Check before you go</b> — NDOT lists no current condition report for SR-207 this morning (last updated Nov 20); no chain control or closure posted",
"Echo Summit":"<b>Open</b> — no restrictions reported on US-50",
"Luther Pass":"<b>Open</b> — no restrictions reported on SR-89",
"Carson Pass":"<b>Open</b> — no chain control reported on SR-88 (CHP CAD + Caltrans, 6:08 AM today); no closure listed",
"Monitor Pass":"<b>Closed</b> — for the winter, US 395 to SR-4 (Caltrans)",
"Ebbetts Pass":"<b>Closed</b> — for the winter, Mt. Reba turnoff to SR-89 (Caltrans)",
"Pacific Grade Summit":"<b>Closed</b> — for the winter, same SR-4 closure",
"Devil&#8217;s Gate Pass":"<b>Closed</b> — for the winter, east of Strawberry toward US 395 (Caltrans)",
"Sonora Pass":"<b>Closed</b> — for the winter, same SR-108 closure; chain control on the open lower stretch, 5 mi west of Long Barn to 6 mi east of Strawberry",
"Conway Summit":"<b>Open</b> — no restrictions reported on US-395",
"Tioga Pass":"<b>Closed</b> — closed for the season (Yosemite / Caltrans)",
}
for name,status in rows.items():
    pat=r'(<tr><td><b>'+re.escape(name)+r'</b>.*?<td>)(.*?)(</td></tr>)'
    html=sub(pat, r'\g<1>'+status.replace('\\','\\\\')+r'\g<3>', html, flags=re.S, label=f"pass row {name}")

# Car Shows — today is Saturday Nov 28
html=sub(r'<div class="item"><p><b>Today, Fri Nov 27 — Black Friday, a quiet Friday on the circuit\.</b>.*?</div>','<div class="item"><p><b>Today, Sat Nov 28 — a standing-meet Saturday.</b> <b>Cars &amp; Coffee Folsom / El Dorado Hills</b> runs 7:00–9:30 AM at the <b>Palladio in Folsom</b> (a 4th Saturday), and <b>Placerville Cars &amp; Coffee</b> fills Hangtown Village Square on Saturday morning. No Amador meet today — Amador Cars &amp; Coffee is a 1st &amp; 3rd Saturday meet, next <b>Sat Dec 5</b> — and no judged shows; the season has wound down.</p></div>',html,flags=re.S,label="car shows today")
html=sub(r'So next Saturday, Nov 28 — a 4th Saturday — it&#8217;s the Palladio in Folsom\.','So today, Sat Nov 28 — a 4th Saturday — it&#8217;s the Palladio in Folsom.',html,label="car shows folsom wording")

# Tasting Room — retire the spent Iron Hub Black Friday item; Fraser signup deadline has passed
html=sub(r' <div class="item"><p><b>Iron Hub Winery — Black Friday at the winery, Fri Nov 27\.</b>.*?</div>','',html,flags=re.S,label="tasting iron hub retire")
html=sub(r' <b>Sign up by Fri Nov 27</b> on the winery&#8217;s site\.',' Sign up on the winery&#8217;s site.',html,label="fraser signup")

# Editor's Desk — retire "Why This Paper Is Free" (four-day clock, ran Tue Nov 24);
# the Stats for Nerds line retires WITH the piece; the Struck Cookie block MOVES to the colophon (standing).
s,e=block_span(html,"editors-desk")
seg=html[s:e]
i=seg.find('<div class="item">\n      <h3>Why This Paper Is Free</h3>')
if i<0: i=seg.find('<h3>Why This Paper Is Free</h3>'); i=seg.rfind('<div class="item">',0,i)
j=seg.find('</div>', seg.find('no-cookies', i))
# close of no-cookies div, then close of the item div
k=seg.find('</div>', j+6)
item_html=seg[i:k+6]
assert 'Why This Paper Is Free' in item_html and 'no-cookies' in item_html, "why-free item span wrong"
cookie_start=item_html.find('<div class="no-cookies"')
cookie_html=item_html[cookie_start:]
note='<div class="item">\n      <p><b>Retired Sat Nov 28:</b> &#8220;Why This Paper Is Free&#8221; (Tue Nov 24) has left the front page under the four-day clock. It stands permanently on its own page — <a href="why-free.html">Why This Paper Is Free</a> — and in the edition archives, exactly as it ran. The paper&#8217;s no-cookies mark moves to the colophon at the foot of this page, where it stands from today.</p>\n    </div>'
seg=seg[:i]+note+seg[k+6:]
html=html[:s]+seg+html[e:]
# Colophon — set the cookie block after the Readers paragraph
anchor='<p style="margin-top:8px"><b>Our sister paper:</b>'
assert anchor in html
cookie_block='  <div class="no-cookies" style="text-align:center;margin-top:12px;border-top:1px solid var(--border, #d8cfb8);padding-top:12px">\n'+cookie_html.split('\n',1)[1] if '\n' in cookie_html else cookie_html
# cookie_html currently begins with the opening div tag; rebuild cleanly:
cookie_block=('<div class="no-cookies" style="text-align:center;margin-top:14px;border-top:1px solid var(--border, #d8cfb8);padding-top:12px">\n'
'      <img src="media/struck-cookie-mark.png" alt="A chocolate-chip cookie struck through in editor&#8217;s red" width="92" height="92" style="width:92px;height:92px">\n'
'      <p style="margin:8px 0 0;font-size:17px"><b>This paper sets no cookies.</b></p>\n'
'      <p style="margin:2px 0 0"><i>Struck through by the editor — permanently.</i></p>\n'
'      <p class="meta" style="margin-top:6px">Your browser may keep its own local notes on your device. The paper keeps none.</p>\n'
'    </div>\n  ')
html=html.replace(anchor, cookie_block+anchor, 1)

html=sub(r'<p><b>Today’s joke:</b> What do you call a Black Friday sale at a winery\? …A grape deal\.</p>','<p><b>Today’s joke:</b> Why did the scarecrow win an award? …Because he was outstanding in his field.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What has many teeth but cannot bite\? — Answer: A comb\.</b></p>','<p><b>Yesterday&#8217;s riddle: What gets wetter the more it dries? — Answer: A towel.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What gets wetter the more it dries\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What has a face and two hands but no arms or legs?</p>',html,label="riddle today")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
