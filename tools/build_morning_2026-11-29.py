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

html=sub(r'<meta name="fg-edition" content="2026-11-28-evening">','<meta name="fg-edition" content="2026-11-29-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Sunday, November 29, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
# Masthead fx — Christmas window (Nov 28–Dec 26): N = 3*2 + 0 = 6; 6 mod 5 = 1 -> fx-twinkle
html=sub(r'<header class="masthead fx-[a-z]+">','<header class="masthead fx-twinkle">',html,label="masthead fx")
# Watermark: the mast-wm CSS already carries the daytime close-up (Morning) — verified in the source; no swap needed.
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌧 Storm Sunday in the foothills: partly sunny, high 63°, showers &amp; thunderstorms from the afternoon (90%); tonight rain, low 50° (98%); roads clear — no restrictions on SR-49, SR-88, SR-124 or SR-104; one no-injury collision in Drytown on the CHP board; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Storm Sunday in the foothills — a wet, thundery turn after the season&#8217;s fullest day: rain from the afternoon, a quiet eight-event Sunday, and the lights of Jackson lit through December <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> A storm Sunday in the foothills. At the morning checks, <b>no National Weather Service alert is in effect</b> for the Fiddletown point — but the day turns: <b>partly sunny this morning, high near 63, then showers and thunderstorms from the afternoon (chance of precipitation 90%)</b>, and <b>tonight rain, low near 50, at 98%</b>, with patchy fog mixed in. Rain likely continues Monday. <b>Caltrans&#8217; morning reports list no restrictions on SR-49, SR-88, SR-124, or SR-104</b> — no closures and <b>no chain control</b>. The <b>CHP Stockton board, read at 6:02 AM, holds two incidents</b>: a <b>no-injury collision at New Chicago Rd / Spanish St in Drytown</b> (reported 3:35 AM) and a minor-injury collision in Stockton — and last night&#8217;s SR-49 / SR-26 collision is off the board (see the Safety Wire). The day&#8217;s events, built only from the events database, run to <b>eight in-beat events spanning today</b>: the <b>49er RV Village Christmas Market&#8217;s second day</b> in Plymouth at 10:00 AM, the last day of the Black Friday weekend wine sales at <b>Avio</b> and <b>Terre Rouge &amp; Easton</b>, two 2:00 PM stages — <b>Tiny Tim&#8217;s Christmas Carol</b> in Jackson and the <b>Farce Day of Christmas matinee</b> in Volcano — the <b>Shire Punks at Feist Wines</b> in Drytown at 4:00 PM, and Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b>, lit through Dec 31. Morning is the dry window — the afternoon belongs to the storm. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;The wild geese do not intend to cast their reflection; the water has no mind to receive their image.&#8221;</p>
      <p>For a storm Sunday, in plain words: the rain is not aimed at anyone&#8217;s plans, and the foothills are not keeping score. The market runs its morning, the stages light at two, and the weather simply does what weather does — no intent, no grudge, nothing personal.</p>
      <p class="meta">— Zenrin Kushū · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Weather — no alert in effect this morning; today&#8217;s storm is the weekend&#8217;s weather event, arriving this afternoon.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> partly sunny, high near 63, with temperatures falling to around 58 in the afternoon — a chance of rain early afternoon, then <b>showers and thunderstorms, chance of precipitation 90%</b>, on a south-southeast wind of 2 to 10 mph. <b>Tonight:</b> showers and thunderstorms before 9 PM, then rain and patchy fog — <b>chance of precipitation 98%</b>, low near 50, south wind 5 to 13 mph. Rain likely continues Monday (70%) before the week dries out Tuesday. The morning is the dry window: outdoor errands early, loose decorations secured before the afternoon turn.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 6:00 AM PT, Nov 29</p></div>
    <div class="item"><p><b>Roads — clear on every route the paper checks, on storm-Sunday morning.</b> Caltrans&#8217; morning reports list <b>no traffic restrictions</b> on <b>SR-49, SR-88, SR-124, or SR-104</b> — no closures, no one-way control, and <b>no chain control</b> anywhere on the four. Wet pavement from the afternoon on is the day&#8217;s road story; nothing is posted against any route at press time.</p><p class="meta">Source: Caltrans road reports for SR-49, SR-88, SR-124 &amp; SR-104, checked 6:02 AM PT, Nov 29</p></div>
    <div class="item"><p><b>CHP board — two incidents at the morning read; one is in the beat, in Drytown.</b> The Stockton center&#8217;s board, updated <b>6:02 AM</b>, holds <b>two incidents</b>. In the beat: a <b>no-injury traffic collision at <a href="https://maps.apple.com/?ll=38.44067,-120.8546&amp;q=New%20Chicago%20Rd%20%2F%20Spanish%20St">New Chicago Rd / Spanish St</a></b> in Drytown (Incident 0044, reported 3:35 AM, Amador area — the board&#8217;s location note reads &#8220;Spanish at Main St // Drytown&#8221;). The other is a <b>minor-injury collision at 118 N Oro Ave in Stockton</b> (Incident 0056, reported 5:37 AM), well west of the beat. And a clearance to note: <b>last night&#8217;s two-vehicle collision at SR-49 / SR-26 is no longer on the board</b> this morning.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:02 AM PT, Nov 29</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the main column).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:02 AM PT, Nov 29</p></div>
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
      f'<p class="meta" style="margin-top:5px">Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Nov 29 · Host: {host}</p></div></article>')

