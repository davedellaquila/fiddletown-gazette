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

html=sub(r'<meta name="fg-edition" content="2026-12-12-evening">','<meta name="fg-edition" content="2026-12-13-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Sunday, December 13, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ☀️ Sunny today, high near 50°; clear tonight, low near 37° — Geminid peak tonight; SR-88 over Carson Pass OPEN, no restrictions; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> A clear, sunny Sunday in the foothills — nine cards from the events database, and tonight the Geminids peak under a clear sky <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The foothills get the clear day the forecast promised. The National Weather Service calls for <b>sunny, high near 50</b> today and <b>clear tonight, low near 37</b>, on the way to a sunnier, warmer Monday near 55. <b>No NWS alert is in effect</b> for the Fiddletown point. The CHP Stockton board at the morning read (6:01 AM) holds <b>two incidents, neither in the beat</b> — collisions on I-5 in Stockton and I-205 in Tracy — and Caltrans&#8217; 6:01 AM reports carry <b>no restrictions on SR-88 over Carson Pass</b> and <b>no chain control on any open crossing</b>; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, below its winter closure. In the beat, <b>SR-49, SR-124, SR-104, SR-26 and SR-16 carry no restrictions</b>, and I-80 runs open at Donner Summit this morning (the standing westbound truck brake check west of Nyack remains). The day runs from the <b>Amador Rail Explorers</b> at eight in Ione, through winery open houses in Drytown and Amador City at eleven, the <b>Scott Harvey Holiday Mart</b> and <b>Plein Air Holiday Lunch</b> in Plymouth, to <b>Tiny Tim</b> and the <b>Farce</b> matinee at two and the <b>Amador Choraliers</b> at three — and tonight, after the crescent Moon sets at 9:01 PM, the <b>Geminid meteor shower peaks</b> under a clear sky. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;Knock on the sky and listen to the sound.&#8221;</p>
      <p>A saying for a Geminid night. The sky over Fiddletown tonight is not a backdrop — it answers back, in meteors, if you go out and knock: stand in the dark after the Moon sets, look up, and listen to what a clear December night sounds like.</p>
      <p class="meta">— Zen proverb · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Roads — SR-88 over Carson Pass stands open with no restrictions, and no open crossing carries chain control.</b> Caltrans&#8217; morning reports (6:01 AM) read <b>SR-88 with no traffic restrictions reported</b>. <b>I-80</b> over Donner Summit runs open this morning — no closure at the summit; all westbound trucks are still required to stop at the brake-check area 0.5 mi west of Nyack, and dense-fog advisories stand far west (Cordelia to the Solano/Sacramento county line, and across the Sacramento/Yolo stretch). <b>US-50</b> over Echo Summit stands open with no restrictions, as do SR-89 over Luther Pass, SR-267, SR-70, SR-36 and SR-44. <b>The winter closures hold</b> on SR-4, SR-108, SR-120 and Monitor Pass, and SR-4&#8217;s open lower stretch (Cottage Springs to the Mt Reba Turnoff) still requires chains on all vehicles except four-wheel-drive with snow tires — the crest&#8217;s only chain requirement. In the beat, <b>SR-49, SR-124, SR-104, SR-26 and SR-16 carry no restrictions</b>. The full 21-crossing table stands below.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 6:01 AM PT, Dec 13 · CHP CAD Traffic — Stockton center, read 6:01 AM PT, Dec 13</p></div>
    <div class="item"><p><b>Weather — no alert in effect; sunny today, high near 50; clear tonight, low near 37.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> sunny, high near 50, temperatures falling to around 45 in the afternoon. <b>Tonight:</b> clear, low near 37. <b>Monday:</b> sunny, high near 55. A clear, dry week stands ahead in the forecast.</p><p class="meta">Source: National Weather Service Sacramento — alerts, forecast &amp; grid data for the Fiddletown point, checked 6:00 AM PT, Dec 13</p></div>
    <div class="item"><p><b>CHP board — two incidents at the morning read; neither stands in the beat.</b> The Stockton center&#8217;s board, updated <b>6:01 AM</b>, holds <b>two incidents</b>: a traffic collision of unknown injury on southbound I-5 at the French Camp Road off-ramp in Stockton (5:33 AM), and a minor-injury collision on eastbound I-205 at Mountain House Parkway in Tracy (4:23 AM, unit cleared at 6:01 AM). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Drytown, Ione or Volcano, nothing stands on SR-49, SR-88, SR-124, SR-104, SR-26 or SR-16 in the beat, and no chain-control posting stands on the board this morning.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:01 AM PT, Dec 13 (board updated 6:01:03 AM)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:01 AM PT, Dec 13</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('hidden_files/morning-2026-12-13-events.json')) if e.get('slug')}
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 13 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A clear Sunday, nine cards deep — and a meteor peak tonight.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (524 published rows read this morning). The <b>Amador Rail Explorers</b> roll out of Ione at eight; at eleven, <b>Wine Tree Farm &amp; Corinne Wines</b> pours in Amador City (the second day of its weekend) and <b>Drytown Cellars</b> holds its Annual Holiday Open House in Drytown. Plymouth takes the midday: the <b>Scott Harvey Holiday Mart</b> at noon, the <b>Plein Air Vineyards Holiday Lunch</b> at Taste at 12:30, and the untimed <b>Scott Harvey Blend Experience</b>. At two, <b>Tiny Tim&#8217;s Christmas Carol</b> plays in Jackson and <b>On The Farce Day of Christmas</b> takes its Sunday matinee in Volcano; the <b>Amador Choraliers</b> sing at three in Jackson. Tonight the sky takes over: the <b>Geminids peak</b> (see the Star Chart). Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b>, both lit through Dec 31, stand below as the day&#8217;s season cards.</p>\n'
cards=today_intro
for slug in ["amador-rail-explorers-2026-12-13","visit-wine-tree-farm-corinne-wines-2026-12-12","drytown-cellars-holiday-open-house-2026","scott-harvey-holiday-mart-2026","taste-plein-air-holiday-lunch-2026","tiny-tims-christmas-carol-2026-12-13","on-the-farce-day-of-christmas-2026-12-13-matinee","amador-choraliers-christmastime-2026-12-13","scott-harvey-blend-experience-2026-12-13","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Mon Dec 14:</b> <b>Sutter Creek Planning Commission Meeting</b>, Amador County Administration Center, Jackson, 6:00 PM · <b>Jackson City Council</b>, Jackson City Hall, 6:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 13</p></div>
    <div class="item"><p><b>Tue Dec 15:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · <b>The Deltaz</b> at Feist Wines, Drytown, 7:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 13</p></div>
    <div class="item"><p><b>Wed Dec 16:</b> <b>Jackson Santa Patrol</b>, Jackson · <b>Amador All Stars</b> at Feist Wines, Drytown.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 13</p></div>
    <div class="item"><p><b>Thu Dec 17:</b> <b>Locals&#8217; Happy Hour in Sutter Creek</b> at Scott Harvey Wines, 4:00 PM · <b>Tamale Class with Chef Erik</b> at the Volcano Union Inn + Pub, Volcano, 4:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 13</p></div>
    <div class="item"><p><b>Fri Dec 18:</b> <b>Amador Rail Explorers</b>, Ione, 8:00 AM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 13</p></div>
    <div class="item"><p><b>Sat Dec 19:</b> <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Amador Cars &amp; Coffee</b>, Raley&#8217;s, Jackson, 8:00 AM (see Car Shows, below) · <b>Amador Rail Explorers</b>, Ione, 8:00 AM · <b>Amberley Snyder Barrel &amp; Pole Clinic</b>, Ed Hughes Memorial Arena, Ione, 10:00 AM · <b>Visit Wine Tree Farm &amp; Corinne Wines</b>, Amador City, 11:00 AM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>Sweet Sally</b> at the Fiddletown Community Center, 7:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 13</p></div>
    <div class="item"><p><b>Sun Dec 20:</b> <b>Amador Rail Explorers</b>, Ione, 8:00 AM · <b>Volcano Farmers Market</b>, Volcano, 9:00 AM · <b>Tamale Class with Chef Erik</b>, Volcano, 4:30 PM · <b>Darin Sexton and Highway 49</b> at Feist Wines, Drytown.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 13</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. Yesterday&#8217;s dated items — Carols &amp; Cookies and the gingerbread contest here in Fiddletown — have run their course and retire from the wire. Tonight&#8217;s public business is in the sky: the Geminid peak (see the Star Chart).</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 13</p></div>
  '''
html=replace_block(html,"community-wire",wire)

s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Sun Dec 13 — a quiet Sunday on the circuit.</b> No meets stand on a Sunday. <b>Amador Cars &amp; Coffee</b> is back at Raley&#8217;s in Jackson next Saturday, <b>Sat Dec 19</b> (it stands in the events database, and in The Week Ahead). No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

christmas='''
    <p class="meta" style="margin-bottom:6px">THE SEASON BEYOND THE FOOTHILLS · THE OLD GOLD RUSH TOWNS, ONE LINE EACH · FROM THE GAZETTE&#8217;S EVENTS DATABASE</p>
    <p>The foothills&#8217; own celebrations stay in Today in the Foothills, above. This is the wider ring — how the Gold Rush towns down the Mother Lode and over the ridge are doing Christmas this year.</p>
    <p style="margin-top:6px"><b>Wed Nov 25 – Sun Dec 20</b> · <a href="http://www.visittuolumne.com/eventdetail/2170/christmas-town-sonora-list-of-events-and-activities"><b>Christmas Town Sonora</b></a> — downtown Sonora turns out for the season: Christmas Tree Lane, Santa&#8217;s Village in Courthouse Park, and the lighting of the Red Church.</p>
    <p style="margin-top:6px"><b>Fridays through Dec 18</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Grass Valley Cornish Christmas</b></a> — the 58th annual, on Mill &amp; Main Streets, Grass Valley, 6:00–9:00 PM every Friday.</p>
    <p style="margin-top:6px"><b>From Fri Dec 4</b> · <a href="https://railtown1897.org/visit/events/polar"><b>Polar Express at Railtown 1897</b></a> — the Santa train out of Jamestown, 4:30 PM departures on select dates through the season.</p>
    <p style="margin-top:6px"><b>Sun Dec 13</b> · <a href="https://events.fiddletowngazette.com/?event=columbia-equestrian-christmas-parade-2026#/event/columbia-equestrian-christmas-parade-2026"><b>Columbia All-Equestrian Christmas Parade</b></a> — Columbia State Historic Park, 11:00 AM.</p>
    <p style="margin-top:6px"><b>Sun Dec 13</b> · <a href="https://events.fiddletowngazette.com/?event=columbia-las-posadas-2026#/event/columbia-las-posadas-2026"><b>Las Posadas Nativity Procession</b></a> — Columbia State Historic Park, 5:30 PM.</p>
    <p style="margin-top:6px"><b>Dec 13, 16 &amp; 20</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Nevada City Victorian Christmas</b></a> — downtown Nevada City (Broad &amp; Commercial Streets) — the season&#8217;s remaining dates.</p>
    <p style="margin-top:6px"><b>Sat Dec 19</b> · <a href="https://events.fiddletowngazette.com/?event=miners-christmas-columbia-2026#/event/miners-christmas-columbia-2026"><b>Miners Christmas</b></a> — Columbia State Historic Park, 12:00 PM (runs through Sun Dec 20).</p>
    <p class="meta" style="margin-top:8px">The full season, town by town, lives in the <a href="https://events.fiddletowngazette.com/">Gold Country events database →</a></p>
  '''
html=replace_block(html,"gold-country-christmas",christmas,tag="section")

history='''
    <div class="hist-hl"><p>⭐ <b>1577: Drake sails from a Plymouth the Gazette knows by name.</b> The desk dug the record back to 1848, as it does every morning. No Fiddletown or Amador item for December 13 verified in the sources checked today — the desk says so plainly. On <b>December 13, 1577</b>, Francis Drake set out from <b>Plymouth, England</b>, with five ships on the voyage that would circle the world. Our own Plymouth, up SR-49, carries the name into a different gold country, generations later.</p></div>
    <p><b>1642 — Abel Tasman sights New Zealand (Dec 13)</b> — the Dutch navigator sights the west coast of New Zealand&#8217;s South Island, the first recorded European sighting.</p>
    <p><b>2000 — Al Gore concedes (Dec 13)</b> — the day after the Supreme Court&#8217;s Bush v. Gore ruling, Vice President Al Gore concedes the 2000 presidential election.</p>
    <p class="meta" style="margin-top:8px">Sources: HISTORY (history.com) Dec 13 timeline · Wikipedia / on-this-day timelines (Dec 13) · Checked Dec 13, 2026 · Staged in history/2026-12-13.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 12</h2>','<h2>📜 This Day in History — Dec 13</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 28 · Sun Dec 13, 2026</p>
    <h3 style="margin:4px 0 6px">Rowe Saw Mill — E Clampus Vitus marker</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;In the 1860&#8217;s there were four saw mills in this area. This display, in honor of his founding fathers, is from the Tom Rowe Saw Mill, and displays how the mill works. The foreman stood in the cage and called out the beam size (8x8, 12x12, etc.) then the cutter set the blade which was on a track, and rode the blade down the track until the beam cut was complete. The beam then went to the mines to build the shafts. Erected 2010 by Wm. Bull Meeks-Wm. Morris Stewart Chapter 10, E Clampus Vitus.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=39.229933,-121.13605&amp;q=Rowe+Saw+Mill">Rough and Ready Highway, Rough and Ready</a> — on the grounds of the western town at the Rough and Ready Toll House, at or near 14365 Rough and Ready Highway, Rough and Ready.</p>
    <p>A working display of how a Gold Country sawmill cut the timbers that framed the mines — the beams this mill cut went underground to build the shafts. The marker was erected in 2010 by the Wm. Bull Meek / Wm. Morris Stewart Chapter No. 10 of E Clampus Vitus. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/rowe-saw-mill.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=39895">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-13.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the south at 8 PM, the waxing crescent Moon setting at 9:01 PM"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the south at 8 PM, up all evening. The Moon is a waxing crescent, about 19% lit, and it sets at 9:01 PM — after it goes, the late sky is properly dark for the Geminid peak.</p>
    <p>🌒 <b>Moon:</b> waxing crescent — about 19% lit. It rose at 10:36 AM today and sets at 9:01 PM tonight.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable — the Geminids peak tonight:</b> the year&#8217;s most reliable meteor shower peaks the night of Dec 13–14, and the Community Observatory in Placerville holds its Geminid Meteor Shower Night tonight (in the events database). After moonset at 9:01 PM, the sky is dark for the peak hours.</p>
    <p><b>Viewing note (honest):</b> tonight runs <b>clear, low near 37</b> — an excellent viewing night, and a cold one. Saturn early, meteors late; dress warmly.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 13, 2026 · Staged in sky/2026-12-13.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:12 AM · Sunset 4:43 PM — a 9-hour-31-minute day, near the shortest of the year.</p>
    <p>Moon: waxing crescent — about 19% lit. It rose at 10:36 AM today and sets at 9:01 PM tonight.</p>
    <p>📅 A sunny Sunday in the foothills. Today, Sun Dec 13, the foothills run on PST (standard time) until March. Ahead on the civic clock: two civic meetings in Jackson tomorrow evening (Mon Dec 14), and the Geminid meteor shower peaks tonight, Dec 13–14.</p>
    <p>Day 347 of 2026 · 18 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest holds its midday shape into the evening:.*?</p>','<p>The crest reads the same open shape this morning: <b>twelve crossings read fully open, seven are closed for the winter, and two are marked check before you go</b>. <b>SR-88 over Carson Pass stands open with no restrictions reported</b>, and no open crossing carries chain control; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, Cottage Springs to the Mt Reba Turnoff, below the winter closure — the crest&#8217;s only chain requirement. I-80 runs open at Donner Summit this morning, with the standing westbound truck brake check west of Nyack and dense-fog advisories far west. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 6:01 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
blk=sub(r'<tr><td><b>Donner Summit</b>.*?</tr>','<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Open</b> — no restriction at the summit and no chain control; all westbound trucks must stop at the brake-check area 0.5 mi west of Nyack, with dense-fog advisories far west (Caltrans, 6:01 AM today)</td></tr>',blk,flags=re.S,label="donner summit row")
blk=blk.replace('(Caltrans, 5:26 PM today)','(Caltrans, 6:01 AM today)')
blk=blk.replace('no fresher NDOT read could be obtained this evening','no fresher NDOT read could be obtained this morning')
blk=blk.replace('no fresh NDOT read could be obtained this morning, Sat Dec 12','no fresh NDOT read could be obtained this morning, Sun Dec 13')
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Sat Dec 12, 2026, 5:26 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Sun Dec 13, 2026, 6:01 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:01 AM today (two incidents, in Stockton and Tracy, no chain-control posting for the Amador patch) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source line")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> Why is it getting harder to buy Advent calendars\? …Their days are numbered\.</p>','<p><b>Today’s joke:</b> Why did the snowman go to the doctor? …He was feeling a little melty.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What can you break, even if you never pick it up or touch it\? — Answer: A promise\.</b></p>','<p><b>Yesterday&#8217;s riddle: What has 13 hearts but no other organs? — Answer: A deck of cards.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What has 13 hearts but no other organs\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> Forward I am heavy, but backward I am not. What am I?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
