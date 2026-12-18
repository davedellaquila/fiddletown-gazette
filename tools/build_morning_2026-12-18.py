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

html=sub(r'<meta name="fg-edition" content="2026-12-17-evening">','<meta name="fg-edition" content="2026-12-18-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Friday, December 18, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌳 Final day of SR-88 tree work — one-way control Toyon Rd to Volcano Pioneer Rd, 8 AM–4 PM; mostly sunny, high near 59°; Winter Storm Watch for the Sierra Sun–Mon (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> A mostly sunny Friday in the foothills — the last day of SR-88 tree work, live music at Rombauer at 11, Holmes in Jackson at 6, and a Winter Storm Watch standing over the Sierra for Sunday <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>The morning board is calm in the foothills — and the weekend weather is not.</p>
<ul class="lead-board">
<li><b>Roads —</b> Caltrans tree work on SR-88 between Toyon Road and Volcano Pioneer Road runs its final day today, Fri Dec 18, one-way control 8:00 AM–4:00 PM, delays of about ten minutes (Caltrans District 10&#8217;s weekly Amador advisory); the week&#8217;s other Amador work — SR-26 tree work and the SR-88 Court Street and high-country electrical windows — also closes today. Caltrans&#8217; 6:01 AM road report carries no restriction on SR-88, as all week: the daytime work window does not appear in the road report, so plan for the control the advisory posts during its hours.</li>
<li><b>Weather —</b> No alert stands for the Fiddletown point: mostly sunny today, high near 59, partly cloudy tonight, low near 41. The Sierra above 3,500 feet stands under a <b>Winter Storm Watch, Sunday morning through Monday afternoon</b> — 2 to 8 inches of snow above 3,500 feet, 8 to 18 inches above 5,000, winds gusting to 60 mph, the heaviest snow Sunday evening. Fiddletown stays on the rain side Sunday, with showers and thunderstorms and about a 100% chance of rain Sunday night into Monday.</li>
<li><b>CHP —</b> The Stockton board (updated 6:01 AM) holds two incidents — both collisions with an ambulance en route on northbound I-5 at the Monte Diablo Ave on-ramp in Stockton (5:39 and 5:41 AM) — none in the beat, and no chain-control posting.</li>
<li><b>Chains —</b> No open crossing carries chain control this morning; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, below its winter closure. Expect control on the crest when Sunday&#8217;s snow arrives — the desk will post it here as Caltrans calls it.</li>
<li><b>Still ahead today —</b> From the events database below: railbikes out of Ione from 8, Live Music Friday at Rombauer from 11, Sherlock Holmes at Baker Street West in Jackson at 6, and the Jackson Santa Patrol&#8217;s third evening; Grass Valley&#8217;s Cornish Christmas takes its final Friday tonight.</li>
<li><b>Tonight —</b> The waxing gibbous Moon, about 66% lit, rises at 12:35 PM and stays up until 2:15 AM; skies run partly cloudy.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;Do not seek to follow in the footsteps of the wise; seek what they sought.&#8221;</p>
      <p>A saying for a Friday at the end of a working week — the footprints are not the destination. Bashō walked his own road and wrote down what he found there; the seeking is the part worth copying.</p>
      <p class="meta">— Matsuo Bashō · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Winter Storm Watch — the Sierra above 3,500 feet, Sunday morning through Monday afternoon.</b> The National Weather Service&#8217;s watch (issued Dec 17, 10:51 AM, in effect through Mon Dec 21, 4:00 PM) calls for moderate to heavy snow above 3,500 feet: <b>2 to 8 inches above 3,500 feet, 8 to 18 inches above 5,000</b>, a dusting possible down to 3,000 feet, and winds gusting as high as 60 mph. Snow levels start around 5,500–6,500 feet Sunday morning and lower to 3,500–4,500 feet by Monday morning; the heaviest snow rates — 1 to 2 inches an hour at times — are expected Sunday evening. Strong winds and blowing snow could make crest travel very difficult. <b>Fiddletown itself carries no alert</b> and stays on the rain side: showers and thunderstorms Sunday, rain Sunday night into Monday with a 100% chance of precipitation, and a chance of rain and snow Monday morning. Anyone with Sierra travel Sunday or Monday should plan around the storm, not through it.</p><p class="meta">Source: National Weather Service Sacramento — Winter Storm Watch for the northern Sierra above 3,500 feet, checked 6:00 AM PT, Dec 18 · NWS forecast for the Fiddletown point (grid STO 66,60)</p></div>
    <div class="item"><p><b>SR-88 — one-way traffic control for tree work runs its FINAL day TODAY, Fri Dec 18, between Toyon Road and Volcano Pioneer Road.</b> Caltrans District 10&#8217;s weekly Amador County advisory closes the Tue–Fri run today, <b>8:00 AM–4:00 PM</b>, with delays of about ten minutes. The week&#8217;s companion windows also end today: one-way tree work on <b>SR-26 between SR-88 and Rocky Lane</b> (Thu–Fri), tree work on <b>SR-88 between Court Street and Ousby Road</b>, and electrical work on <b>SR-88 at the 7,000-foot marker and at Dew Drop Road</b>. Caltrans&#8217; 6:01 AM road report for SR-88 carries no restriction — the control is a daytime work window that had not opened at the morning read.</p><p class="meta">Source: Caltrans District 10 traffic advisory for Amador County (week of Dec 15) and its Dec 11 news release · Caltrans SR-88 road report checked 6:01 AM PT, Dec 18</p></div>
    <div class="item"><p><b>Roads — Caltrans reports no restrictions on SR-88, SR-49, SR-124, SR-104 or SR-16 in the beat at the morning read, and no open crossing carries chain control.</b> Caltrans&#8217; 6:01 AM reports carry <b>no traffic restrictions on SR-88 over Carson Pass</b> and <b>no restrictions on SR-49, SR-124, SR-104 or SR-16 in the beat</b> (SR-49&#8217;s only control is one-way tree work far north near Sierra City today). SR-26&#8217;s only control is one-way night construction far west in Stockton (SR-99 to Murray Rd, nights through today). <b>I-80</b> over Donner Summit and <b>US-50</b> over Echo Summit stand open with no restrictions at the passes — their only closures are nightly connector work far west — as do SR-89 over Luther Pass, SR-267, SR-70 and SR-44. <b>The winter closures hold</b> on SR-4, SR-108, SR-120 and Monitor Pass, and SR-4&#8217;s open lower stretch (Cottage Springs to the Mt Reba Turnoff) still requires chains on all vehicles except four-wheel-drive with snow tires — the crest&#8217;s only chain requirement. The full 21-crossing table stands below.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 6:01 AM PT, Dec 18 · CHP CAD Traffic — Stockton center, read 6:01 AM PT, Dec 18</p></div>
    <div class="item"><p><b>Weather — no alert in effect for Fiddletown; mostly sunny today, high near 59; partly cloudy tonight, low near 41.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b> — the Winter Storm Watch above covers the Sierra crest, not the foothills. <b>Today:</b> mostly sunny, high near 59, temperatures falling to around 52 in the afternoon. <b>Tonight:</b> partly cloudy, low near 41. <b>Saturday:</b> mostly sunny, high near 61 — the calm day before Sunday&#8217;s storm system reaches the foothills as rain and the crest as snow.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 6:00 AM PT, Dec 18</p></div>
    <div class="item"><p><b>CHP board — two incidents at the morning read; neither stands in the beat.</b> The Stockton center&#8217;s board, updated <b>6:01 AM</b>, holds <b>two incidents</b>: two collision reports with an ambulance en route on northbound I-5 at the Monte Diablo Ave on-ramp in Stockton (5:39 AM and 5:41 AM). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Drytown, Ione or Volcano, nothing stands on SR-49, SR-88, SR-124, SR-104, SR-26 or SR-16 in the beat, and no chain-control posting stands on the board this morning.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:01 AM PT, Dec 18 (board updated 6:01:35 AM)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:01 AM PT, Dec 18</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('/tmp/events.json')) if e.get('slug')}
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 18 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A working Friday — railbikes at 8, music and lunch at Rombauer from 11, Holmes at 6, and Santa&#8217;s third patrol.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (540 published rows read this morning). <b>Amador Rail Explorers</b> rolls out of Ione from 8:00 AM; <b>Live Music Friday at Rombauer Vineyards</b> plays Plymouth from 11:00 AM with the Jason Weeks Duo; <b>Sherlock Holmes and the True Believer</b> screens at Baker Street West in Jackson at 6:00 PM. The <b>Jackson Santa Patrol</b> rolls for the third of its four evenings, and Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> burn on through Dec 31. Grass Valley&#8217;s last Cornish Christmas Friday stands in Christmas in the Gold Country, below.</p>\n'
cards=today_intro
for slug in ["amador-rail-explorers-2026-12-18","live-music-friday-rombauer-jason-weeks-duo-2026","sherlock-holmes-and-the-true-believer-2026-12-18","jackson-santa-patrol-2026","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Sat Dec 19:</b> <b>Amador Cars &amp; Coffee</b>, Raley&#8217;s, Jackson, 8:00 AM (see Car Shows, below) · <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Amador Rail Explorers</b>, Ione, 8:00 AM · <b>Wreaths Across America Ceremony</b>, Sunset View Cemetery, Jackson, 9:00 AM · <b>Christmas Cookies and Barbera</b> at Dillian Wines, Plymouth, 11:00 AM · <b>Visit Wine Tree Farm &amp; Corinne Wines</b>, Amador City, 11:00 AM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>Sweet Sally</b> at the Fiddletown Community Center, 7:00 PM · the <b>Jackson Santa Patrol</b>&#8217;s final evening.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 18</p></div>
    <div class="item"><p><b>Sun Dec 20:</b> <b>Amador Rail Explorers</b>, Ione, 8:00 AM · <b>Volcano Farmers Market</b>, Volcano, 9:00 AM · <b>Christmas A Cappella at Crush Pizzeria</b>, Plymouth, 3:00 PM · <b>Tamale Class with Chef Erik</b>, Volcano, 4:30 PM · <b>Darin Sexton and Highway 49</b> at Feist Wines, Drytown. (Storm day in the foothills — check the Safety Wire before heading out.)</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 18</p></div>
    <div class="item"><p><b>Mon Dec 21:</b> a quiet Monday on the foothills calendar — no dated event in the beat stands in the database for the day.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 18</p></div>
    <div class="item"><p><b>Tue Dec 22:</b> <b>Coffee &amp; Conversations</b> at the Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 18</p></div>
    <div class="item"><p><b>Wed Dec 23:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 18</p></div>
    <div class="item"><p><b>Thu Dec 24 — Christmas Eve:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 18</p></div>
    <div class="item"><p><b>Fri Dec 25 — Christmas Day:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 18</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. The day&#8217;s standing notices are scheduled, not posted — the final day of Caltrans tree work on SR-88 and the Sierra Winter Storm Watch for Sunday, both in the Safety Wire above. Tonight&#8217;s public business is music at Rombauer, Holmes in Jackson, and the third night of Jackson&#8217;s Santa Patrol, in Today in the Foothills above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 18</p></div>
  '''
html=replace_block(html,"community-wire",wire)

# Friday Diversion No. 3 — staged installment (gazette-buddy/friday-feature/installments/03-home-video-games.md)
friday='''
  <p class="meta" style="margin-bottom:6px">A NEW FRIDAY FEATURE · NO. 3 — THE FIRST VIDEO GAMES PEOPLE PLAYED AT HOME</p>
  <p>Before the living room had a games console, it had a brown box with a dial on it. In 1972, Magnavox shipped the Odyssey — the first home video game system — and with it came a television that did something no television had ever done: it played back. The Odyssey&#8217;s games were dots and lines, lit up by plastic overlays you stuck to the screen, and it came with a deck of cards and play money, because nobody was quite sure yet what a video game was. It sold modestly. But the idea had moved into the house.</p>
  <p style="margin-top:6px">The idea moved in for good in 1977, when Atari put the Video Computer System — later the 2600 — on shelves. Wood-grain front, a joystick that felt like it meant business, and for the first time, cartridges: the game lived in the plastic you plugged in, so the machine was never finished. Families who had gathered around a television to watch it now gathered around one to play it — Space Invaders in 1980, Asteroids, Missile Command — and the high score became a household fact, like the weather.</p>
  <p style="margin-top:6px">Then came the gold rush and the crash. By 1982 the shelves held Intellivision, ColecoVision, the Vectrex, and a flood of cartridges from companies that had never made a game before — including, famously, the Atari 2600 version of E.T., rushed out for Christmas 1982 and buried, in the telling that became legend, in a New Mexico landfill. The market collapsed in 1983, and the obituaries were written: home video games were a fad, and the fad was over.</p>
  <p style="margin-top:6px">The fad had other ideas. In 1985, Nintendo&#8217;s NES arrived in American test markets with a gray box that looked like a VCR and a plumber named Mario, and within two years the living room had a console again — this time to stay. The pattern was set for everything that followed: the machine in the corner, the cartridge or disc on the shelf, and the argument over whose turn it was.</p>
  <p style="margin-top:6px">What is striking, looking back, is how domestic the whole revolution was. The arcade was a destination; the console was furniture. The first video games people played at home were played on the same set that showed the evening news, in the same room where dinner happened, and the people playing them were not teenagers in a dark arcade — they were families, on the carpet, one joystick passed hand to hand.</p>
  <p style="margin-top:6px">🎮 The deeper story lives on the companion page: <a href="https://muse.ai/s/the-first-video-games-people-a0938f19-xjq6wxqxhxpxuxexsxl/5AE9zK9Gkm6GbFVtGS_Tg1cDGg0a3QKqggROAoRfy7U">The First Video Games People Played at Home</a> — a 1972–1985 timeline with the photographs, a six-question quiz, and a playable game of Pong.</p>
  <p class="meta" style="margin-top:6px">The Friday Diversion runs a new subject every Friday · this installment stands through Thu Dec 24</p>
  '''
html=replace_block(html,"friday-diversion",friday)

s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Fri Dec 18 — a quiet Friday on the circuit.</b> No meets stand on a Friday. <b>Amador Cars &amp; Coffee</b> is back at Raley&#8217;s in Jackson tomorrow, <b>Sat Dec 19</b> (it stands in the events database, and in The Week Ahead). No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
html=html[:s0]+blk+html[e0:]

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>Today&#8217;s pour stands in Today in the Foothills.</b> Live Music Friday at Rombauer Vineyards in Plymouth carries the day, from the events database. Ahead in the week: Christmas Cookies and Barbera at Dillian Wines on Sat Dec 19, and Darin Sexton and Highway 49 at Feist on Sun Dec 20 — all in The Week Ahead.</p><p class="meta">Source: the winery desk · Checked Dec 18</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December (its last were the Oct 30 winemaker dinner and Big Crush); Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 18</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

christmas='''
    <p class="meta" style="margin-bottom:6px">THE SEASON BEYOND THE FOOTHILLS · THE OLD GOLD RUSH TOWNS, ONE LINE EACH · FROM THE GAZETTE&#8217;S EVENTS DATABASE</p>
    <p>The foothills&#8217; own celebrations stay in Today in the Foothills, above. This is the wider ring — how the Gold Rush towns down the Mother Lode and over the ridge are doing Christmas this year.</p>
    <p style="margin-top:6px"><b>Wed Nov 25 – Sun Dec 20</b> · <a href="http://www.visittuolumne.com/eventdetail/2170/christmas-town-sonora-list-of-events-and-activities"><b>Christmas Town Sonora</b></a> — downtown Sonora turns out for the season: Christmas Tree Lane, Santa&#8217;s Village in Courthouse Park, and the lighting of the Red Church.</p>
    <p style="margin-top:6px"><b>TODAY, Fri Dec 18 — the season&#8217;s last</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Grass Valley Cornish Christmas</b></a> — the 58th annual, on Mill &amp; Main Streets, Grass Valley, 6:00–9:00 PM — tonight is the final Friday of the season.</p>
    <p style="margin-top:6px"><b>From Fri Dec 4</b> · <a href="https://railtown1897.org/visit/events/polar"><b>Polar Express at Railtown 1897</b></a> — the Santa train out of Jamestown, 4:30 PM departures on select dates through the season.</p>
    <p style="margin-top:6px"><b>Sun Dec 20</b> · <a href="https://www.goodoutings.com/nevada-county/"><b>Nevada City Victorian Christmas</b></a> — downtown Nevada City (Broad &amp; Commercial Streets), 1:30 PM — the season&#8217;s remaining date.</p>
    <p style="margin-top:6px"><b>Sat Dec 19</b> · <a href="https://events.fiddletowngazette.com/?event=miners-christmas-columbia-2026#/event/miners-christmas-columbia-2026"><b>Miners Christmas</b></a> — Columbia State Historic Park, 12:00 PM (runs through Sun Dec 20).</p>
    <p class="meta" style="margin-top:8px">The full season, town by town, lives in the <a href="https://events.fiddletowngazette.com/">Gold Country events database →</a></p>
  '''
html=replace_block(html,"gold-country-christmas",christmas,tag="section")

history='''
    <div class="hist-hl"><p>⭐ <b>1865: slavery is abolished in law, across the whole nation.</b> The desk dug the record back to 1848, as it does every morning. No Fiddletown or Amador item for December 18 verified in the sources checked today — the desk says so plainly. On <b>December 18, 1865</b>, Secretary of State William H. Seward certified that the Thirteenth Amendment had been ratified by the required states and proclaimed it part of the United States Constitution — abolishing slavery and involuntary servitude throughout the country, including the border states the Emancipation Proclamation had never reached.</p></div>
    <p><b>1892 — The Nutcracker premieres (Dec 18)</b> — Tchaikovsky&#8217;s ballet opens at the Mariinsky Theatre in St. Petersburg to mixed reviews; it becomes the world&#8217;s most performed Christmas ballet, and its first complete American production is staged by the San Francisco Ballet in 1944.</p>
    <p><b>1787 — New Jersey becomes a state (Dec 18)</b> — New Jersey is the third state to ratify the United States Constitution, following Delaware and Pennsylvania.</p>
    <p><b>1958 — Project SCORE launches (Dec 18)</b> — the first communications satellite carries a recorded Christmas message from President Eisenhower to the world.</p>
    <p class="meta" style="margin-top:8px">Sources: on-this-day entries (Dec 18) · the Thirteenth Amendment proclamation record · Checked Dec 18, 2026 · Staged in history/2026-12-18.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 17</h2>','<h2>📜 This Day in History — Dec 18</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 33 · Fri Dec 18, 2026</p>
    <h3 style="margin:4px 0 6px">Georgetown School</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Georgetown School has educated the children of the Georgetown Divide continuously from 1854 to the present. Erected 2010 by Native Sons of the Golden West, James L. Shadle, Grand President.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.908700,-120.833017&amp;q=Georgetown+School">6530 Wentworth Springs Road, Georgetown</a> — the marker stands next to the front door of the main building, at the intersection of B and Harkness Streets, in El Dorado County.</p>
    <p>A school that has taught the Divide&#8217;s children without a break since 1854 — older than the county school system around it, and still at work. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/georgetown-school.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=93981">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-18.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the south at 8 PM, the waxing gibbous Moon up until 2:15 AM"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the south at 8 PM, up all evening. The Moon is a waxing gibbous, about 66% lit, up from midday until 2:15 AM — bright company for the evening, and in the way of faint meteors.</p>
    <p>🌔 <b>Moon:</b> waxing gibbous — about 66% lit. It rose at 12:35 PM today and sets at 2:15 AM tonight.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable — the Geminids, nearly done:</b> the year&#8217;s most reliable meteor shower is in its last nights and thinning fast; tonight&#8217;s bright Moon washes out all but the brightest meteors until it sets at 2:15 AM.</p>
    <p><b>Viewing note (honest):</b> tonight runs <b>partly cloudy, low near 41</b> — a fair viewing night, not a perfect one. Saturn early is the sure thing; meteors are a late, patient bonus.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 18, 2026 · Staged in sky/2026-12-18.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:15 AM · Sunset 4:44 PM — a 9-hour-29-minute day, near the shortest of the year.</p>
    <p>Moon: waxing gibbous — about 66% lit. It rose at 12:35 PM today and sets at 2:15 AM tonight.</p>
    <p>📅 A mostly sunny Friday in the foothills. Today, Fri Dec 18, the foothills run on PST (standard time) until March. Ahead on the civic clock: SR-88 tree work ends today (final day, 8 AM–4 PM), Santa&#8217;s Jackson patrol runs through Sat Dec 19, the Winter Storm Watch covers the Sierra Sun–Mon, and Christmas Day falls a week from today.</p>
    <p>Day 352 of 2026 · 13 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/stick-figure/156507231">Stick Figure</a> — <a href="https://music.apple.com/us/album/wisdom/1632936282"><i>Wisdom</i></a> (2022)</b></p>
    <p>A Friday record from Dave&#8217;s reggae-dub shelf — Scott Woodruff&#8217;s Stick Figure at its most polished, with Slightly Stoopid on &#8220;Way of Life&#8221; and &#8220;Higher,&#8221; Collie Buddz on &#8220;Showdown&#8221; and Barrington Levy on &#8220;Soul of the World.&#8221; Easy melody up top and a proper dub bottom end underneath; the Martin Logan sub will earn its keep.</p>
    <p class="meta">Music Buddy's pick for Friday, December 18, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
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
blk=sub(r'<p>The crest reads the same winter shape this evening:.*?</p>','<p>The crest reads the same winter shape this morning: <b>twelve crossings read fully open, seven are closed for the winter, and two are marked check before you go</b>. <b>SR-88 over Carson Pass stands open with no restrictions reported</b> — Caltrans&#8217; 6:01 AM report carries no restriction (the tree-work one-way control down the hill, between Toyon Road and Volcano Pioneer Road, is a daytime work window on its final day — see the Safety Wire) — and no open crossing carries chain control; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, Cottage Springs to the Mt Reba Turnoff, below the winter closure — the crest&#8217;s only chain requirement. I-80 runs open at Donner Summit this morning. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. All of that changes Sunday: the Winter Storm Watch (Safety Wire) brings 8 to 18 inches above 5,000 feet Sunday into Monday, and chain control on the crest should be expected. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 6:01 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
blk=blk.replace('(Caltrans, 5:26 PM today)','(Caltrans, 6:01 AM today)')
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Thu Dec 17, 2026, 5:26 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Fri Dec 18, 2026, 6:01 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:01 AM today (two incidents, none in the beat, no chain-control posting) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source line")
html=html[:s0]+blk+html[e0:]

# Around Town freshness: Caples reopened yesterday; the 49ers' Dec 17 game item has passed.
html=sub(r'The SR-88 resort a mile east of Kirkwood reopened today, Thu Dec 17, on winter hours','The SR-88 resort a mile east of Kirkwood reopened yesterday, Thu Dec 17, on winter hours',html,label="caples")
html,n49=re.subn(r'\s*<div class="item"><p><b>🏈 The 49ers play tonight\.</b>.*?</div>','',html,count=1,flags=re.S)
if n49==0: raise SystemExit("49ers item not found")

html=sub(r'<p><b>Today’s joke:</b> Why does Santa go down chimneys on Christmas Eve\? …Because it soots him\.</p>','<p><b>Today’s joke:</b> What do you call Santa&#8217;s helpers? …Subordinate Clauses.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday&#8217;s riddle: What word is spelled incorrectly in every dictionary\? — Answer: Incorrectly\.</b></p>','<p><b>Yesterday&#8217;s riddle: What kind of room has no doors or windows? — Answer: A mushroom.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What kind of room has no doors or windows\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What can fill a room without taking up any space?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
