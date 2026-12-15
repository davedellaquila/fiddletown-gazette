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

html=sub(r'<meta name="fg-edition" content="2026-12-14-evening">','<meta name="fg-edition" content="2026-12-15-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Tuesday, December 15, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌳 SR-88 tree work starts today — one-way control Toyon Rd to Volcano Pioneer Rd, 8 AM–4 PM through Fri; sunny, high near 59°; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Tree work brings one-way control to Highway 88 between Toyon Road and Volcano Pioneer Road starting this morning — and a sunny Tuesday carries the foothills to tapas in Plymouth and the Deltaz in Drytown <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The road news leads again, and today it is scheduled work, not a wreck: <b>Caltrans tree work brings one-way traffic control to SR-88 between Toyon Road and Volcano Pioneer Road starting this morning, Tue Dec 15, running 8:00 AM–4:00 PM through Fri Dec 18</b>, with delays of about ten minutes (Caltrans District 10&#8217;s weekly Amador advisory; the desk first printed it Fri Dec 11). Caltrans&#8217; 6:08 AM road report carries <b>no restriction on SR-88 yet</b> — the control is a daytime work window, so plan the hill accordingly. Yesterday evening&#8217;s <b>Panther Creek Rd collision is off the CHP board</b> at this morning&#8217;s read. The National Weather Service carries <b>no alert</b> for the Fiddletown point: <b>sunny today, high near 59</b>, and <b>mostly clear tonight, low near 39</b>. The CHP Stockton board holds <b>three incidents — a no-injury collision on I-580 at Mountain House, a no-injury collision at Turner Rd / Thornton Rd, and a joint weather-ops entry — none in the beat, and no chain-control posting</b>. <b>No open crossing carries chain control</b>; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, below its winter closure. The day itself is a wine-country Tuesday: <b>Tapas Tuesday at Krissie Vineyards</b> in Plymouth at 3:00 PM and <b>The Deltaz at Feist Wines</b> in Drytown at 7:00 PM, both from the events database below. After the crescent Moon sets at 11:02 PM, the <b>Geminids</b> run a third night under a mostly clear sky. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;To study the Way is to study the self. To study the self is to forget the self.&#8221;</p>
      <p>A saying for a Tuesday of useful work — tree crews on the hill, tapas in the Shenandoah Valley, music in Drytown tonight. Study the day closely enough and the fussing about it falls away; what is left is just the work, done well.</p>
      <p class="meta">— Dōgen · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>SR-88 — one-way traffic control for tree work starts TODAY, Tue Dec 15, between Toyon Road and Volcano Pioneer Road.</b> Caltrans District 10&#8217;s weekly Amador County advisory has one-way control on that stretch <b>Tue Dec 15 – Fri Dec 18, 8:00 AM–4:00 PM</b> for tree work, with delays of about ten minutes; schedules can shift with weather and incidents. Caltrans&#8217; 6:08 AM road report for SR-88 carries no restriction yet — the control is a daytime work window that had not opened at the morning read. The same advisory lists further one-way electrical work later in the week — its stretches and hours were not legible in the copy shared with the desk, and Caltrans has not posted the release text — so the desk prints only the tree work and will firm up the rest as Caltrans posts it.</p><p class="meta">Source: Caltrans District 10 traffic advisory for Amador County (week of Dec 15), shared by Phoebe White · Tipped by Dave Dell&#8217;Aquila — thanks, Dave · First printed Fri Dec 11, 2026 · Caltrans SR-88 road report checked 6:08 AM PT, Dec 15</p></div>
    <div class="item"><p><b>Roads — Caltrans reports no restrictions on SR-88, SR-49, SR-124, SR-104 or SR-16 at the morning read, and no open crossing carries chain control.</b> Caltrans&#8217; 6:08 AM reports carry <b>no traffic restrictions on SR-88 over Carson Pass</b> and <b>no restrictions on SR-49, SR-124, SR-104 or SR-16</b>. SR-26&#8217;s only control is one-way night construction far west in Stockton (SR-99 to Murray Rd, nights through Dec 18). <b>I-80</b> over Donner Summit runs open — no closure at the summit; all westbound trucks are still required to stop at the brake-check area 0.5 mi west of Nyack, and dense-fog advisories stand far west. <b>US-50</b> over Echo Summit stands open with no restrictions at the pass (its only closures are the nightly westbound connectors to I-5 and SR-99 in Sacramento), as do SR-89 over Luther Pass, SR-267, SR-70 and SR-44. <b>The winter closures hold</b> on SR-4, SR-108, SR-120 and Monitor Pass, and SR-4&#8217;s open lower stretch (Cottage Springs to the Mt Reba Turnoff) still requires chains on all vehicles except four-wheel-drive with snow tires — the crest&#8217;s only chain requirement. Yesterday evening&#8217;s SR-88 / Panther Creek Rd collision has cleared off the CHP board. The full 21-crossing table stands below.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 6:08 AM PT, Dec 15 · CHP CAD Traffic — Stockton center, read 6:09 AM PT, Dec 15</p></div>
    <div class="item"><p><b>Weather — no alert in effect; sunny today, high near 59; mostly clear tonight, low near 39.</b> At the morning check (6:03 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> sunny, high near 59, temperatures falling to around 52 in the afternoon. <b>Tonight:</b> mostly clear, low near 39. <b>Wednesday:</b> mostly sunny, high near 57. A clear, dry week stands ahead in the forecast.</p><p class="meta">Source: National Weather Service Sacramento — alerts, forecast &amp; grid data for the Fiddletown point, checked 6:03 AM PT, Dec 15</p></div>
    <div class="item"><p><b>CHP board — three incidents at the morning read; none stands in the beat.</b> The Stockton center&#8217;s board, updated <b>6:09 AM</b>, holds <b>three incidents</b>: a no-injury collision on westbound I-580 at the Mountain House Pkwy off-ramp near Tracy (6:03 AM), a no-injury collision at W Turner Rd / Thornton Rd in Stockton (5:52 AM), and a joint weather-operations entry at dispatch with no details (5:15 AM). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Drytown, Ione or Volcano, nothing stands on SR-49, SR-88, SR-124, SR-104, SR-26 or SR-16 in the beat, and no chain-control posting stands on the board this morning.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:09 AM PT, Dec 15 (board updated 6:09:00 AM)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:09 AM PT, Dec 15</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('hidden_files/morning-2026-12-15-events.json')) if e.get('slug')}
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 15 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A wine-country Tuesday — tapas in Plymouth this afternoon and live music in Drytown tonight, with the season&#8217;s lights burning on.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (530 published rows read this morning). At <b>3:00 PM</b>, <b>Tapas Tuesday at Krissie Vineyards</b> pours on Shenandoah Road in Plymouth. At <b>7:00 PM</b>, <b>The Deltaz</b> play Feist Wines at the Drytown Social Club. Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b>, both lit through Dec 31, stand below as the day&#8217;s season cards.</p>\n'
cards=today_intro
for slug in ["tapas-tuesday-krissie-vineyards-2026-12-15","the-deltaz-feist-2026","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Wed Dec 16:</b> <b>Jackson Santa Patrol</b>, Jackson · <b>Amador All Stars</b> at Feist Wines, Drytown · <b>Nevada City Victorian Christmas</b>, downtown Nevada City, 5:00 PM (see Christmas in the Gold Country).</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 15</p></div>
    <div class="item"><p><b>Thu Dec 17:</b> <b>Locals&#8217; Happy Hour in Sutter Creek</b> at Scott Harvey Wines, 4:00 PM · <b>Tamale Class with Chef Erik</b> at the Volcano Union Inn + Pub, Volcano, 4:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 15</p></div>
    <div class="item"><p><b>Fri Dec 18:</b> <b>Amador Rail Explorers</b>, Ione, 8:00 AM · <b>Live Music Friday at Rombauer Vineyards</b>, Plymouth, 11:00 AM · <b>Sherlock Holmes and the True Believer</b> at Baker Street West, Jackson, 6:00 PM · <b>Grass Valley Cornish Christmas</b>, Grass Valley, 6:00 PM (see Christmas in the Gold Country).</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 15</p></div>
    <div class="item"><p><b>Sat Dec 19:</b> <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Amador Cars &amp; Coffee</b>, Raley&#8217;s, Jackson, 8:00 AM (see Car Shows, below) · <b>Amador Rail Explorers</b>, Ione, 8:00 AM · <b>Wreaths Across America Ceremony</b>, Sunset View Cemetery, Jackson, 9:00 AM · <b>Amberley Snyder Barrel &amp; Pole Clinic</b>, Ed Hughes Memorial Arena, Ione, 10:00 AM · <b>Visit Wine Tree Farm &amp; Corinne Wines</b>, Amador City, 11:00 AM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>Sweet Sally</b> at the Fiddletown Community Center, 7:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 15</p></div>
    <div class="item"><p><b>Sun Dec 20:</b> <b>Old Sutter Creek Flea Market</b>, Italian Picnic Grounds, Sutter Creek, 6:00 AM · <b>Amador Rail Explorers</b>, Ione, 8:00 AM · <b>Volcano Farmers Market</b>, Volcano, 9:00 AM · <b>Christmas A Cappella at Crush Pizzeria</b>, Plymouth, 3:00 PM · <b>Tamale Class with Chef Erik</b>, Volcano, 4:30 PM · <b>Darin Sexton and Highway 49</b> at Feist Wines, Drytown.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 15</p></div>
    <div class="item"><p><b>Mon Dec 21:</b> a quiet Monday on the foothills calendar — no dated event in the beat stands in the database for the day.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 15</p></div>
    <div class="item"><p><b>Tue Dec 22:</b> <b>Coffee &amp; Conversations</b> at the Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 15</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. The day&#8217;s road item is scheduled, not posted — Caltrans tree work on SR-88 starting this morning, in the Safety Wire above. Tonight&#8217;s public business is wine-country: Tapas Tuesday in Plymouth and the Deltaz in Drytown, in Today in the Foothills above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 15</p></div>
  '''
html=replace_block(html,"community-wire",wire)

s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Tue Dec 15 — a quiet Tuesday on the circuit.</b> No meets stand on a Tuesday. <b>Amador Cars &amp; Coffee</b> is back at Raley&#8217;s in Jackson next Saturday, <b>Sat Dec 19</b> (it stands in the events database, and in The Week Ahead). No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>Today&#8217;s pours stand in Today in the Foothills.</b> Tapas Tuesday at Krissie Vineyards (Plymouth, 3:00 PM) and the Deltaz at Feist Wines (Drytown, 7:00 PM) carry the day, both from the events database. Ahead in the week: the Amador All Stars at Feist on Wed Dec 16, Locals&#8217; Happy Hour at Scott Harvey on Thu Dec 17, and Live Music Friday at Rombauer on Fri Dec 18 — all in The Week Ahead.</p><p class="meta">Source: the winery desk · Checked Dec 15</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December (its last were the Oct 30 winemaker dinner and Big Crush); Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 15</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

christmas='''
    <p class="meta" style="margin-bottom:6px">THE SEASON BEYOND THE FOOTHILLS · THE OLD GOLD RUSH TOWNS, ONE LINE EACH · FROM THE GAZETTE&#8217;S EVENTS DATABASE</p>
    <p>The foothills&#8217; own celebrations stay in Today in the Foothills, above. This is the wider ring — how the Gold Rush towns down the Mother Lode and over the ridge are doing Christmas this year.</p>
    <p style="margin-top:6px"><b>Wed Nov 25 – Sun Dec 20</b> · <a href="http://www.visittuolumne.com/eventdetail/2170/christmas-town-sonora-list-of-events-and-activities"><b>Christmas Town Sonora</b></a> — downtown Sonora turns out for the season: Christmas Tree Lane, Santa&#8217;s Village in Courthouse Park, and the lighting of the Red Church.</p>
    <p style="margin-top:6px"><b>Fridays through Dec 18</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Grass Valley Cornish Christmas</b></a> — the 58th annual, on Mill &amp; Main Streets, Grass Valley, 6:00–9:00 PM every Friday — the season&#8217;s last Friday is Dec 18.</p>
    <p style="margin-top:6px"><b>From Fri Dec 4</b> · <a href="https://railtown1897.org/visit/events/polar"><b>Polar Express at Railtown 1897</b></a> — the Santa train out of Jamestown, 4:30 PM departures on select dates through the season.</p>
    <p style="margin-top:6px"><b>Dec 16 &amp; 20</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Nevada City Victorian Christmas</b></a> — downtown Nevada City (Broad &amp; Commercial Streets) — the season&#8217;s remaining dates.</p>
    <p style="margin-top:6px"><b>Sat Dec 19</b> · <a href="https://events.fiddletowngazette.com/?event=miners-christmas-columbia-2026#/event/miners-christmas-columbia-2026"><b>Miners Christmas</b></a> — Columbia State Historic Park, 12:00 PM (runs through Sun Dec 20).</p>
    <p class="meta" style="margin-top:8px">The full season, town by town, lives in the <a href="https://events.fiddletowngazette.com/">Gold Country events database →</a></p>
  '''
html=replace_block(html,"gold-country-christmas",christmas,tag="section")

history='''
    <div class="hist-hl"><p>⭐ <b>1849: California&#8217;s first Legislature meets at San Jose.</b> The desk dug the record back to 1848, as it does every morning. No Fiddletown or Amador item for December 15 verified in the sources checked today — the desk says so plainly. On <b>December 15, 1849</b>, in the thick of the Gold Rush, the <b>first California Legislature</b> convened at <b>San Jose</b>, the first state capital, in a two-story adobe on Market Plaza. The winter rains had made the roads so muddy that only six senators and fourteen assembly members made opening day; a quorum arrived two days later, on Dec 17.</p></div>
    <p><b>1791 — The Bill of Rights is ratified (Dec 15)</b> — Virginia&#8217;s ratifying vote makes the first ten amendments to the U.S. Constitution the law of the land.</p>
    <p><b>1939 — Gone with the Wind premieres (Dec 15)</b> — the film premieres in Atlanta, Georgia, before its long run into movie history.</p>
    <p><b>1966 — Walt Disney dies (Dec 15)</b> — Walt Disney dies at Burbank, California, aged 65, a decade after Disneyland opened.</p>
    <p class="meta" style="margin-top:8px">Sources: California Legislative Information — &#8220;California&#8217;s Legislature,&#8221; Ch. 6 · National Park Service early history · HISTORY / on-this-day timelines (Dec 15) · Checked Dec 15, 2026 · Staged in history/2026-12-15.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 14</h2>','<h2>📜 This Day in History — Dec 15</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 30 · Tue Dec 15, 2026</p>
    <h3 style="margin:4px 0 6px">Fourth Crossing — California Historical Landmark No. 258</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Located on the Stockton-Murphy Road at the fourth crossing of the Calaveras River, this early mining settlement, once called Foremans, was famous in the 1850&#8217;s for its rich placer ores. Later, it became an important stage and freighting depot and served the Southern Mines until after the turn of the century.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.130617,-120.634517&amp;q=Fourth+Crossing">State Highway 49, San Andreas</a> — at the fourth crossing of the Calaveras River (San Antonio Creek), in Calaveras County.</p>
    <p>A Gold Rush settlement on the Stockton–Murphys road whose name simply counts the river crossings — first a rich placer camp, then a stage and freighting depot serving the Southern Mines into the new century. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/fourth-crossing.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=11969">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-15.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the south at 8 PM, the waxing crescent Moon setting at 11:02 PM"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the south at 8 PM, up all evening. The Moon is a waxing crescent, about 36% lit, and it sets at 11:02 PM — after it goes, the late sky is properly dark for the Geminids&#8217; third night.</p>
    <p>🌒 <b>Moon:</b> waxing crescent — about 36% lit. It rose at 11:25 AM today and sets at 11:02 PM tonight.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable — the Geminids, two nights past peak:</b> the year&#8217;s most reliable meteor shower remains active tonight, tapering from its Dec 13–14 peak. After moonset at 11:02 PM, the sky is dark for the late watch.</p>
    <p><b>Viewing note (honest):</b> tonight runs <b>mostly clear, low near 39</b> — a good viewing night. Saturn early, meteors late; dress warmly.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 15, 2026 · Staged in sky/2026-12-15.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:13 AM · Sunset 4:43 PM — a 9-hour-30-minute day, near the shortest of the year.</p>
    <p>Moon: waxing crescent — about 36% lit. It rose at 11:25 AM today and sets at 11:02 PM tonight.</p>
    <p>📅 A sunny Tuesday in the foothills. Today, Tue Dec 15, the foothills run on PST (standard time) until March. Ahead on the civic clock: SR-88 tree work runs Tue–Fri Dec 15–18 (8 AM–4 PM), and the Geminid meteor shower runs a third night tonight, Dec 15–16.</p>
    <p>Day 349 of 2026 · 16 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b>Slightly Stoopid — <a href="https://music.apple.com/us/album/closer-to-the-sun/1009593832"><i>Closer to the Sun</i></a> (2005)</b></p>
    <p>A Tuesday record from Dave&#8217;s reggae-rock shelf — Slightly Stoopid&#8217;s sunniest early set, with &#8220;Closer to the Sun,&#8221; &#8220;Babylon Is Falling&#8221; and Barrington Levy on &#8220;See It No Other Way.&#8221; Easy melody up top and a deep dub bottom end underneath; the Martin Logan sub will earn its keep.</p>
    <p class="meta">Music Buddy's pick for Tuesday, December 15, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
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
blk=sub(r'<p>The crest reads the same winter shape this evening:.*?</p>','<p>The crest reads the same winter shape this morning: <b>twelve crossings read fully open, seven are closed for the winter, and two are marked check before you go</b>. <b>SR-88 over Carson Pass stands open with no restrictions reported</b> — Caltrans&#8217; 6:08 AM report carries no restriction (the tree-work one-way control down the hill, between Toyon Road and Volcano Pioneer Road, is a daytime work window — see the Safety Wire) — and no open crossing carries chain control; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, Cottage Springs to the Mt Reba Turnoff, below the winter closure — the crest&#8217;s only chain requirement. I-80 runs open at Donner Summit this morning, with the standing westbound truck brake check west of Nyack and dense-fog advisories far west. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 6:08 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
blk=blk.replace('(Caltrans, 5:27 PM today)','(Caltrans, 6:08 AM today)')
blk=blk.replace('no fresher NDOT read could be obtained this evening','no fresher NDOT read could be obtained this morning')
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Mon Dec 14, 2026, 5:26–5:27 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Tue Dec 15, 2026, 6:08 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:09 AM today (three incidents, none in the beat, no chain-control posting) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source line")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> What does Santa use when he goes fishing\? …A North Pole\.</p>','<p><b>Today’s joke:</b> Why did the Christmas tree go to the barber? …It needed a trim.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: Forward I am heavy, but backward I am not\. What am I\? — Answer: A ton\.</b></p>','<p><b>Yesterday&#8217;s riddle: What runs but never walks, has a mouth but never talks, has a bed but never sleeps? — Answer: A river.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What runs but never walks, has a mouth but never talks, has a bed but never sleeps\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What has keys but can&#8217;t open a single lock?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
