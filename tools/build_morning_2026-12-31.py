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

html=sub(r'<meta name="fg-edition" content="2026-12-30-evening">','<meta name="fg-edition" content="2026-12-31-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 5:30 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Thursday, December 31, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌧️ New Year&#8217;s Eve in the foothills — rain today, high near 48, the Flood Watch in force through late Friday night; SR-88 is CLOSED at Peddler Hill, on the Carson Spur and over Carson Pass, and a slide sits in SR-49&#8217;s southbound lane at Depot Rd this morning, the northbound lane open (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Thursday, New Year&#8217;s Eve: rain all day, SR-88 still closed above Peddler Hill, a slide in SR-49&#8217;s southbound lane at Depot Rd, and five ways to see the year out in the foothills <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Thursday morning in the foothills, on the last day of 2026, and the rain is still with us: a wet New Year&#8217;s Eve ahead, high near 48, with the Flood Watch standing through late Friday night. The high country stays shut — SR-88 is closed at Peddler Hill Summit, on the Carson Spur and over Carson Pass, with R-2 chain control from Cooks Station to Peddler Vista on the open stretch — and this morning brings one new item in the beat itself: a slide in the southbound lane of SR-49 at Depot Rd (CHP, 5:14 AM), the northbound lane open and traffic control being provided, with no Caltrans restriction posted for SR-49&#8217;s central stretch. SR-26, reopened last evening, carries no restrictions. The year goes out in company: five dated events stand in the events database today, from Pine Grove&#8217;s European New Year at 1:30 PM — midnight in Europe, celebrated in the afternoon here — to two bands at Feist Wines in Drytown at 7 PM, and the season-long light displays close their season tonight. The Moon is a waning crescent now, 39% lit; the Star Chart shows the sky the rain will hide.</p>
<!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

# Zen: Dec 31 pick absent at build start AND at the final check (log's last entry is Dec 30).
# Flagged carry: the Dec 30 box (Thich Nhat Hanh, tea) stands unchanged — no edit here.

banner='''<div class="banner" role="alert"><p><b>🚧 SR-88 — STILL CLOSED FROM PEDDLER HILL TO PICKETTS JCT; R-2 CHAIN CONTROL COOKS STATION TO PEDDLER VISTA.</b> Caltrans (reports as of <b>5:20 AM Thu Dec 31</b>) lists SR-88 <b>closed at Peddler Hill Summit (Amador Co) due to snow</b>, <b>closed from 3.5 mi east of Silver Lake to Kirkwood (the Carson Spur) due to avalanche control</b>, and <b>closed from 2 mi east of Kirkwood to 5 mi west of Picketts Jct (Carson Pass) due to avalanche control</b>, with <b>chains required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from Cooks Station to Peddler Hill</b>; CHP&#8217;s standing posting carries <b>R-2 chain control from Cooks Station to Peddler Vista</b> and the closure from Peddler Vista to Picketts Junction. A closure applies regardless of vehicle or chains — do not travel SR-88 above Peddler Hill, the Carson Spur, or Carson Pass while they are closed. Sources: <a href="https://roads.dot.ca.gov/roadscell.php?roadnumber=88">Caltrans road report — SR-88</a> · <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>.</p><p><b>🌧️ FLOOD WATCH CONTINUES THROUGH LATE FRIDAY NIGHT — NWS Sacramento.</b> The <b>Flood Watch remains in effect through late Friday night, ending Sat Jan 2 at 4:00 AM</b> — issued 2:46 PM Wed Dec 30 — for the Motherlode, including the Fiddletown area: <b>flooding caused by excessive rainfall remains possible</b>. Excessive runoff may flood rivers, creeks, streams and low-lying locations; creeks and streams may rise out of their banks and low-water crossings may be flooded. It is the only alert in force for the Fiddletown point this morning. Source: <a href="https://api.weather.gov/alerts/active?point=38.5035,-120.7574">NWS alerts — Fiddletown point</a>.</p><p><b>🚧 CHP 5:14 AM — SLIDE IN SR-49&#8217;S SOUTHBOUND LANE AT DEPOT RD.</b> The CHP Stockton board (updated <b>5:22 AM today</b>) carries a <b>slide in the southbound lane of SR-49 at Depot Rd</b> in the Amador area — the northbound lane is open, the item has been reclassified to Provide Traffic Control, and Caltrans&#8217; 5:20 AM SR-49 report posts no restriction for the central stretch. Slow down and expect a crew at the scene. Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>.</p><p class="meta">Updated 5:30 AM PT, Thu Dec 31, 2026</p></div>'''
html=replace_block(html,"safety-banner",banner)

safety='''
    <div class="item"><p><b>The Flood Watch stands through late Friday night — the only alert in force this morning.</b> NWS Sacramento&#8217;s <b>Flood Watch</b> (issued <b>2:46 PM yesterday</b>) runs <b>through late Friday night, ending Sat Jan 2 at 4:00 AM</b>: flooding caused by excessive rainfall remains possible — excessive runoff may flood rivers, creeks, streams and low-lying and flood-prone locations, creeks and streams may rise out of their banks, low-water crossings may be flooded, and storm drains and ditches may clog with debris. No Flood Warning, Flood Advisory, Winter Storm or Red Flag alert stands for the Fiddletown point this morning. The safety banner at the top of this page carries the watch in full. <b>Today:</b> rain, high near 48 falling to about 46 in the afternoon, south-southeast wind 5 to 13 mph gusting to 26, precipitation chance 100%, three quarters to one inch of new rain possible. <b>Tonight:</b> rain likely, low near 39 rising to about 42 overnight, chance 60%.</p><p class="meta">Source: National Weather Service Sacramento — Flood Watch issued 2:46 PM PT, Dec 30 (in effect through Sat Jan 2, 4:00 AM) · NWS alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 5:28 AM PT, Dec 31</p></div>
    <div class="item"><p><b>Roads — SR-88 is CLOSED at Peddler Hill, on the Carson Spur and over Carson Pass; a slide sits in SR-49&#8217;s southbound lane at Depot Rd.</b> Caltrans&#8217; <b>5:20 AM</b> report lists SR-88 <b>closed at Peddler Hill Summit (Amador Co) due to snow</b>, <b>closed from 3.5 mi east of Silver Lake to Kirkwood (the Carson Spur) due to avalanche control</b>, and <b>closed from 2 mi east of Kirkwood to 5 mi west of Picketts Jct (Carson Pass) due to avalanche control</b>, with <b>chains required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from Cooks Station to Peddler Hill</b> on the open stretch; CHP&#8217;s standing posting puts <b>R-2 chain control from Cooks Station to Peddler Vista</b>. On <b>SR-49</b>, CHP carries the <b>Depot Rd slide in the southbound lane</b> (5:14 AM; northbound lane open, traffic control being provided) while Caltrans posts <b>no restriction for SR-49&#8217;s central stretch</b>. <b>SR-26 carries no traffic restrictions</b> — it reopened yesterday evening — and SR-124 and SR-104 likewise read clear. Over the crest, the 21-crossing table below stands as refreshed yesterday evening, with the SR-88 row re-read this morning: <b>nine crossings closed, eight carrying chain control, two open, and two Nevada-side crossings marked check before you go</b>.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-49 &amp; SR-26, checked 5:20–5:21 AM PT, Dec 31 (5:18 AM safety poll read) · CHP CAD Traffic — Stockton center, read 5:18–5:24 AM PT, Dec 31</p></div>
    <div class="item"><p><b>CHP board — seven postings at the morning read; the SR-49 slide is the one new item in the beat.</b> The Stockton center&#8217;s board, updated <b>5:22:07 AM</b>, lists <b>seven incidents</b>. In the Amador area: the standing chain-control posting (No. 0161) for SR-88 — R-2 Cooks Station to Peddler Vista, closed Peddler Vista to Picketts Junction — and the new <b>No. 0044 (5:14 AM), SR-49 / Depot Rd: a slide in the southbound lane, the northbound lane open</b>, reclassified to Provide Traffic Control with the CHP office notified at 5:20 AM. The board&#8217;s other postings are outside the beat (Stockton, Tracy, San Andreas, and a collision on SR-88 at E Eight Mile Rd in the Stockton area). Nothing stands in Fiddletown, Plymouth, Jackson or Sutter Creek, and there are no fire or evacuation items.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:18–5:24 AM PT, Dec 31 (board updated 5:22:07 AM, 7 incidents listed)</p></div>
    <div class="item"><p><b>Weather — rain today and tonight, a wet New Year&#8217;s Day, and a brief Saturday clearing.</b> <b>Today:</b> rain, high near 48 falling to about 46, gusts to 26 mph, precipitation chance 100%, three quarters to one inch of new rain possible. <b>Tonight:</b> rain likely, low near 39 rising to about 42, chance 60%. <b>Friday (New Year&#8217;s Day):</b> a chance of rain after 10 AM, high near 48, chance about 50%. Saturday turns mostly sunny after a slight morning chance, then rain returns Saturday night and Sunday.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 5:28 AM PT, Dec 31</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> CAL FIRE&#8217;s active-incident feed returned no active incidents this morning — none in Amador County — and Watch Duty&#8217;s area view showed only a scheduled prescribed burn (excluded). No fire incident in the beat appears on the CHP board. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CAL FIRE active incidents + Watch Duty area view, checked ~5:23 AM PT, Dec 31 · CHP CAD Traffic — Stockton center, read 5:18–5:24 AM PT, Dec 31</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('hidden_files/morning-2026-12-31-events.json')) if e.get('slug')}
def esc(t):
    return (t or '').replace('&','&amp;').replace('’','&#8217;').replace('‘','&#8216;').replace('“','&#8220;').replace('”','&#8221;').replace('–','&#8211;')
def fmt_time(t):
    if not t: return "All day"
    t=str(t).strip()
    if 'AM' in t or 'PM' in t: return esc(t.replace(':00 ',' '))
    if ':' not in t: return esc(t)
    h=int(t[:2]); m=t[3:5]; ap="AM" if h<12 else "PM"; h12=h%12 or 12
    return f"{h12}:{m} {ap}"
def card(e):
    slug=e.get('slug'); name=esc(e['name']); venue=esc(e['location']); host=esc(e.get('host_org') or 'host not named in the record')
    desc=esc((e.get('short_description') or e.get('description') or '').strip())
    if len(desc)>260: desc=desc[:257].rsplit(' ',1)[0]+'…'
    time=fmt_time(e.get('start_time'))
    mq=venue.replace(' ','+').replace(',','%2C').replace('&','%26')
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 31 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>Thursday in the foothills — New Year&#8217;s Eve.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (553 published rows read this morning). Five dated events stand in the beat today, from Pine Grove&#8217;s afternoon European New Year to the year&#8217;s last music in Drytown, and the season-long light displays close their season tonight.</p>\n'
cards=today_intro
for slug in ["european-new-year-2026","hotel-sutter-new-years-eve-2026","new-years-grand-opening-outlier-salon-2026","new-years-eve-tropicali-two-truckaderos-2026","taste-new-years-eve-dinner-2026","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026","miracle-on-main-hotel-sutter-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Fri Jan 1:</b> no dated event in the beat stands in the database for New Year&#8217;s Day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 31</p></div>
    <div class="item"><p><b>Sat Jan 2:</b> <b>First Weekends at Fraser Family Vineyards</b>, Plymouth, 11:00 AM — the winery&#8217;s first-weekend pouring opens the year, running through Sun Jan 3.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 31</p></div>
    <div class="item"><p><b>Sun Jan 3:</b> <b>First Weekends at Fraser Family Vineyards</b> closes its weekend, Plymouth, 11:00 AM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 31</p></div>
    <div class="item"><p><b>Mon Jan 4:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 31</p></div>
    <div class="item"><p><b>Tue Jan 5:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 31</p></div>
    <div class="item"><p><b>Wed Jan 6:</b> <b>The Loved Ones</b>, Feist Wines at the Drytown Social Club, Drytown, 7:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 31</p></div>
    <div class="item"><p><b>Thu Jan 7:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 31</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. This morning&#8217;s standing news is the rain itself — the Flood Watch through late Friday night — SR-88&#8217;s closures above Peddler Hill, and the slide in SR-49&#8217;s southbound lane at Depot Rd, all covered above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 31</p></div>
  '''
html=replace_block(html,"community-wire",wire)

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>New Year&#8217;s Eve at Feist Wines, Drytown — tonight, Thu Dec 31, 7:00 PM:</b> The Tropicali Two and The Truckaderos see the year out at the Drytown Social Club. (In Today in the Foothills, above; the winery desk flags it here as the night&#8217;s pouring event — in the rain, call ahead.)</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 31</p></div>
    <div class="item"><p><b>First Weekends at Fraser Family Vineyards, Plymouth — Sat Jan 2–Sun Jan 3, 11:00 AM:</b> the Bell Road winery opens its first-weekend pouring for the year. (In The Week Ahead, above.)</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 31</p></div>
    <div class="item"><p><b>C.G. Di Arie, Shenandoah School Road:</b> the tasting room is <b>closed New Year&#8217;s Day (Fri Jan 1)</b>, a Friday it would normally pour; it pours again Jan 2–3. (Regular pattern: Fri–Mon, 11 AM–4:30 PM.)</p><p class="meta">Source: hours posted at the winery, photographed Dec 24 &#183; also on the winery&#8217;s Places record</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

history='''
    <div class="hist-hl"><p>⭐ <b>1863: highwaymen on the Carson grade, on the year&#8217;s last day.</b> The desk dug the record back to 1848, as it does every morning, and today the find is the Mother Lode&#8217;s own: the chronology in Thompson &amp; West&#8217;s <i>History of Amador County</i> (1881) records for <b>December 31</b> of that year that <b>two teamsters were robbed of five hundred dollars by highwaymen on the Carson grade</b> — the wagon road over the Sierra that SR-88 follows today, and a reminder that the year-end road over the crest was worth watching in 1863 for reasons beyond snow. The same chronology page notes thieves plentiful around Jackson that season.</p></div>
    <p><b>1879 — Edison lights Menlo Park (Dec 31)</b> — Thomas Edison gives the first public demonstration of his incandescent lighting system, illuminating his laboratory and its street in Menlo Park, New Jersey; special trains bring the crowds.</p>
    <p><b>1907 — the first Times Square ball drop (Dec 31)</b> — a 700-pound iron-and-wood ball lit by 100 bulbs is lowered atop One Times Square at midnight to welcome 1908, starting the New Year&#8217;s Eve tradition tonight&#8217;s foothills celebrations echo more quietly.</p>
    <p><b>1999 — the Panama Canal changes hands (Dec 31)</b> — at noon, Panama time, the United States transfers full control of the Panama Canal to Panama under the 1977 Torrijos–Carter Treaties, ending nearly a century of American administration.</p>
    <p><b>1999 — Yeltsin resigns (Dec 31)</b> — Russian president Boris Yeltsin unexpectedly resigns on television, and Prime Minister Vladimir Putin becomes acting president.</p>
    <p class="meta" style="margin-top:8px">Sources: Thompson &amp; West, <i>History of Amador County, California</i> (1881), chronology (Carson grade robbery, Dec 31, 1863) · standard references (Edison demonstration, Dec 31, 1879; first Times Square ball drop, Dec 31, 1907; Panama Canal transfer and Yeltsin resignation, Dec 31, 1999) · Checked Dec 31, 2026 · Staged in history/2026-12-31.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 30</h2>','<h2>📜 This Day in History — Dec 31</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 46 · Thu Dec 31, 2026</p>
    <h3 style="margin:4px 0 6px">Moore Mine — Jackson, Amador County</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Founded and active in the 1880&#8217;s. 10 stamp mill and a 640&#8217; shaft. Re-opened 1921 till 1929. 20 stamp mill and a 2,291&#8217; incline shaft. Tailing dam north to Raley&#8217;s. Produced $564,624 in gold. Nearby Mines: South Jackson, Fern, Kearsling, Hubbard, Aetna and Anita. Vein and mines continue southwest to Middle Bar. Moore Site west on Fuller Lane. Erected 2004 by Amador County Sesquicentennial Commission.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.337883,-120.760717&amp;q=Moore+Mine">At the intersection of Fuller Lane and California Highway 49, on the left when traveling west on Fuller Lane, Jackson</a> — the Moore Mine&#8217;s own ground, west on Fuller Lane.</p>
    <p>The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/moore-mine.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=44582">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-31.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the south at 8 PM, Jupiter rising in the east late in the evening, the waning crescent Moon rising at 1:58 AM"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the south at 8 PM, about 43° up, riding into the southwest all evening. Jupiter rises in the east late in the evening, and Mars follows it up around 10 PM, low in the east. The Moon, a waning crescent 39% lit, rises at 1:58 AM.</p>
    <p>🌘 <b>Moon:</b> waning crescent — about 39% lit. It rose at 12:53 AM this morning, sets at 11:54 AM today, and rises again at 1:58 AM tonight.</p>
    <p><b>Planets up:</b> Saturn takes the early evening, high in the south. Jupiter rises later in the evening and is brilliant before dawn; Mars comes up behind it, low in the east late. Venus and Mercury are not evening targets tonight.</p>
    <p><b>Notable:</b> the year turns under a thinning crescent — the dark early evening belongs to Saturn alone in a clear week; tonight the rain has other plans (below).</p>
    <p><b>Viewing note (honest):</b> tonight is <b>rain likely, low near 39, with a 60% chance of precipitation</b> (NWS) — a wet New Year&#8217;s Eve; no viewing is expected. The chart shows what would be up; the sky will not show it.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 31, 2026 · Staged in sky/2026-12-31.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:20 AM · Sunset 4:52 PM — a 9-hour-32-minute day, two minutes longer than the year&#8217;s shortest stretch.</p>
    <p>Moon: waning crescent — about 39% lit. It rose at 12:53 AM this morning, sets at 11:54 AM today and rises again at 1:58 AM tonight.</p>
    <p>📅 Thursday in the foothills — the last day of 2026. Today, Thu Dec 31, the foothills run on PST (standard time) until March. Ahead on the civic clock: the Flood Watch runs through late Friday night, New Year&#8217;s Eve is celebrated across the beat today — European New Year in Pine Grove at 1:30 PM, Hotel Sutter and Sutter Creek this evening, two bands at Feist Wines in Drytown at 7 PM — and New Year&#8217;s Day falls tomorrow, Fri Jan 1.</p>
    <p>Day 365 of 2026 · 0 days left in the year — the year closes tonight</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''<!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/duke-ellington/39525">Duke Ellington</a> — <a href="https://music.apple.com/us/album/money-jungle/724777639"><i>Money Jungle</i></a> (1963)</b></p>
    <p>A Thursday record back at piano-trio home base — Ellington at the piano with Charles Mingus and Max Roach, three leaders as equals, on &#8220;Money Jungle,&#8221; &#8220;Fleurette Africaine,&#8221; &#8220;Caravan&#8221; and &#8220;Solitude.&#8221; Blues, swing and melody first, with a little fire underneath to close out the year; Ellington&#8217;s piano will glow.</p>
    <p class="meta">Music Buddy's pick for Thursday, December 31, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->'''
html=sub(r'<!-- ALBUM:BEGIN.*?<!-- ALBUM:END -->',album,html,flags=re.S,label="album")

# Sierra passes — rows refreshed Wed Dec 30 evening; SR-88/Carson row re-read Thu Dec 31 5:20 AM.
s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=blk.replace('5:27–5:28 PM today','5:27–5:28 PM Wed Dec 30')
blk=blk.replace('no fresher county read this evening','no fresher county read Wed Dec 30 evening')
blk=blk.replace('no fresher NDOT read could be obtained this evening','no fresher NDOT read could be obtained Wed Dec 30 evening')
blk=blk.replace('today&#8217;s SR-89 central report','Wed Dec 30&#8217;s SR-89 central report')
blk=sub(r'<p>The crest.*?</p>','<p>The crest holds its evening shape into the year&#8217;s last morning: <b>nine crossings are closed, eight carry chain control, two read open, and two are marked check before you go</b>. <b>SR-88 is closed at Peddler Hill Summit, on the Carson Spur and over Carson Pass</b> — re-read at <b>5:20 AM today</b> (Caltrans), with chains required from Cooks Station to Peddler Hill on the open stretch and CHP&#8217;s R-2 line from Cooks Station to Peddler Vista — and <b>US-50 over Echo Summit is closed from Pollock Pines to Meyers</b>. <b>I-80 over Donner Summit carries chain control</b>, as do Morgan Summit, Fredonyer Pass, Yuba Pass, Little Truckee Summit, Luther Pass, Brockway Summit and Conway Summit. <b>SR-70 over Beckwourth Pass reads open</b> on yesterday evening&#8217;s read. SR-89 is also closed for snow from Emerald Bay to Bliss Park, on Tahoe&#8217;s west shore. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way. The rows below were refreshed from yesterday evening&#8217;s (Wed Dec 30, 5:19–5:28 PM) Caltrans reads of every California crossing route, with the SR-88 row re-read this morning. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
carson_new='<b>Closed</b> — SR-88 is closed at Peddler Hill Summit due to snow, closed from 3.5 mi east of Silver Lake to Kirkwood (the Carson Spur) due to avalanche control, and closed from 2 mi east of Kirkwood to 5 mi west of Picketts Jct (Carson Pass) due to avalanche control (Caltrans, 5:20 AM today); chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from Cooks Station to Peddler Hill on the stretches that are open, and CHP&#8217;s standing posting puts R-2 chain control from Cooks Station to Peddler Vista with the closure from Peddler Vista to Picketts Junction'
blk,nc=re.subn(r'(<tr><td><b>Carson Pass</b>.*?<td>SR-88</td><td>)(.*?)(</td></tr>)',lambda m: m.group(1)+carson_new+m.group(3),blk,count=1,flags=re.S)
if nc==0: raise SystemExit("carson row not found")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Wed Dec 30, 2026, 5:19–5:28 PM PT for the Evening Edition, with SR-88 re-read Thu Dec 31, 2026, 5:20 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 5:18–5:24 AM today (seven incidents, one of them the standing chain-control posting) · Nevada 511 could not be freshly read — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> I tried to write with a broken pencil this morning\. …It was pointless\.</p>','<p><b>Today’s joke:</b> Why do melons have fancy weddings? …Because they cantaloupe.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday’s riddle: What belongs to you, but everyone else uses it more\? — Answer: Your name\.</b></p>','<p><b>Yesterday’s riddle: I follow you all the time and copy your every move, but you can&#8217;t touch me or catch me. What am I? — Answer: Your shadow.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> I follow you all the time and copy your every move, but you can&#8217;t touch me or catch me\. What am I\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What is always in front of you but can&#8217;t be seen?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
