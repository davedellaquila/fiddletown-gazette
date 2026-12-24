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

html=sub(r'<meta name="fg-edition" content="2026-12-23-evening">','<meta name="fg-edition" content="2026-12-24-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 5:30 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Thursday, December 24, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ⛈️ Winter Storm Warning for the Sierra above 4,000 ft, Thu 4 PM–Sun 10 AM — 1 to 3 ft of snow above 5,000 ft; Christmas Eve in the foothills mostly cloudy, high near 52, rain tonight; every crest crossing runs clear of chains this morning (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Christmas Eve in the foothills: the crest stands wide open this morning — not one chain control on any crossing — and the Winter Storm Warning takes hold at 4 PM, so today is the crossing day <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Christmas Eve opens mild and mostly cloudy in the foothills, the Sierra passes stand at their easiest of the season — and the storm that has been on the horizon all week arrives this afternoon. Cross today, early; be home before the snow line drops.</p>
<ul class="lead-board">
<li><b>Roads —</b> Caltrans&#8217; 5:28–5:29 AM reports carry no restriction on SR-49, SR-88, SR-124, SR-104 or SR-26 in the beat. SR-88 over Carson Pass has come off chain control entirely — the whole crest runs clear of chains this morning.</li>
<li><b>Weather —</b> No alert stands for the Fiddletown point. Today mostly cloudy, high near 52; tonight rain, low near 41, gusts to 28 mph. The Sierra above 4,000 feet is under a <b>Winter Storm Warning from 4 PM today through Sunday 10 AM</b> — 1 to 3 feet of snow above 5,000 feet.</li>
<li><b>CHP —</b> The Stockton board (updated 5:29 AM) is empty — zero incidents listed, nothing in the beat, no chain-control postings. Last night&#8217;s SR-88 / Cedar Heights fire report no longer stands on the board.</li>
<li><b>Chains —</b> Chain control survives on only three crossings this morning — Little Truckee Summit, Brockway Summit and Luther Pass — plus the open lower stretches of SR-4 and SR-108 below their winter closures. I-80, US-50, SR-70, SR-49 at Yuba and SR-88 at Carson all run clear.</li>
<li><b>Still ahead today —</b> From the events database below: the Christmas Eve Service at Fiddletown Community Church at 2:00 PM, and KVGC&#8217;s student radio production of <i>A Christmas Carol</i> at 6:00 PM; Jackson&#8217;s light displays and Sutter Creek&#8217;s Miracle on Main carry the night.</li>
<li><b>Tonight —</b> The Moon is essentially full — a waning gibbous, 99% lit — rising at 5:42 PM; Saturn rides the southwest early, but rain arriving after 8 PM makes tonight&#8217;s sky mostly a rumor.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]
# Zen: NO Dec 24 pick in zen-quotes-used.md at build start (log ends Dec 23) — carry Dec 23 saying forward; weekday wording updated; flagged in report + catch-up job created.
html=sub(r'A Wednesday saying, and a settling one\.','A Thursday saying, and a settling one — carried over for Christmas Eve.',html,label="zen weekday")

safety='''
    <div class="item"><p><b>Winter Storm Warning — in force for the Sierra above 4,000 feet from 4 PM today through Sunday 10 AM; cross the crest this morning, not tonight.</b> The National Weather Service Sacramento upgraded the watch to a <b>warning</b> (issued <b>9:22 AM Wed Dec 23</b>): total snow accumulations of <b>1 to 3 feet above 5,000 feet and up to 1 foot between 4,000 and 5,000 feet</b> through Sunday morning, minor accumulations possible down to 3,500 feet, southwest winds gusting as high as <b>60 mph</b>, snowfall rates of 1 to 2 inches per hour at times, and travel very difficult to impossible at times over the holiday. A companion Reno warning/watch package covers the Tahoe side. <b>Fiddletown itself carries no alert</b> — the foothill picture is a mostly cloudy Christmas Eve, high near 52, with rain tonight (100% in the current forecast). The desk updates this item every edition while the storm develops.</p><p class="meta">Source: National Weather Service Sacramento — Winter Storm Warning, issued 9:22 AM PT, Dec 23 (in force Thu Dec 24, 4:00 PM – Sun Dec 27, 10:00 AM PT) · NWS Reno — Winter Storm Watch / Winter Weather Advisory for the Tahoe area, issued 2:03 AM PT, Dec 24 · NWS alerts for the Fiddletown point (grid STO 66,60), checked 5:28 AM PT, Dec 24</p></div>
    <div class="item"><p><b>Roads — the crest runs clear of chains this morning: SR-88, I-80, US-50, SR-70 and SR-49 at Yuba all report no restrictions; chain control stands on only three crossings.</b> Caltrans&#8217; 5:28–5:29 AM reports: <b>SR-88</b> reports no traffic restrictions — Carson Pass is off chain control; <b>I-80</b> over Donner Summit carries no chain control (only the standing westbound truck brake check west of Nyack); <b>US-50</b> carries no chain control over Echo Summit; <b>SR-70</b> and <b>SR-44</b> report no restrictions, and <b>SR-49</b> reports none in either its central or northern stretch, so Yuba Pass is clear. Chain control remains on <b>SR-89</b> (Bliss State Park to Truckee, and the Luther Pass stretch), <b>SR-267</b> (Kings Beach to I-80) and the open lower stretches of <b>SR-4</b> and <b>SR-108</b> below their winter closures. SR-49, SR-124, SR-104 and SR-26 carry no restriction in the beat. The full 21-crossing table stands below: <b>seven crossings closed for the winter, three carrying chain control, eight fully open, Mount Rose open on its last fresh read, and two Nevada-side crossings marked check before you go</b> — and every one of those open crossings sits under this afternoon&#8217;s warning.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 5:28–5:29 AM PT, Dec 24 · CHP CAD Traffic — Stockton center, read 5:29 AM PT, Dec 24</p></div>
    <div class="item"><p><b>CHP board — empty at the morning read.</b> The Stockton center&#8217;s board, updated <b>5:29:01 AM</b>, lists <b>zero incidents</b>: nothing in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Drytown or Volcano, nothing on SR-49, SR-88, SR-124, SR-104 or SR-16 in the beat, and no chain-control postings. Last night&#8217;s reported hillside fire at SR-88 / Cedar Heights Dr (logged 6:18 PM Dec 23 and transferred to CAL FIRE Camino) no longer stands on the board; the desk reports the board as it reads and claims nothing beyond it.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:29 AM PT, Dec 24 (board updated 5:29:01 AM, 0 incidents listed)</p></div>
    <div class="item"><p><b>Weather — no alert in effect for the Fiddletown point; a mostly cloudy Christmas Eve, high near 52, rain tonight.</b> At the morning check (5:28 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b> — the Winter Storm Warning above covers the Sierra crest. <b>Today:</b> mostly cloudy, high near 52 falling to about 48 in the afternoon, southeast wind 3 to 7 mph gusting to 18, a slight chance of rain. <b>Tonight:</b> rain, low near 41, southeast wind 9 to 15 mph gusting to 28 — three quarters of an inch or more possible. <b>Christmas Day:</b> a chance of rain early, then mostly sunny, high near 52; rain returns Friday night and Saturday.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 5:28 AM PT, Dec 24</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 5:29 AM PT, Dec 24</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('hidden_files/morning-2026-12-24-events.json')) if e.get('slug')}
def esc(t):
    return (t or '').replace('&','&amp;').replace('’','&#8217;').replace('‘','&#8216;').replace('“','&#8220;').replace('”','&#8221;').replace('–','&#8211;')
def fmt_time(t):
    if not t: return "All day"
    t=str(t); h=int(t[:2]); m=t[3:5]; ap="AM" if h<12 else "PM"; h12=h%12 or 12
    return f"{h12}:{m} {ap}"
def card(e):
    slug=e.get('slug'); name=esc(e['name']); venue=esc(e['location']); host=esc(e.get('host_org') or 'host not named in the record')
    desc=esc((e.get('short_description') or e.get('description') or '').strip())
    if len(desc)>260: desc=desc[:257].rsplit(' ',1)[0]+'…'
    time=fmt_time(e.get('start_time'))
    mq=venue.replace(' ','+').replace(',','%2C').replace('&','%26')
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 24 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>Christmas Eve in the foothills.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (543 published rows read this morning). Two timed events stand in the beat today — the Christmas Eve Service in Fiddletown at 2:00 PM and KVGC&#8217;s student radio <i>A Christmas Carol</i> at 6:00 PM — and the season-long displays carry the night.</p>\n'
cards=today_intro
for slug in ["christmas-eve-service-fiddletown-community-church-2026","a-christmas-carol-student-radio-production-2026","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026","miracle-on-main-hotel-sutter-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Thu Dec 24 — Christmas Eve:</b> <b>Christmas Eve Service</b> at Fiddletown Community Church, 14474 Jibboom Street, Fiddletown, 2:00 PM · <b>A Christmas Carol — Student Radio Production</b> on KVGC 96.5 FM / 1340 AM, 6:00 PM · the season-long light displays run on.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 24</p></div>
    <div class="item"><p><b>Fri Dec 25 — Christmas Day:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 24</p></div>
    <div class="item"><p><b>Sat Dec 26:</b> <b>Community Observatory Public Viewing Night</b>, Placerville, 7:30 PM · the season-long light displays run on.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 24</p></div>
    <div class="item"><p><b>Sun Dec 27:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 24</p></div>
    <div class="item"><p><b>Mon Dec 28:</b> no dated event in the beat stands in the database for the day yet — Jackson&#8217;s season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 24</p></div>
    <div class="item"><p><b>Tue Dec 29:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · the season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 24</p></div>
    <div class="item"><p><b>Wed Dec 30:</b> <b>Amador All Stars</b> at Feist Wines, Drytown, 5:00 PM · the season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 24</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. The day&#8217;s standing news is the open crest, the warning that closes over it at 4 PM, and Christmas Eve itself — all covered above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 24</p></div>
  '''
html=replace_block(html,"community-wire",wire)

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>No winery event stands in the database for today</b> — the next one is Tapas Tuesday at Krissie Vineyards, Plymouth, Tue Dec 29 at 3:00 PM (in The Week Ahead, above).</p><p class="meta">Source: the winery desk · Checked Dec 24</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December; Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 24</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

christmas='''
    <p class="meta" style="margin-bottom:6px">THE SEASON BEYOND THE FOOTHILLS · THE OLD GOLD RUSH TOWNS, ONE LINE EACH · FROM THE GAZETTE&#8217;S EVENTS DATABASE</p>
    <p>The foothills&#8217; own celebrations stay in Today in the Foothills, above. This is the wider ring — how the Gold Rush towns down the Mother Lode and over the ridge are doing Christmas this year.</p>
    <p style="margin-top:6px"><b>The town celebrations wrapped Sun Dec 20</b> — Christmas Town Sonora, Miners Christmas at Columbia and Nevada City&#8217;s Victorian Christmas all closed their seasons with the weekend.</p>
    <p style="margin-top:6px"><b>From Fri Dec 4</b> · <a href="https://railtown1897.org/visit/events/polar"><b>Polar Express at Railtown 1897</b></a> — the Santa train out of Jamestown, 4:30 PM departures on select dates through the season.</p>
    <p style="margin-top:6px"><b>Nightly through Dec 31</b> · Jackson&#8217;s Tunnel of Lights and Great Christmas Light Show, and Sutter Creek&#8217;s Miracle on Main, carry the foothills&#8217; season — in Today in the Foothills, above.</p>
    <p class="meta" style="margin-top:8px">The full season, town by town, lives in the <a href="https://events.fiddletowngazette.com/">Gold Country events database →</a></p>
  '''
html=replace_block(html,"gold-country-christmas",christmas,tag="section")

history='''
    <div class="hist-hl"><p>⭐ <b>1818: &#8220;Silent Night&#8221; is sung for the first time, on Christmas Eve.</b> The desk dug the record back to 1848, as it does every morning; no Fiddletown or Amador item dated December 24 turned up, so today&#8217;s gold panel carries the season&#8217;s own find, said plainly. On <b>Christmas Eve, 1818</b>, in the church of St. Nicholas at <b>Oberndorf, Austria</b>, a young priest, Joseph Mohr, and the schoolmaster-organist Franz Xaver Gruber performed a new carol Mohr had written two years earlier and Gruber had set that day — <i>Stille Nacht</i>, &#8220;Silent Night.&#8221; It traveled the world by guitar and choir until it became the sound of this night everywhere, including a foothill church at 2 PM today.</p></div>
    <p><b>1968 — Apollo 8 reads Genesis from lunar orbit (Dec 24)</b> — on Christmas Eve, the Apollo 8 crew — the first humans to orbit the Moon — broadcast from lunar orbit, reading the opening of Genesis to what was then the largest television audience in history.</p>
    <p><b>1914 — The Christmas Truce begins (Dec 24)</b> — on Christmas Eve along parts of the Western Front, British and German soldiers leave the trenches, exchange gifts and sing carols across no man&#8217;s land.</p>
    <p><b>1955 — NORAD&#8217;s Santa watch begins by accident (Dec 24)</b> — a Colorado Springs newspaper ad misprints Santa&#8217;s phone number as the Continental Air Defense Command&#8217;s hotline; the officers on duty play along, and the Santa-tracking tradition is born.</p>
    <p><b>1871 — <i>Aida</i> premieres in Cairo (Dec 24)</b> — Verdi&#8217;s <i>Aida</i> receives its first performance at the Khedivial Opera House in Cairo on Christmas Eve.</p>
    <p class="meta" style="margin-top:8px">Sources: Britannica · Silent Night Association, Oberndorf (first performance, Dec 24, 1818) · NASA (Apollo 8 Christmas Eve broadcast, Dec 24, 1968) · Imperial War Museums (Christmas Truce, 1914) · NORAD (Santa tracking origin, 1955) · on-this-day entries (Dec 24) · Checked Dec 24, 2026 · Staged in history/2026-12-24.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 23</h2>','<h2>📜 This Day in History — Dec 24</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 39 · Thu Dec 24, 2026</p>
    <h3 style="margin:4px 0 6px">Carson Trail — Pleasant Valley</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;We reached what in our guide book was called &#8216;Pleasant Valley Gold Mines&#8217;; where we found two or three tents, and a few men with their gold-washing pans.&#8221; — Sarah Royce, Oct 24, 1849. Erected 2005 by Trails West, Inc. (Marker CR-63.)</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.682950,-120.662683&amp;q=Carson+Trail+Pleasant+Valley">On Pleasant Valley Road, Placerville</a> — on the right when traveling east, on the perimeter of the Pleasant Valley Square parking lot. A Trails West marker in El Dorado County.</p>
    <p>Sarah Royce crossed with the emigrant trains of 1849 and wrote it down plainly: a guidebook name, two or three tents, and men at their pans. Her son Josiah Royce grew up to be California&#8217;s philosopher; her journal remains one of the clearest windows on the trail the Carson route carried over the Sierra — the same crossing SR-88 follows today, open and clear this Christmas Eve morning. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/carson-trail-pleasant-valley.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=210982">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-24.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn in the southwest at 8 PM, the essentially full Moon rising in the east"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — in the southwest at 8 PM, up all evening. The Moon, essentially full, rises at 5:42 PM in the east.</p>
    <p>🌕 <b>Moon:</b> waning gibbous — about 99% lit, essentially full. It rises at 5:42 PM today and rides most of the night, setting at 8:11 AM tomorrow.</p>
    <p><b>Planets up:</b> Saturn takes the early evening in the southwest. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable:</b> the full Moon stands over Christmas Eve; the Ursid meteors are washed out by its light.</p>
    <p><b>Viewing note (honest):</b> tonight brings <b>rain, low near 41, with gusts to 28 mph</b> — the sky is a closed book tonight; catch Saturn in any early gap before the rain sets in, and take the Moon on faith behind the clouds.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 24, 2026 · Staged in sky/2026-12-24.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:18 AM · Sunset 4:47 PM — a 9-hour-28-minute day, a minute shorter than yesterday on paper as the sun&#8217;s turn rounds the corner; the lengthening resumes in earnest from here.</p>
    <p>Moon: waning gibbous — about 99% lit, essentially full. It rises at 5:42 PM today and rides most of the night, setting at 8:11 AM tomorrow.</p>
    <p>📅 Christmas Eve in the foothills. Today, Thu Dec 24, the foothills run on PST (standard time) until March. Ahead on the civic clock: the Fiddletown Community Church Christmas Eve service is at 2 PM today, the Winter Storm Warning takes hold over the Sierra at 4 PM, and Christmas Day falls tomorrow, Friday.</p>
    <p>Day 358 of 2026 · 7 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest is at its easiest of the day this evening:.*?</p>','<p>The crest is at its easiest of the season this morning: <b>seven crossings are closed for the winter, three carry chain control, eight read fully open, Mount Rose stands open on its last fresh read, and two are marked check before you go</b> — and the Winter Storm Warning takes hold over all of it at 4 PM today. <b>SR-88 over Carson Pass carries no restrictions at all</b> this morning (Caltrans, 5:28 AM today) — no chain control from the foothills to the junction. <b>I-80 over Donner Summit runs clear of chains</b> — only the westbound truck brake check west of Nyack — <b>US-50 over Echo Summit carries no chain control</b>, and SR-70, SR-49 at Yuba Pass and US-395 at Conway Summit all read open. Chain control stands only at Little Truckee Summit, Brockway Summit and Luther Pass, plus the open lower stretches of SR-4 and SR-108 below their winter closures. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 5:28–5:29 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
rows={
"Morgan Summit":"<b>Open</b> — no chain line stands in this morning&#8217;s SR-36 or SR-44 reports (Caltrans, 5:29 AM today); no chain line stands over the summit at this morning&#8217;s read",
"Fredonyer Pass":"<b>Open</b> — SR-44 reports no traffic restrictions this morning (Caltrans, 5:29 AM today)",
"Beckwourth Pass":"<b>Open</b> — SR-70 reports no traffic restrictions this morning (Caltrans, 5:29 AM today)",
"Yuba Pass":"<b>Open</b> — SR-49 reports no traffic restrictions in its northern stretch this morning (Caltrans, 5:29 AM today); SR-49&#8217;s foothill stretch in the beat is clear",
"Little Truckee Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-89 from Bliss State Park to Truckee, and chains or snow tires are required from Graeagle to the SR-70 junction (Caltrans, 5:29 AM today)",
"Donner Summit":"<b>Open</b> — I-80 carries no chain control this morning; the only standing item is the westbound truck brake check 0.5 mi west of Nyack (Caltrans, 5:29 AM today)",
"Donner Pass":"<b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)",
"Mount Rose Summit":"<b>Open</b> — last fresh read Fri Dec 11, 12:11 PM (Nevada 511): open, no chain control on SR-431; no fresher NDOT read could be obtained this morning, so the row carries that read with its time stated",
"Brockway Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-267 from Kings Beach to the I-80 junction (Caltrans, 5:29 AM today)",
"Spooner Summit":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Thu Dec 24; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit",
"Daggett Pass":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Thu Dec 24; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted",
"Echo Summit":"<b>Open</b> — US-50 carries no chain control over Echo Summit this morning (Caltrans, 5:29 AM today); the report&#8217;s only Tahoe-basin item is a Sacramento connector closure on overnight hours, west of the beat",
"Luther Pass":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-89 from the Alpine/El Dorado county line to 2.7 mi south of the US-50 junction (Caltrans, 5:29 AM today)",
"Carson Pass":"<b>Open</b> — SR-88 reports no traffic restrictions this morning (Caltrans, 5:28 AM today): the route runs end to end without chain control, and the CHP board carries no chain-control posting",
"Monitor Pass":"<b>Closed</b> — for the winter (seasonal closure, carried with its basis stated: today&#8217;s SR-89 central report prints no line for the pass segment, and the pass stands in its winter closure between the SR-4 and US-395 junctions)",
"Ebbetts Pass":"<b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction (Caltrans, 5:29 AM today); chain control on the open stretch below — chains required except 4-wheel-drive with snow tires from 0.5 mi east of Camp Connell to the Mt Reba Turnoff (Caltrans)",
"Pacific Grade Summit":"<b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 5:29 AM today)",
"Devil&#8217;s Gate Pass":"<b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 (Caltrans, 5:29 AM today); below the closure, chains are required except 4-wheel-drive with snow tires from 1 mi west of Long Barn to 7.2 mi east of Strawberry, and on the Mono side chains or snow tires are required from 3.8 mi west of the US-395 junction to the junction itself",
"Sonora Pass":"<b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 5:29 AM today)",
"Conway Summit":"<b>Open</b> — US-395&#8217;s northern report carries no restrictions this morning (Caltrans, 5:29 AM today); the summit runs clear — the route&#8217;s only chain line today is far south, from 8 mi north of the SR-203 junction to the SR-158 south junction, below Mammoth",
"Tioga Pass":"<b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 5:29 AM today)",
}
for name,status in rows.items():
    pat=r'(<tr><td><b>'+re.escape(name)+r'</b>.*?<td>[^<]*</td><td>)(.*?)(</td></tr>)'
    blk,n=re.subn(pat, lambda m: m.group(1)+status+m.group(3), blk, count=1, flags=re.S)
    if n==0: raise SystemExit(f"pass row not found: {name}")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Wed Dec 23, 2026,.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Thu Dec 24, 2026, 5:28–5:29 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 5:29 AM today (board empty: zero incidents, no chain-control postings) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> What do you get when you cross a snowman with a vampire\? …Frostbite\.</p>','<p><b>Today’s joke:</b> What do Santa&#8217;s elves learn in school? …The elf-abet.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday’s riddle: What has thirteen hearts but no other organs\? — Answer: A deck of cards\.</b></p>','<p><b>Yesterday’s riddle: What has many keys but cannot open a single lock? — Answer: A piano.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What has many keys but cannot open a single lock\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What runs all around a backyard, yet never moves?</p>',html,label="riddle new")

# Email signup NEW badge removal (PUBLISHING.md: badge runs through Dec 23, 2026; remove the span only in the Dec 24 Morning build)
html=sub(r'(<h2>📬 Get the Gazette by email) <span class="gz-new">NEW</span>',r'\1',html,label="email NEW badge")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