today_intro='<p><b>A quiet, wet Sunday — eight in-beat events, and the morning is the dry part.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>eight in-beat events span today</b>, listed below as cards, verified against the feed this morning, in date order with the day&#8217;s timed events first. Plymouth&#8217;s <b>49er RV Village Christmas Market</b> runs its second day from 10:00 AM; the Black Friday weekend wine sales close at <b>Avio</b> and <b>Terre Rouge &amp; Easton</b>; at 2:00 PM two stages light — <b>Tiny Tim&#8217;s Christmas Carol</b> in Jackson and the <b>Farce Day of Christmas Sunday matinee</b> in Volcano — and Drytown hears the <b>Shire Punks at Feist Wines</b> at 4:00 PM. After dark, Jackson stays lit: the <b>Tunnel of Lights</b> and the <b>Great Christmas Light Show</b> run through Dec 31. Out of the beat but worth a line: the driving club DWA! — a standing source — holds its <b>Morning Motors</b> gathering in Santa Cruz at 8:00 AM (see The Week Ahead). Showers and thunderstorms arrive from the afternoon — go early, and drive home wet.</p>\n'
cards=today_intro
order=["49er-rv-village-christmas-market-2026",
"black-friday-wine-sale-avio-vineyards-2026",
"on-the-farce-day-of-christmas-2026-11-29-matinee",
"tiny-tims-christmas-carol-2026-11-29",
"shire-punks-feist-wines-2026-11-29",
"terre-rouge-easton-black-friday-weekend-2026",
"tunnel-of-lights-jackson-2026",
"great-christmas-light-show-jackson-2026"]
for s in order: cards+="\n"+card(s)
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Mon Nov 30 — a quiet Monday:</b> no events in the beat stand in the events database for Monday — the calendar itself takes a breath between the holiday weekend and Giving Tuesday. Rain likely, on the forecast.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 29</p></div>
    <div class="item"><p><b>Tue Dec 1 — Giving Tuesday in Fiddletown:</b> <b>Coffee &amp; Conversations</b>, Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Giving Tuesday Porch Donations</b> with hot cocoa on the Fiddletown Community Center porch, 1:30 PM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · <b>FNRW at Amador Giving Tuesday</b>, Catherine Drexel Hall, Martell, 4:00 PM. The Center&#8217;s own Giving Tuesday item runs in its section below.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 29</p></div>
    <div class="item"><p><b>Wed Dec 2:</b> <b>Amador All Stars</b> at Feist Wines, Drytown.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 29</p></div>
    <div class="item"><p><b>Thu Dec 3:</b> the <b>Fiddletown Community Center&#8217;s Annual Meeting</b>, 5:30 PM (see the Center&#8217;s own section below), and the <b>Amador City Holiday Market</b> opens (Dec 3–6).</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 29</p></div>
    <div class="item"><p><b>Fri Dec 4:</b> <b>Ione Hometown Christmas</b>, downtown Ione, 5:00 PM · <b>Sutter Creek Christmas Open House</b>, downtown Sutter Creek, 6:00 PM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 29</p></div>
    <div class="item"><p><b>Sat Dec 5:</b> <b>Amador Cars &amp; Coffee</b>, Raley&#8217;s, Jackson, 8:00 AM · <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Plymouth Christmas Market</b>, Main Street, Plymouth, 11:00 AM · <b>Start on Steiner Holiday Open House</b> opens, Plymouth, 11:00 AM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>Sutter Creek Las Posadas Candlelight Walk</b>, 6:00 PM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>Summer Night City — ABBA Tribute</b>, Jackson Rancheria, 7:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 29</p></div>
    <div class="item"><p><b>Sun Dec 6:</b> <b>Volcano Farmers Market</b>, Main Street, Volcano, 9:00 AM · <b>Start on Steiner Holiday Open House</b> second day, Plymouth, 11:00 AM · <b>Game Day!</b> at the Fiddletown Community Center, 3:00 PM (see the Center&#8217;s own section below).</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Nov 29</p></div>
  '''
html=replace_block(html,"week-events",week)

# Community Center — the Rousers night has run; next at the hall: Annual Meeting + Game Day (from the DB)
html=sub(r'<p style="margin-bottom:8px">Tonight at the hall — it came in on a flyer from the Center, via Nan:</p>','<p style="margin-bottom:8px">Next at the hall — from the events database, the Center&#8217;s own listings:</p>',html,label="fcc intro")
rousers_pat=r'<article class="ev"><div class="ev-time">Sat Nov 28<br>.*?</article>'
fcc_cards=('<article class="ev"><div class="ev-time">Thu Dec 3<br><span>5:30 PM</span></div><div class="ev-body"><h3>FCC Annual Meeting — Fiddletown Community Center</h3>'
 '<p class="ev-venue">📍 <a href="https://maps.apple.com/?q=Fiddletown%20Community%20Center%2C%20Fiddletown%2C%20CA">Fiddletown Community Center, Fiddletown</a></p>'
 '<p>The Center&#8217;s annual membership meeting: election of officers for 2027 (President and one Director). The regular board meeting runs at 4:30 PM, followed by the annual membership meeting.</p>'
 '<p class="meta" style="margin-top:5px">Source: <a href="https://events.fiddletowngazette.com/?event=fcc-annual-meeting-2026#/event/fcc-annual-meeting-2026">events database</a> published feed · Checked Nov 29 · Host: Fiddletown Community Center</p></div></article>\n'
 '<article class="ev"><div class="ev-time">Sun Dec 6<br><span>3:00 PM</span></div><div class="ev-body"><h3>Game Day!</h3>'
 '<p class="ev-venue">📍 <a href="https://maps.apple.com/?q=Fiddletown%20Community%20Center%2C%20Fiddletown%2C%20CA">Fiddletown Community Center Hall</a></p>'
 '<p>An all-ages game afternoon at the Fiddletown Community Center: cards, corn hole, Mexican Train, ping pong, darts, Mah Jong, and more.</p>'
 '<p class="meta" style="margin-top:5px">Source: <a href="https://events.fiddletowngazette.com/?event=game-day-fiddletown-community-center-2026#/event/game-day-fiddletown-community-center-2026">events database</a> published feed · Checked Nov 29 · Host: Fiddletown Community Center</p></div></article>')
html=sub(rousers_pat,fcc_cards,html,flags=re.S,label="fcc cards")

# Car Shows — Sunday: no meets today; next Amador meet Sat Dec 5
html=sub(r'<div class="item"><p><b>Today, Sat Nov 28 — a standing-meet Saturday\.</b>.*?</div>','<div class="item"><p><b>Today, Sun Nov 29 — a quiet Sunday on the circuit.</b> The standing meets are Saturday affairs, so no meet runs today — and the day&#8217;s one car gathering in the database, DWA!&#8217;s <b>Morning Motors</b> (8:00 AM), is away in Santa Cruz, out of this section&#8217;s range. Next up: <b>Amador Cars &amp; Coffee, Sat Dec 5</b> at Raley&#8217;s in Jackson, and the Folsom / El Dorado Hills meet the same morning. No judged shows; the season has wound down.</p></div>',html,flags=re.S,label="car shows today")
html=sub(r'Next meets: <b>Sat Dec 5</b> and Sat Dec 19 \(no meet Sat Nov 28 — it is a 4th Saturday\), straight off the group&#8217;s own flyer\.','Next meets: <b>Sat Dec 5</b> and Sat Dec 19, straight off the group&#8217;s own flyer.',html,label="car shows amador next")

christmas='''
    <p class="meta" style="margin-bottom:6px">THE SEASON BEYOND THE FOOTHILLS · THE OLD GOLD RUSH TOWNS, ONE LINE EACH · FROM THE GAZETTE&#8217;S EVENTS DATABASE</p>
    <p>The foothills&#8217; own celebrations stay in Today in the Foothills, above. This is the wider ring — how the Gold Rush towns down the Mother Lode and over the ridge are doing Christmas this year.</p>
    <p style="margin-top:6px"><b>Wed Nov 25 – Sun Dec 20</b> · <a href="http://www.visittuolumne.com/eventdetail/2170/christmas-town-sonora-list-of-events-and-activities"><b>Christmas Town Sonora</b></a> — downtown Sonora turns out for the season: Christmas Tree Lane, Santa&#8217;s Village in Courthouse Park, and the lighting of the Red Church.</p>
    <p style="margin-top:6px"><b>Fri Nov 27 – Sun Nov 29</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Country Christmas Faire</b></a> — the Nevada County Fairgrounds, Grass Valley — the season&#8217;s big craft faire; today is its last day.</p>
    <p style="margin-top:6px"><b>Sun Nov 29</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Nevada City Winter Craft Fair</b></a> — Miners Foundry, Nevada City, 10:00 AM–5:00 PM: the 15th annual, 70+ local makers.</p>
    <p style="margin-top:6px"><b>Fridays through Dec 18</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Grass Valley Cornish Christmas</b></a> — the 58th annual, on Mill &amp; Main Streets, Grass Valley, 6:00–9:00 PM every Friday.</p>
    <p style="margin-top:6px"><b>Fri Dec 4</b> · <a href="https://www.visittuolumne.com/events"><b>Twain Harte Winter Wonderland Parade</b></a> — downtown Twain Harte: tree lighting and sing-along 5:30 PM, parade at 6:00 PM.</p>
    <p style="margin-top:6px"><b>Fri Dec 4</b> · <a href="https://www.cabinunderthetrees.com/notes-from-the-pines-winter-cabin-bear-valley-christmas"><b>Murphys Christmas Open House</b></a> — downtown Murphys closes its streets for the evening, 5:00–8:00 PM, free.</p>
    <p style="margin-top:6px"><b>Fri–Sat Dec 4–5</b> · <a href="https://www.visittuolumne.com/events"><b>Columbia Lamplight Tours</b></a> — an 1850s Christmas by lamplight at Columbia State Historic Park.</p>
    <p style="margin-top:6px"><b>Sat Dec 5</b> · <a href="https://www.visitplacer.com/events/?start_date=&amp;end_date=&amp;cost=free"><b>Auburn Festival of Lights Parade</b></a> — downtown Auburn&#8217;s evening lights parade.</p>
    <p style="margin-top:6px"><b>Sat–Sun Dec 5–6</b> · <a href="https://www.visittuolumne.com/events"><b>Georgetown Christmas Market</b></a> — downtown Georgetown&#8217;s market.</p>
    <p style="margin-top:6px"><b>Sun Dec 6</b> · <a href="https://eldoradobuzz.com/p/christmas-events-el-dorado-county-2026"><b>Hangtown Christmas Parade</b></a> — Broadway &amp; Main St, Placerville.</p>
    <p style="margin-top:6px"><b>Dec 6, 9, 13, 16 &amp; 20</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Nevada City Victorian Christmas</b></a> — downtown Nevada City (Broad &amp; Commercial Streets) — five dates across the season.</p>
    <p style="margin-top:6px"><b>Sat Dec 12</b> · <a href="https://eldoradobuzz.com/p/christmas-events-el-dorado-county-2026"><b>Christmas in Coloma</b></a> — Christmas where gold was found: Marshall Gold Discovery State Historic Park, 10:00 AM–4:00 PM.</p>
    <p class="meta" style="margin-top:8px">The full season, town by town, lives in the <a href="https://events.fiddletowngazette.com/">Gold Country events database →</a></p>
  '''
html=replace_block(html,"gold-country-christmas",christmas,tag="section")

history='''
    <div class="hist-hl"><p>⭐ <b>From California — 1972: Pong starts an industry in Sunnyvale.</b> The desk dug the Gold Rush-era record first, as it does every morning: Mason&#8217;s <i>History of Amador County</i> annals hold no verified entry for November 29, and the box says so plainly rather than stretch a date. The day&#8217;s golden find is a California one: on <b>Nov 29, 1972</b>, <b>Atari of Sunnyvale</b> releases <b>Pong</b> — a two-paddle electronic tennis game, first placed in a Sunnyvale tavern, where it proves so popular the coin box jams with quarters. It is the first commercially successful video game, and the home-video-game industry — now worth hundreds of billions — starts on this date, an hour and a half from these hills.</p></div>
    <p><b>1864 — The Sand Creek Massacre (Nov 29)</b> — Colorado volunteers under Col. John Chivington attack a peaceful camp of Southern Cheyenne and Arapaho people at Sand Creek, Colorado, killing well over a hundred — most of them women, children, and elders. Congress&#8217;s own investigations later condemn it. The desk tells it straight: it is one of the darkest days in the West&#8217;s record.</p>
    <p><b>1929 — Byrd flies over the South Pole (Nov 29)</b> — Richard E. Byrd and three companions make the first flight over the South Pole, eighteen hours and forty-one minutes out and back from their base on the Ross Ice Shelf.</p>
    <p><b>1942 — Coffee rationing begins (Nov 29)</b> — coffee joins the wartime ration list in the United States, as military and civilian demand outruns the supply — a small, daily sacrifice on every kitchen table in the foothills, too.</p>
    <p><b>1947 — The UN votes to partition Palestine (Nov 29)</b> — the United Nations General Assembly adopts Resolution 181, voting to partition Palestine and create an independent Jewish state, over strong Arab opposition.</p>
    <p><b>1963 — The Warren Commission is formed (Nov 29)</b> — a week after Dallas, President Lyndon B. Johnson appoints a special commission under Chief Justice Earl Warren to investigate the assassination of President John F. Kennedy.</p>
    <p class="meta" style="margin-top:8px">Sources: HISTORY (history.com, November 29) · Good News Network, &#8220;Good News in History, November 29&#8221; · on-this-day timelines (Sand Creek · Byrd · coffee rationing · UN partition · Warren Commission · Pong) · Mason, <i>History of Amador County, California</i> (Thompson &amp; West, 1881), chronological annals — searched for a Nov 29 in-beat entry; none verified · Checked Nov 29, 2026 · Staged in history/2026-11-29.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Nov 28</h2>','<h2>📜 This Day in History — Nov 29</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 14 · Sun Nov 29, 2026</p>
    <h3 style="margin:4px 0 6px">Truckee Trail - Forks Right &amp; Left — Other organization marker, Chicago Park</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;[From Greenhorn Creek] we past [sic] up a steep ascent (doubled teamed) &amp; came to the forks of the road. The right goes by the way of Yuba &amp; left straight on by Johnsons [Ranch] We taken [sic] the left.&#8221; — Augustus Ripley Burbank, Sep 19, 1849. Trails West Inc. marker T-60.</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=39.15015,-120.966933&amp;q=Truckee%20Trail%20-%20Forks%20Right%20%26%20Left">Intersection of Colfax Highway (California Route 174) and Lower Colfax Road, near Chicago Park</a> — on the left when traveling north on Colfax Highway.</p>
    <p>An emigrant&#8217;s diary, set in metal at the fork where he wrote it. In September 1849, Augustus Ripley Burbank&#8217;s wagon party doubled its teams for the steep pull up from Greenhorn Creek and came to a parting of the road — right toward the Yuba country, left straight on toward Johnson&#8217;s Ranch, on the way to Sutter&#8217;s Fort. They took the left. Trails West&#8217;s marker T-60 keeps his words — spelling and all, <i>sic</i> and all — at the junction itself, and the plaque tells the whole story there is: no larger documented account attaches to this fork, so the feature runs plaque-only today. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/truckee-trail-forks-right-and-left.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=149130">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-11-29.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn about 52 degrees up in the south at 8 PM, the waning gibbous Moon rising about 10:38 PM, Jupiter and Mars rising late evening, Venus before dawn"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — about 52° up in the south at 8 PM, up all evening. The waning gibbous Moon rises about 10:38 PM in the east and climbs all night. Pegasus rides high overhead, and Cassiopeia climbs in the northeast.</p>
    <p>🌖 <b>Moon:</b> waning gibbous — about 62% lit, shrinking toward last quarter. It rises about 10:38 PM and is up the rest of the night.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night (sets about 2:04 AM). Jupiter rises about 10:36 PM and Mars about 10:58 PM, both brilliant before dawn. Venus is a pre-dawn object only (it rises about 3:39 AM Monday). Mercury is not an evening target tonight.</p>
    <p><b>Notable — the Leonids wind down:</b> the Leonid meteors fade after their Nov 17–18 peak, and the Taurids&#8217; slow, bright fireballs remain possible on any clear stretch — neither is on offer tonight, under the storm.</p>
    <p><b>Viewing note (honest):</b> tonight brings <b>showers and thunderstorms, then rain — chance of precipitation 98%, low near 50</b>. The sky is covered; there is no viewing to sell tonight. The chart above shows where everything would be, for the next clear night — the planets keep their appointments even when the clouds keep theirs.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · International Meteor Organization / EarthSky / NASA (Leonids) · NWS Sacramento (conditions) · Checked Nov 29, 2026 · Staged in sky/2026-11-29.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:01 AM · Sunset 4:41 PM — a 9-hour-40-minute day, and shrinking.</p>
    <p>Moon: waning gibbous — about 62% lit, shrinking toward last quarter. It rises about 10:38 PM and is up the rest of the night.</p>
    <p>📅 A storm Sunday in the foothills. Today, Sun Nov 29, the foothills run on PST (standard time) until March. Amador County schools are back Monday after the holiday break. Ahead on the civic clock: Giving Tuesday on Tue Dec 1, with the Fiddletown Community Center&#8217;s porch donations at 1:30 PM, and the Center&#8217;s Annual Meeting Thu Dec 3 at 5:30 PM.</p>
    <p>Day 333 of 2026 · 32 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/stick-figure/156507231">Stick Figure</a> — <a href="https://music.apple.com/us/album/world-on-fire/1474970495"><i>World on Fire</i></a> (2019)</b></p>
    <p>A Sunday record from Dave&#8217;s reggae-dub shelf — Scott Woodruff&#8217;s one-man Stick Figure, deep and melodic, with Slightly Stoopid on the title track, &#8220;Shine,&#8221; &#8220;Angels Above Me&#8221; and Citizen Cope on &#8220;Summertime.&#8221; Easy melody up top and a proper dub bottom end underneath; the Martin Logan sub will earn its keep.</p>
    <p class="meta">Music Buddy's pick for Sunday, November 29, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    <p class="meta" style="margin-top:8px">Every pick so far stands in <a href="album-archive.html">The Album of the Day Archive</a>.</p>
  '''
html=replace_block(html,"album-of-the-day",album)

# Sierra Passes intro — SR-88 re-checked this morning; rows carried from yesterday's full refresh (no row edits)
html=sub(r'<p>The desk re-checked the crossings this evening.*?</p>','<p>The desk re-checked the home crossing this morning — <b>SR-88 carries no chain control</b> and no restriction of any kind: Caltrans&#8217; morning web report lists no restrictions on SR-88, and the CHP CAD board (updated 6:02 AM today) holds two incidents — the Drytown collision and one in Stockton — none on SR-88 (see the Safety Wire). The rest of the table stands as refreshed from yesterday&#8217;s Caltrans reads and Nevada 511: the winter closures hold on SR-4, SR-108, SR-120, and Monitor Pass; every other crossing reads open; and the Nevada-side passes are marked Check before you go where NDOT posts no current condition report. Today&#8217;s storm is a foothill rain event at press time — no chain control is posted anywhere; drivers heading over the crest today should re-check before they go. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")

# Community Wire — retire the Jackson Christmas Delights item (its dates, Nov 27–28, have run)
html=sub(r'<div class="item"><p><b>Jackson dates to circle: Christmas Delights, Nov 27–28\.</b>.*?</div>','',html,flags=re.S,label="wire retire christmas delights")
# Around Town — the Duke item's Christmas Delights framing is now past
html=sub(r'The hotel stands center-frame for Christmas Delights, Nov 27–28 — the Tunnel of Lights at the foot bridge beside it is in Further Out\.','The hotel stood center-frame for Christmas Delights, Nov 27–28 — the Tunnel of Lights at the foot bridge beside it runs in Today in the Foothills.',html,label="duke past tense")

# Joke + riddle rotation (riddle ANSWER never printed the day it is asked)
html=sub(r'<p><b>Today’s joke:</b> Why did the scarecrow win an award\? …Because he was outstanding in his field\.</p>','<p><b>Today’s joke:</b> Why don&#8217;t scientists trust atoms? …Because they make up everything.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What gets wetter the more it dries\? — Answer: A towel\.</b></p>','<p><b>Yesterday&#8217;s riddle: What has a face and two hands but no arms or legs? — Answer: A clock.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What has a face and two hands but no arms or legs\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What has many keys but can&#8217;t open a single lock?</p>',html,label="riddle today")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
