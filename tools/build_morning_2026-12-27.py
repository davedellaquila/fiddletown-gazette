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

html=sub(r'<meta name="fg-edition" content="2026-12-26-evening">','<meta name="fg-edition" content="2026-12-27-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 5:30 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Sunday, December 27, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ☀️ The storm has moved on — fog this morning, then sunny, high near 57 in the foothills; SR-88 has reopened over Carson Pass under R-2 chain control, and a High Wind Watch stands for Tue afternoon–Wed evening (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Sunday: the storm moves on — SR-88 reopens over Carson Pass under chains, the crest warnings expire, fog gives way to sun in the foothills, and a High Wind Watch is posted for Tuesday–Wednesday <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Sunday morning in the foothills, and the storm has let go. The road that closed yesterday afternoon is open again under chains, the crest warnings expired overnight, and down here the fog burns off to a sunny day — with the next weather already posted: a High Wind Watch for Tuesday afternoon through Wednesday evening.</p>
<ul class="lead-board">
<li><b>Roads —</b> Caltrans&#8217; 5:29 AM reports: <b>SR-88 has REOPENED over Carson Pass</b> — the closure is gone, and <b>chain control (R-2) stands from Dew Drop to 3.5 mi east of Woodfords</b>, with the Carson Spur open again per CHP. SR-49, SR-124, SR-104 and SR-26 carry no restriction in the beat; SR-16&#8217;s dense-fog advisory stands west of the beat.</li>
<li><b>Weather —</b> No warning stands for the Fiddletown point today. Areas of fog this morning, then sunny, high near 57 falling to about 50 in the afternoon. Tonight mostly clear, low near 42. Rain returns Monday afternoon (chance 100%). A <b>High Wind Watch</b> (NWS Sacramento, issued 1:28 AM today) covers the Motherlode and western Amador County from <b>Tuesday afternoon through Wednesday evening</b>: southeast winds 25 to 40 mph, gusts to 60 possible, on saturated soils — trees and power lines the concern. The backcountry Avalanche Warning expired at 5:30 AM this morning.</li>
<li><b>CHP —</b> The Stockton board (updated 5:30 AM) lists four postings — two chain-control postings for Amador/Calaveras (their detail notes confirm the Carson Spur is open), a no-injury collision at SR-88 / E Comstock Rd in the Stockton area, and foggy conditions in the Tracy area — none in the beat towns.</li>
<li><b>Chains —</b> Chain control now stands on <b>nine crossings</b> — Morgan Summit, Fredonyer Pass, Beckwourth Pass, Yuba Pass, Little Truckee Summit, Donner Summit, Luther Pass, Carson Pass and Conway Summit — plus the open lower stretches of SR-4 and SR-108 below their winter closures. Echo Summit and Brockway Summit read open.</li>
<li><b>Still ahead today —</b> From the events database below: no timed event stands in the beat today — the season-long light displays (Jackson&#8217;s Tunnel of Lights and Great Christmas Light Show, Sutter Creek&#8217;s Miracle on Main) carry the day, and C.G. Di Arie pours its last holiday session in the Shenandoah Valley, 11 AM–4:30 PM.</li>
<li><b>Tonight —</b> The Moon is a waning gibbous, 80% lit, rising at 9:33 PM; Saturn rides high in the southwest early under a mostly clear sky, and Jupiter rises about 8:50 PM — a genuinely good viewing night after the storm.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

# Zen: Dec 27 pick absent at build start (checked zen-quotes-used.md; last entry Dec 26).
# Carry Dec 26 saying with Sunday wording; flagged in report + catch-up job.
html=sub(r'A Saturday saying, and a plain one\.','A Sunday saying, and a plain one — carried over for this morning.',html,label="zen weekday")
html=sub(r'On the slow day after Christmas, with rain at the windows and the storm keeping the passes chained, it is a gentle discipline','On a quiet Sunday, with fog in the hollows and the passes still chained, it is a gentle discipline',html,label="zen seasonal")

safety='''
    <div class="item"><p><b>SR-88 has REOPENED over Carson Pass — chain control (R-2) stands, and the Carson Spur is open again.</b> Yesterday afternoon&#8217;s closure is gone: Caltrans&#8217; 5:29 AM report carries <b>no SR-88 closure</b>, and chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels from <b>Dew Drop (Amador Co) to 3.5 mi east of Woodfords (Alpine Co)</b> — the R-2 requirement, over Carson Pass itself. CHP&#8217;s chain-control detail notes, updated 4:33–4:42 AM, read &#8220;SPUR IS OPEN&#8221; for the Carson Spur. <b>I-80 over Donner Summit is open under chain control</b> (R-2, Nyack to the Nevada line, trucks screened for maximum chains), and <b>US-50 over Echo Summit reads open</b> with no restrictions. In the beat, SR-49, SR-124, SR-104 and SR-26 carry no restriction; SR-16&#8217;s dense-fog advisory stands on its northern stretch, west of the beat. The full 21-crossing table stands below: <b>seven crossings closed for the winter, nine carrying chain control, two fully open, Mount Rose open on its last fresh read, and two Nevada-side crossings marked check before you go</b>.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 5:29 AM PT, Dec 27 · CHP CAD Traffic — Stockton center, read 5:30 AM PT, Dec 27 (chain-control detail notes, 4:33–4:42 AM)</p></div>
    <div class="item"><p><b>High Wind Watch — posted for Tuesday afternoon through Wednesday evening, on saturated ground.</b> NWS Sacramento&#8217;s watch (issued <b>1:28 AM today</b>) covers the Motherlode between 1,000 and 3,000 feet and western Amador County, including the Fiddletown area, from <b>Tuesday afternoon, Dec 29, through Wednesday evening, Dec 30</b>: <b>southeast winds 25 to 40 mph with gusts up to 60 mph possible</b>, strongest Tuesday night into midday Wednesday. Damaging winds with saturated soils could blow down trees and power lines; widespread power outages are possible, unsecured holiday decorations are at risk, and travel could be difficult for high-profile vehicles. NWS notes an upgrade to a High Wind Warning is possible — the desk updates this item every edition while it develops.</p><p class="meta">Source: National Weather Service Sacramento — High Wind Watch issued 1:28 AM PT, Dec 27 (in effect Tue Dec 29 afternoon – Wed Dec 30 evening) · NWS alerts for the Fiddletown point (grid STO 66,60), checked 5:29 AM PT, Dec 27</p></div>
    <div class="item"><p><b>CHP board — four postings at the morning read; none stands in the beat towns.</b> The Stockton center&#8217;s board, updated <b>5:30:14 AM</b>, lists <b>four incidents</b>: two chain-control postings for Amador/Calaveras (4:39 AM today and 8:33 AM yesterday — the standing chain lines, whose detail notes confirm the Carson Spur is open), a no-injury collision at <a href="https://maps.apple.com/?q=SR-88+%2F+E+Comstock+Rd">SR-88 / E Comstock Rd</a> in the Stockton area (4:18 AM), and foggy conditions in the Tracy area (10:38 PM last night). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Drytown or Volcano, and nothing stands on SR-49, SR-124, SR-104 or SR-26 in the beat.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:30 AM PT, Dec 27 (board updated 5:30:14 AM, 4 incidents listed)</p></div>
    <div class="item"><p><b>Weather — the crest warnings have expired; fog this morning, then sun, and rain returns Monday.</b> The Winter Storm Warnings ran out at 10 PM last night and the Sierra Avalanche Center&#8217;s Backcountry Avalanche Warning expired at <b>5:30 AM this morning</b> — no alert stands for the Sierra crest or the Fiddletown point at the morning check beyond the High Wind Watch above, which begins Tuesday. <b>Today:</b> areas of fog before 8 AM, then sunny, high near 57 falling to about 50 in the afternoon, light southeast wind. <b>Tonight:</b> mostly clear, low near 42. <b>Monday:</b> mostly cloudy, then rain after 2 PM, high near 57, precipitation chance 100% — the next system arrives on schedule.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 5:29 AM PT, Dec 27</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 5:30 AM PT, Dec 27</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('hidden_files/morning-2026-12-27-events.json')) if e.get('slug')}
def esc(t):
    return (t or '').replace('&','&amp;').replace('’','&#8217;').replace('‘','&#8216;').replace('“','&#8220;').replace('”','&#8221;').replace('–','&#8211;')
def fmt_time(t):
    if not t: return "All day"
    t=str(t)
    if ':' not in t: return esc(t)
    h=int(t[:2]); m=t[3:5]; ap="AM" if h<12 else "PM"; h12=h%12 or 12
    return f"{h12}:{m} {ap}"
def card(e):
    slug=e.get('slug'); name=esc(e['name']); venue=esc(e['location']); host=esc(e.get('host_org') or 'host not named in the record')
    desc=esc((e.get('short_description') or e.get('description') or '').strip())
    if len(desc)>260: desc=desc[:257].rsplit(' ',1)[0]+'…'
    time=fmt_time(e.get('start_time'))
    mq=venue.replace(' ','+').replace(',','%2C').replace('&','%26')
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 27 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>Sunday in the foothills.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (547 published rows read this morning). No timed event stands in the beat today — the season-long light displays carry the day, running through New Year&#8217;s Eve.</p>\n'
cards=today_intro
for slug in ["tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026","miracle-on-main-hotel-sutter-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Mon Dec 28:</b> no dated event in the beat stands in the database for the day yet — Jackson&#8217;s season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 27</p></div>
    <div class="item"><p><b>Tue Dec 29:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · the season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 27</p></div>
    <div class="item"><p><b>Wed Dec 30:</b> <b>Amador All Stars</b> at Feist Wines, Drytown, 5:00 PM · the season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 27</p></div>
    <div class="item"><p><b>Thu Dec 31:</b> <b>New Year&#8217;s Eve at Hotel Sutter: Midnight in Paris</b>, Sutter Creek, 4:00 PM · <b>New Year&#8217;s Eve Dinner at Taste</b>, Plymouth · the season-long light displays close their season tonight.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 27</p></div>
    <div class="item"><p><b>Fri Jan 1:</b> no dated event in the beat stands in the database for New Year&#8217;s Day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 27</p></div>
    <div class="item"><p><b>Sat Jan 2:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 27</p></div>
    <div class="item"><p><b>Sun Jan 3:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 27</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. This morning&#8217;s standing news is the storm&#8217;s departure — SR-88 reopened under chains — and the High Wind Watch posted for Tuesday–Wednesday, both covered above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 27</p></div>
  '''
html=replace_block(html,"community-wire",wire)

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>C.G. Di Arie, Shenandoah School Road &#8212; last holiday pouring today:</b> the tasting room pours <b>today, Sun Dec 27, 11 AM&#8211;4:30 PM</b>, with complimentary tastings — the last of its open holiday days before the New Year. It pours again Jan 2&#8211;3 and is <b>closed New Year&#8217;s Day (Fri Jan 1)</b>, a Friday it would normally pour. (Regular pattern: Fri&#8211;Mon, 11 AM&#8211;4:30 PM.)</p><p class="meta">Source: hours posted at the winery, photographed Dec 24 &#183; also on the winery&#8217;s Places record</p></div>
    <div class="item"><p><b>No winery event stands in the database for today</b> — the next one is Tapas Tuesday at Krissie Vineyards, Plymouth, Tue Dec 29 at 3:00 PM (in The Week Ahead, above).</p><p class="meta">Source: the winery desk · Checked Dec 27</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December; Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 27</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

history='''
    <div class="hist-hl"><p>⭐ <b>1846: Patrick Breen, snowed in with the Donner Party at the lake that now bears their name, writes the day&#8217;s diary entry — &#8220;Snow very deep: say 9 feet.&#8221;</b> The desk dug the record back to 1848, as it does every morning, and today the find sits on this paper&#8217;s own watershed, at the top of the Sierra the passes table below still answers to. On <b>December 27, 1846</b>, Patrick Breen — whose family was wintering in the cabins at Truckee Lake (today&#8217;s Donner Lake) after the party was snowed in on the Truckee route — wrote: &#8220;Continues clear. Froze hard last night. Snow very deep: say 9 feet. Thawing a little in the sun. Scarce of wood. To day chopt a tree down. It sinks in the snow &amp; is hard to be got.&#8221; It is one line in the only diary kept inside the snowbound camps that winter — written 180 years ago today, in a week when this paper&#8217;s own crest has been chained, closed and reopened by the same Sierra snow.</p></div>
    <p><b>1846 — Frémont takes Santa Barbara (Dec 27)</b> — the same day, at the other end of California: John C. Frémont and the California Battalion cross the Santa Ynez Mountains at San Marcos Pass in a rainstorm — losing horses, mules and a cannon on the way — and capture Santa Barbara without a fight, surprising the presidio garrison that had planned to ambush them below.</p>
    <p><b>1831 — the Beagle sails (Dec 27)</b> — HMS Beagle finally leaves Plymouth, England, carrying 22-year-old Charles Darwin as its naturalist — the five-year voyage whose fossils, finches and notebooks grow into the theory of evolution by natural selection.</p>
    <p><b>1571 — Kepler is born (Dec 27)</b> — Johannes Kepler, who will work out the three laws of planetary motion, is born in Weil der Stadt, Germany — a fitting birthday for the Star Chart below.</p>
    <p><b>1822 — Pasteur is born (Dec 27)</b> — Louis Pasteur, the French chemist and microbiologist behind germ theory and pasteurization, is born in Dole, France.</p>
    <p><b>1968 — Apollo 8 comes home (Dec 27)</b> — Apollo 8 splashes down in the Pacific, ending the first crewed voyage to the Moon — Borman, Lovell and Anders home two days after their Christmas Eve broadcast from lunar orbit.</p>
    <p class="meta" style="margin-top:8px">Sources: This Week in California History — &#8220;December 27 · Overland trail in 1846&#8221; (Patrick Breen&#8217;s Donner Party diary, quoted) and &#8220;December 27 · Mexican American War in 1846&#8221; (Frémont at Santa Barbara) · Britannica / standard references (HMS Beagle&#8217;s departure, Dec 27, 1831; Kepler, born Dec 27, 1571; Pasteur, born Dec 27, 1822; Apollo 8 splashdown, Dec 27, 1968) · Checked Dec 27, 2026 · Staged in history/2026-12-27.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 26</h2>','<h2>📜 This Day in History — Dec 27</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 42 · Sun Dec 27, 2026</p>
    <h3 style="margin:4px 0 6px">Sanguinetti Building — County/Local Marker No. 12, Historic Main Street – Jackson</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;On site of Hugh Fletcher&#8217;s 1850&#8217;s home next to Fletcher Alley. 1869-1882. Erected by Jackson Business &amp; Community Association. (Marker Number 12.)&#8221;</blockquote>
    <p><b>The story behind the marker —</b> the plaque is terse, but Jackson&#8217;s <i>Walking Main Street Jackson</i> tour brochure, quoted on the marker&#8217;s HMdb record, fills it in: Benjamin Sanguinetti erected the building&#8217;s first story in <b>1869</b>, after the fires of 1862 and 1869 destroyed Main Street&#8217;s wooden stores; its second story went up in <b>1882</b>, but only over the northerly part of the building — the rest is a false-front facade. A candy store stood here for nigh on 100 years. The building is bounded on the north by the pedestrian walkway still called Fletcher Alley, after Hugh Fletcher, whose dwelling stood on the site in the 1850s.</p>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=38.349467,-120.77445&amp;q=Sanguinetti+Building">On North Main Street, Jackson</a> — on the right when traveling north, at or near 136-140 North Main Street. A county/local marker in the Historic Main Street – Jackson series, erected by the Jackson Business &amp; Community Association.</p>
    <p>The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/sanguinetti-building.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=81725">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-27.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the southwest at 8 PM, Jupiter rising about 8:50 PM, the waning gibbous Moon rising at 9:33 PM"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the southwest at 8 PM, up all evening. Jupiter rises about 8:50 PM in the east, and the Moon, a waning gibbous 80% lit, follows it up at 9:33 PM.</p>
    <p>🌕 <b>Moon:</b> waning gibbous — about 80% lit. It set at 10:12 AM today, rises at 9:33 PM tonight and rides the rest of the night.</p>
    <p><b>Planets up:</b> Saturn takes the early evening, high in the southwest. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable:</b> a clearing sky after the storm, with Saturn early and Jupiter and the Moon sharing the late night; no meteor shower competes this week. Kepler — born on this date in 1571 (see This Day in History, above) — would approve of the planets&#8217; arrangement.</p>
    <p><b>Viewing note (honest):</b> tonight is <b>mostly clear, low near 42</b> (NWS) — the first clean viewing night since the storm arrived. Saturn is there from dark; give Jupiter and the Moon the later evening.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 27, 2026 · Staged in sky/2026-12-27.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:19 AM · Sunset 4:49 PM — a 9-hour-30-minute day, a minute longer than yesterday as the lengthening begins.</p>
    <p>Moon: waning gibbous — about 80% lit. It set at 10:12 AM today and rises at 9:33 PM tonight, riding the rest of the night.</p>
    <p>📅 Sunday in the foothills. Today, Sun Dec 27, the foothills run on PST (standard time) until March. Ahead on the civic clock: the High Wind Watch runs Tuesday afternoon through Wednesday evening, rain returns Monday afternoon, C.G. Di Arie pours its last holiday session today (11 AM–4:30 PM), and New Year&#8217;s Eve falls Thursday, Dec 31.</p>
    <p>Day 361 of 2026 · 4 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''<!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/madeleine-peyroux/146232">Madeleine Peyroux</a> — <a href="https://music.apple.com/us/album/careless-love/1440945503"><i>Careless Love</i></a> (2004)</b></p>
    <p>A Sunday record in Dave&#8217;s Eva Cassidy register — Madeleine Peyroux, voice low and close with a Billie Holiday ache, on Leonard Cohen&#8217;s &#8220;Dance Me to the End of Love,&#8221; Dylan&#8217;s &#8220;You&#8217;re Gonna Make Me Lonesome When You Go&#8221; and Elliott Smith&#8217;s &#8220;Between the Bars.&#8221; Melody first and never in a hurry, with Larry Goldings at the piano; the Quests will put her right in the room.</p>
    <p class="meta">Music Buddy's pick for Sunday, December 27, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->'''
html=sub(r'<!-- ALBUM:BEGIN.*?<!-- ALBUM:END -->',album,html,flags=re.S,label="album")

s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest closes at evening.*?</p>','<p>The crest lets go this morning: <b>seven crossings are closed for the winter, nine carry chain control, two read fully open, Mount Rose stands open on its last fresh read, and two are marked check before you go</b>. <b>SR-88 over Carson Pass has REOPENED under chain control (R-2) from Dew Drop to 3.5 mi east of Woodfords</b> (Caltrans, 5:29 AM today) — chains required on all vehicles except 4-wheel-drive with snow tires — and the Carson Spur is open again. <b>I-80 over Donner Summit is open under chain control</b> (R-2, Nyack to the Nevada line), and <b>US-50 over Echo Summit and SR-267 over Brockway Summit read open</b>. Chain control also stands at Morgan Summit, Fredonyer Pass, Beckwourth Pass, Yuba Pass, Little Truckee Summit, Luther Pass and Conway Summit, plus the open lower stretches of SR-4 and SR-108 below their winter closures — and SR-28 along Tahoe&#8217;s north shore carries chains Tahoe City to the Nevada line. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road; SR-70&#8217;s rock-slide closure west of Beckwourth Pass stands. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 5:29 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
rows={
"Morgan Summit":"<b>Chain control</b> — chains or snow tires are required on SR-36 from Mineral to 9 mi east of Mineral, on the climb to the summit (Caltrans, 5:29 AM today); SR-36&#8217;s other chain lines stand west of Chester and near Susanville/Fredonyer Summit",
"Fredonyer Pass":"<b>Chain control</b> — chains or snow tires are required on SR-44 from Viola to 8 mi west of Old Station, over Eskimo Hill on the approach to the pass, and from Bogard Ranger Station to the SR-36 junction (Caltrans, 5:29 AM today)",
"Beckwourth Pass":"<b>Chain control</b> — chains or snow tires are required on SR-70 from Vinton to the US-395 junction, over the pass (Caltrans, 5:29 AM today); west of the pass, SR-70 remains CLOSED from Jarbo Gap to the Greenville Wye for a rock slide, with chain lines through the Quincy/Blairsden stretch",
"Yuba Pass":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires from Bassets to Yuba Pass Summit, and chains or snow tires from the summit to Sattley (Caltrans, 5:29 AM today); SR-49 is closed to tractor-semitrailer combinations from north of Nevada City to the SR-89 junction due to snow",
"Little Truckee Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on SR-89 from 2 mi north of Truckee to the Sierra/Plumas county line, over the summit, and from Bliss State Park to Truckee (Caltrans, 5:29 AM today)",
"Donner Summit":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on I-80 from Nyack to the Nevada State line in both directions (Caltrans, 5:29 AM today); trucks are screened at Applegate (eastbound) and Mogul (westbound) for maximum chains, permit loads are prohibited, westbound single-drive-axle tractor-semitrailers towing doubles are closed out at Mogul due to snow, and all westbound trucks stop at the Nyack brake check",
"Donner Pass":"<b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)",
"Mount Rose Summit":"<b>Open</b> — last fresh read Fri Dec 11, 12:11 PM (Nevada 511): open, no chain control on SR-431; no fresher NDOT read could be obtained this morning, so the row carries that read with its time stated",
"Brockway Summit":"<b>Open</b> — SR-267 reports no traffic restrictions at the morning read (Caltrans, 5:29 AM today); SR-28 along the north shore carries chain control from Tahoe City to the Nevada line",
"Spooner Summit":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Sun Dec 27; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit",
"Daggett Pass":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Sun Dec 27; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted",
"Echo Summit":"<b>Open</b> — US-50 reports no traffic restrictions at the morning read (Caltrans, 5:29 AM today) — reopened after yesterday&#8217;s snow closure",
"Luther Pass":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on SR-89 from Picketts Jct to 2.7 mi south of the US-50 junction, over the pass, and from Markleeville to Woodfords (Caltrans, 5:29 AM today)",
"Carson Pass":"<b>Chain control</b> — REOPENED after yesterday&#8217;s closure: chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-88 from Dew Drop (Amador Co) to 3.5 mi east of Woodfords (Alpine Co) (Caltrans, 5:29 AM today); the Carson Spur is open again per CHP&#8217;s chain-control notes (4:33–4:42 AM today)",
"Monitor Pass":"<b>Closed</b> — for the winter (seasonal closure, carried with its basis stated: today&#8217;s SR-89 central report prints no line for the pass segment, and the pass stands in its winter closure between the SR-4 and US-395 junctions)",
"Ebbetts Pass":"<b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction (Caltrans, 5:29 AM today); chain control on the open stretch below — chains required except 4-wheel-drive with snow tires from 1 mi east of Arnold to the Mt Reba Turnoff (Caltrans)",
"Pacific Grade Summit":"<b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 5:29 AM today)",
"Devil&#8217;s Gate Pass":"<b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 (Caltrans, 5:29 AM today); below the closure, chains are required except 4-wheel-drive with snow tires from 5 mi west of Long Barn to 7.2 mi east of Strawberry, chains or snow tires stand east of Long Barn and on the Mono-side stretch to US-395",
"Sonora Pass":"<b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 5:29 AM today)",
"Conway Summit":"<b>Chain control</b> — chains or snow tires are required on US-395 from 17 mi north of Bishop to 17 mi south of the Nevada State line, the long Mono County stretch over the summit (Caltrans, 5:29 AM today); high-wind advisories stand on US-395 in Inyo County and a high-wind prohibition for campers/trailers/permit loads stands in Lassen County",
"Tioga Pass":"<b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 5:29 AM today)",
}
for name,status in rows.items():
    pat=r'(<tr><td><b>'+re.escape(name)+r'</b>.*?<td>[^<]*</td><td>)(.*?)(</td></tr>)'
    blk,n=re.subn(pat, lambda m: m.group(1)+status+m.group(3), blk, count=1, flags=re.S)
    if n==0: raise SystemExit(f"pass row not found: {name}")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Sat Dec 26, 2026,.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Sun Dec 27, 2026, 5:29 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 5:30 AM today (four incidents, two of them the Amador/Calaveras chain-control postings; no beat-town incidents) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> Why did the snowman call his dog Frost\? …Because Frost bites\.</p>','<p><b>Today’s joke:</b> What did one wall say to the other wall? …I’ll meet you at the corner.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday’s riddle: What can you hold in your left hand but not in your right\? — Answer: Your right elbow\.</b></p>','<p><b>Yesterday’s riddle: What has words but never speaks? — Answer: A book.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What has words but never speaks\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What goes up but never comes down?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
