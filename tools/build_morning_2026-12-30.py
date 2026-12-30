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

html=sub(r'<meta name="fg-edition" content="2026-12-29-evening">','<meta name="fg-edition" content="2026-12-30-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 5:30 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Wednesday, December 30, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌧️💨 Storm day in the foothills — showers and thunderstorms, high near 51, the High Wind Warning in force through 7 PM tonight (gusts 50–60 mph) and the Flood Watch through Friday night; SR-88 is CLOSED at Dew Drop, on the Carson Spur and over Carson Pass, and US-50 is closed over Echo Summit (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Wednesday: the storm sits on the foothills — SR-88 closed at Dew Drop, over the Spur and the Pass, US-50 closed at Echo, the wind warning up through tonight, and the Amador All Stars play Drytown at 5 <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Wednesday morning in the foothills, and the storm is not done with us. Rain stands at 100% today with showers and thunderstorms, the High Wind Warning runs through 7 PM tonight, and the high country has shut down overnight — SR-88 is closed at Dew Drop, on the Carson Spur and over Carson Pass, and US-50 is closed over Echo Summit. Nine crossings are closed this morning and nine more carry chain control. In the beat itself, SR-49, SR-124, SR-104 and SR-26 carry no restriction, though the CHP board lists a tree down across both lanes of Camanche Pkwy N in the Amador area and a hazard in the northbound lanes of SR-49 at Whittle Rd. Tonight the season turns: New Year&#8217;s Eve is tomorrow, and today&#8217;s one timed event in the beat is the Amador All Stars at Feist Wines in Drytown at 5 PM — in this weather, call ahead. The Moon reaches its last quarter today; the Star Chart shows the sky the storm will hide.</p>
<!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

# Zen: Dec 30 pick absent at build start (log's last entry is Dec 29, Lao Tzu).
# Flagged carry: keep the Dec 29 saying, refresh the reflection to Wednesday wording.
zen='''<p style="font-size:19px;font-style:italic">&#8220;He who knows does not speak. He who speaks does not know.&#8221;</p> <p>Lao Tzu sets knowing and talking at odds: the surest understanding tends to run quiet, while the loudest certainty often has the least behind it. A useful check on a stormy Wednesday in the foothills, with wind and rain giving everyone plenty to have opinions about &#8212; listen a little longer, say a little less, and let what you actually know show in what you do rather than in how much you say about it.</p> <p class="meta">— Lao Tzu · From the Zen Master — Sayings archive</p>'''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>The High Wind Warning runs through 7 PM tonight, and the Flood Watch stands through Friday night.</b> NWS Sacramento&#8217;s <b>High Wind Warning</b> (issued <b>10:59 AM yesterday</b>) covers the Motherlode and the Fiddletown area through <b>7:00 PM tonight, Wed Dec 30</b>: <b>south winds 20 to 30 mph with gusts 50 to 60 mph expected</b>, strongest overnight into this morning — damaging winds on saturated soils increase the risk of downed trees and power lines, widespread power outages are possible, unsecured holiday decorations are at risk, and travel will be difficult for high-profile vehicles. The <b>Flood Watch</b> (issued <b>10:54 AM yesterday</b>) runs <b>through late Friday night, ending Sat Jan 2 at 4:00 AM</b>: a prolonged period of moderate to heavy rainfall may flood rivers, creeks, streams and low-lying and flood-prone locations; creeks and streams may rise out of their banks, low-water crossings may be flooded, and storm drains and ditches may clog with debris. The Flood Advisory that ran overnight expired at 2:00 AM and is no longer in effect. The safety banner at the top of this page carries the warning and the watch in full, and the desk updates them every edition while they develop. <b>Today:</b> showers and thunderstorms, then rain, high near 51 falling to about 47, gusts to 43 mph, 1 to 2 inches of new rain possible. <b>Tonight:</b> rain, low near 41, gusts to 33 mph, 1 to 2 inches more possible.</p><p class="meta">Source: National Weather Service Sacramento — High Wind Warning issued 10:59 AM PT, Dec 29 (in effect through Wed Dec 30, 7:00 PM) · Flood Watch issued 10:54 AM PT, Dec 29 (in effect through Sat Jan 2, 4:00 AM) · NWS alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 5:28 AM PT, Dec 30</p></div>
    <div class="item"><p><b>Roads — SR-88 is CLOSED at Dew Drop, on the Carson Spur and over Carson Pass; US-50 is closed over Echo Summit.</b> Caltrans&#8217; 5:28 AM report lists SR-88 <b>closed 11.6 mi east of the junction of SR-26 at Dew Drop due to snow</b>, <b>closed from 3.5 mi east of Silver Lake to Kirkwood (the Carson Spur) due to avalanche control</b>, and <b>closed from 2 mi east of Kirkwood to 5 mi west of Picketts Jct (Carson Pass) due to avalanche control</b>, with alternate routes advised on all three; the report still lists <b>R-2 chain control from Dew Drop to Picketts Jct</b> (chains required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels) for the stretches that are open. <b>SR-49, SR-124, SR-104 and SR-26 carry no traffic restrictions in the beat.</b> Over the crest: <b>US-50 is closed from Pollock Pines to Meyers due to snow</b>, over Echo Summit; <b>I-80 over Donner Summit carries chain control</b> (chains required from Nyack to the Nevada State Line, trucks screened both ways, maximum chains required). The full 21-crossing table stands below: <b>nine crossings closed, nine carrying chain control, one open, and two Nevada-side crossings marked check before you go</b>.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 5:28–5:31 AM PT, Dec 30 · CHP CAD Traffic — Stockton center, read 5:18–5:24 AM PT, Dec 30</p></div>
    <div class="item"><p><b>CHP board — twelve postings at the morning read; two hazards stand in the Amador area.</b> The Stockton center&#8217;s board, updated <b>5:21:55 AM</b>, lists <b>twelve incidents</b>. In the Amador area: the standing chain-control posting for SR-88 at Shake Ridge; a <b>traffic hazard at Camanche Pkwy N / China Gulch Rd (4:32 AM) — a large tree down blocking both lanes</b>, with the Amador County Sheriff&#8217;s Office notified for county roads; and a <b>traffic hazard on SR-49 at Whittle Rd (5:06 AM), in the northbound lanes only</b>, with Caltrans notified — no closure reported there. The Shenandoah Rd mud/rock incident from the overnight board is no longer listed. Nothing stands in Fiddletown, Plymouth, Jackson or Sutter Creek, and there are no evacuation items.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:18–5:24 AM PT, Dec 30 (board updated 5:21:55 AM, 12 incidents listed)</p></div>
    <div class="item"><p><b>Weather — showers and thunderstorms today, rain tonight, and a wet turn of the year.</b> <b>Today:</b> showers and thunderstorms before 4 PM, then rain, high near 51 falling to about 47, south wind 14 to 18 mph gusting to 43, precipitation chance 100%, 1 to 2 inches of new rain possible. <b>Tonight:</b> rain, low near 41 rising to about 44 overnight, gusts to 33 mph, 1 to 2 inches more possible. <b>Thursday (New Year&#8217;s Eve):</b> rain, high near 48, gusts to 35 mph. Rain runs through New Year&#8217;s Day, easing Saturday before returning Sunday.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 5:28 AM PT, Dec 30</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> CAL FIRE&#8217;s active-incident list returned empty this morning — no active incidents, none in Amador County — and no fire incident in the beat appears on the CHP board. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CAL FIRE active incidents, checked ~5:20 AM PT, Dec 30 · CHP CAD Traffic — Stockton center, read 5:18–5:24 AM PT, Dec 30</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('hidden_files/morning-2026-12-30-events.json')) if e.get('slug')}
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 30 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>Wednesday in the foothills.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (547 published rows read this morning). One timed event stands in the beat today — the Amador All Stars in Drytown this evening — and the season-long light displays carry the rest of the day, running through New Year&#8217;s Eve.</p>\n'
cards=today_intro
for slug in ["amador-all-stars-2026-12-30","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026","miracle-on-main-hotel-sutter-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Thu Dec 31:</b> <b>New Year&#8217;s Eve at Hotel Sutter: Midnight in Paris</b>, Sutter Creek, 4:00 PM · <b>New Year&#8217;s Eve Dinner at Taste</b>, Plymouth · the season-long light displays close their season tonight.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 30</p></div>
    <div class="item"><p><b>Fri Jan 1:</b> no dated event in the beat stands in the database for New Year&#8217;s Day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 30</p></div>
    <div class="item"><p><b>Sat Jan 2:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 30</p></div>
    <div class="item"><p><b>Sun Jan 3:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 30</p></div>
    <div class="item"><p><b>Mon Jan 4:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 30</p></div>
    <div class="item"><p><b>Tue Jan 5:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 30</p></div>
    <div class="item"><p><b>Wed Jan 6:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 30</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. This morning&#8217;s standing news is the storm itself — rain all day, the High Wind Warning through 7 PM tonight and the Flood Watch through Friday night — SR-88&#8217;s closures above Dew Drop, and the tree down on Camanche Pkwy N, all covered above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 30</p></div>
  '''
html=replace_block(html,"community-wire",wire)

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>Amador All Stars at Feist Wines, Drytown — today, Wed Dec 30, 5:00 PM:</b> the local favorites&#8217; standing Wednesday set at the Drytown Social Club. (In Today in the Foothills, above; the winery desk flags it here as the week&#8217;s pouring event — in a storm, call ahead.)</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 30</p></div>
    <div class="item"><p><b>C.G. Di Arie, Shenandoah School Road:</b> the tasting room is <b>closed New Year&#8217;s Day (Fri Jan 1)</b>, a Friday it would normally pour; it pours again Jan 2–3. (Regular pattern: Fri–Mon, 11 AM–4:30 PM.)</p><p class="meta">Source: hours posted at the winery, photographed Dec 24 &#183; also on the winery&#8217;s Places record</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December; Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 30</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

history='''
    <div class="hist-hl"><p>⭐ <b>1853: the Gadsden Purchase fixes the West&#8217;s southern border.</b> The desk dug the record back to 1848, as it does every morning, and today the find is the West&#8217;s: on <b>December 30, 1853</b>, U.S. minister James Gadsden and Mexican president Antonio López de Santa Anna signed the Gadsden Purchase treaty in Mexico City — the United States bought some 29,670 square miles south of the Gila River for $10 million, fixing the modern southern border of Arizona and New Mexico and clearing the way for a southern transcontinental railroad. It was the last territorial acquisition in the contiguous United States, five years after the Treaty of Guadalupe Hidalgo set California&#8217;s own boundaries. No in-beat (Amador/Fiddletown) item for Dec 30 turned up in the dig, and the desk says so plainly.</p></div>
    <p><b>1903 — the Iroquois Theatre fire (Dec 30)</b> — fire sweeps Chicago&#8217;s Iroquois Theatre during a matinee, killing more than 600 people; the disaster rewrote theater fire-safety law across America.</p>
    <p><b>1916 — Rasputin is murdered (Dec 30)</b> — Russian nobles kill Grigori Rasputin, the mystic whose influence over the imperial family had become a scandal, in Petrograd.</p>
    <p><b>1922 — the USSR is established (Dec 30)</b> — delegates in Moscow approve the treaty creating the Union of Soviet Socialist Republics, joining Russia, Ukraine, Belorussia and the Transcaucasian Federation; it lasted until 1991.</p>
    <p><b>1936 — the Flint sit-down strike begins (Dec 30)</b> — autoworkers occupy General Motors&#8217; Fisher Body plant in Flint, Michigan, opening the sit-down strike that reshaped American labor.</p>
    <p><b>2006 — Saddam Hussein is executed (Dec 30)</b> — the former Iraqi president is hanged in Baghdad after his conviction for crimes against humanity.</p>
    <p class="meta" style="margin-top:8px">Sources: HISTORY / standard references — &#8220;Today in History: December 30&#8221; (Gadsden Purchase signed, Dec 30, 1853; Iroquois Theatre fire, Dec 30, 1903; Rasputin murdered, Dec 30, 1916; USSR established, Dec 30, 1922) · standard references (Flint sit-down strike begins, Dec 30, 1936; Saddam Hussein executed, Dec 30, 2006) · Checked Dec 30, 2026 · Staged in history/2026-12-30.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 29</h2>','<h2>📜 This Day in History — Dec 30</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 45 · Wed Dec 30, 2026</p>
    <h3 style="margin:4px 0 6px">Tahoe City Begins, 1860 to 1895 — Tahoe City, Placer County</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Most folks traveling to Tahoe City in the 1800s arrived by stagecoach from Truckee. By 1868, 25 people called Tahoe City home. Some harvested hay on what is now Tahoe City&#8217;s Golf Course, some worked as fishermen on Lake Tahoe. Others found employment in the rapidly developing timber industry that supported the Virginia City silver mines. The Union Army needed silver during the Civil War. The first post office opened in 1871, as did the new, opulent Grand Central Hotel. This put Tahoe City on the map. The stagecoach used the toll road connecting Tahoe City and Truckee. You could visit the Custom House Saloon on the end of the 100-foot-long Tahoe City pier. From there you could hop on the steamer, <i>Tod Goodwin</i>, for a trip to other points around Lake Tahoe. Sadly, a fire destroyed the Grand Central in 1895. Erected 2008 by Rotory Club of Tahoe City.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=39.171533,-120.140000&amp;q=Tahoe+City+Begins+1860+to+1895">At Heritage Plaza next to the Watson Cabin Museum, at or near 560 North Lake Boulevard, Tahoe City</a> — reached from North Lake Boulevard, on the right when traveling east; one of the Heritage Plaza history panels beside the Watson Cabin Museum. (The desk prints the plaque&#8217;s full text, completed from the marker&#8217;s HMdb record, where the catalog transcription runs partial.)</p>
    <p>The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/tahoe-city-begins-1860-to-1895.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=34864">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-30.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the southwest at 8 PM, Jupiter rising later in the evening, the last-quarter Moon rising at 12:53 AM"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the southwest at 8 PM, up all evening. Jupiter rises in the east later in the evening, and the Moon, at its last quarter and 50% lit, follows at 12:53 AM.</p>
    <p>🌗 <b>Moon:</b> last quarter — about 50% lit. It set at 11:29 AM today, rises at 12:53 AM tonight and rides the rest of the night.</p>
    <p><b>Planets up:</b> Saturn takes the early evening, high in the southwest. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable:</b> the Moon reaches its last quarter today — the month&#8217;s final turning, with the dark early evening Saturn&#8217;s alone in a clear week; tonight the storm has other plans (below).</p>
    <p><b>Viewing note (honest):</b> tonight is <b>rain, low near 41, with gusts to 33 mph</b> (NWS) — a storm night; no viewing is expected. The chart shows what would be up; the sky will not show it.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 30, 2026 · Staged in sky/2026-12-30.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:20 AM · Sunset 4:51 PM — a 9-hour-31-minute day, a minute longer than the year&#8217;s shortest stretch.</p>
    <p>Moon: last quarter — about 50% lit. It set at 11:29 AM today and rises at 12:53 AM tonight, riding the rest of the night.</p>
    <p>📅 Wednesday in the foothills. Today, Wed Dec 30, the foothills run on PST (standard time) until March. Ahead on the civic clock: the High Wind Warning runs through 7 PM tonight, the Flood Watch through late Friday night, the Amador All Stars play Feist Wines in Drytown this evening, and New Year&#8217;s Eve falls tomorrow, Thu Dec 31.</p>
    <p>Day 364 of 2026 · 1 day left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''<!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/rebelution/159890020">Rebelution</a> — <a href="https://music.apple.com/us/album/bright-side-of-life/1878147195"><i>Bright Side of Life</i></a> (2009)</b></p>
    <p>A Wednesday record from Dave&#8217;s reggae-rock shelf — Rebelution&#8217;s sunlit second album, with &#8220;Bright Side of Life,&#8221; &#8220;More Than Ever&#8221; and &#8220;Lazy Afternoon,&#8221; plus the dub workout &#8220;Dubzilla.&#8221; Easy melody up top and a proper dub bottom end underneath; the Martin Logan sub will earn its keep.</p>
    <p class="meta">Music Buddy's pick for Wednesday, December 30, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->'''
html=sub(r'<!-- ALBUM:BEGIN.*?<!-- ALBUM:END -->',album,html,flags=re.S,label="album")

# Sierra passes — fresh Dec 30 morning reads (Caltrans 5:28–5:31 AM)
s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest.*?</p>','<p>The crest shuts down further this morning: <b>nine crossings are closed, nine carry chain control, one reads open, and two are marked check before you go</b>. <b>SR-88 is closed at Dew Drop, on the Carson Spur and over Carson Pass</b> (Caltrans, 5:28 AM today), and <b>US-50 over Echo Summit is closed from Pollock Pines to Meyers</b>. <b>I-80 over Donner Summit carries chain control</b>, as do Morgan Summit, Fredonyer Pass, Beckwourth Pass, Yuba Pass, Little Truckee Summit, Luther Pass, Brockway Summit and Conway Summit. SR-89 is also closed for snow from Emerald Bay to Bliss Park, on Tahoe&#8217;s west shore. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 5:28–5:31 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
T="5:31 AM today"
rows={
"Morgan Summit":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-36 from Mineral to 4.3 mi west of Mineral, over the summit, with chains or snow tires required from 6.6 mi west of Mineral to Mineral (Caltrans, {T})",
"Fredonyer Pass":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-36 from 4 mi west of Westwood to 9.4 mi west of Susanville, over the pass, and chains are required on SR-44 from east of Old Station to the SR-36 junction, over Eskimo Hill on the approach (Caltrans, {T})",
"Beckwourth Pass":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-70 from Quincy to 8 mi west of Blairsden, over the pass approaches, with chains or snow tires required from 8 mi west of Blairsden to Blairsden and from Vinton to the US-395 junction (Caltrans, {T})",
"Yuba Pass":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-49 from Sattley to Yuba Pass Summit, with chains or snow tires from Bassetts to the summit (Caltrans, {T}); SR-49 is also closed for snow at the south junction of SR-89 in Sierraville and 3.5 mi north of the Yuba/Sierra Co line",
"Little Truckee Summit":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-89 from Truckee to the Sierra/Plumas Co line, over the summit, and from Bliss State Park to Sugar Pine (Caltrans, {T}); SR-89 is also closed for snow from Emerald Bay to Bliss Park",
"Donner Summit":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on I-80 from Nyack to the Nevada State Line in both directions (Caltrans, {T}); trucks are screened at Applegate and Mogul and must carry maximum chains, permit loads are prohibited, and single-drive-axle tractor-semitrailers towing double trailers are turned back",
"Donner Pass":"<b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)",
"Mount Rose Summit":"<b>Open</b> — last fresh read Fri Dec 11, 12:11 PM (Nevada 511): open, no chain control on SR-431; no fresher NDOT read could be obtained this morning, so the row carries that read with its time stated",
"Brockway Summit":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-267 from Kings Beach to 5 mi south of Truckee, over the summit, and on SR-28 from Tahoe City to the Nevada State Line (Caltrans, {T}); SR-267 is closed to all tractor-semitrailer combinations at Kings Beach for traction concerns",
"Spooner Summit":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Wed Dec 30; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit",
"Daggett Pass":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Wed Dec 30; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted",
"Echo Summit":f"<b>Closed</b> — US-50 is closed from Pollock Pines to Meyers due to snow (Caltrans, {T}); motorists are advised to use an alternate route",
"Luther Pass":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-89 from Picketts Jct to 2.7 mi south of the US-50 junction, over the pass (Caltrans, {T})",
"Carson Pass":f"<b>Closed</b> — SR-88 is closed 11.6 mi east of the SR-26 junction at Dew Drop due to snow, closed from 3.5 mi east of Silver Lake to Kirkwood (the Carson Spur) due to avalanche control, and closed from 2 mi east of Kirkwood to 5 mi west of Picketts Jct (Carson Pass) due to avalanche control (Caltrans, 5:28 AM today); R-2 chain control remains listed from Dew Drop to Picketts Jct for the stretches that are open",
"Monitor Pass":"<b>Closed</b> — for the winter (seasonal closure, carried with its basis stated: today&#8217;s SR-89 central report prints no line for the pass segment, and the pass stands in its winter closure between the SR-4 and US-395 junctions)",
"Ebbetts Pass":f"<b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction (Caltrans, {T}); below the closure, chains are required from 4.5 mi east of Arnold to the Mt Reba turnoff",
"Pacific Grade Summit":f"<b>Closed</b> — for the winter, same SR-4 closure (Caltrans, {T})",
"Devil&#8217;s Gate Pass":f"<b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 (Caltrans, {T}); below the closure, chains are required from 1 mi west of Long Barn to 7.2 mi east of Strawberry, and chains or snow tires from 3.8 mi west of the US-395 junction to the junction",
"Sonora Pass":f"<b>Closed</b> — for the winter, same SR-108 closure (Caltrans, {T})",
"Conway Summit":f"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on US-395 from 8 mi north of the SR-203 junction to Bridgeport, over the summit, with chains or snow tires from 17 mi north of Bishop to the SR-203 junction and from Bridgeport to the Nevada State Line; a high wind advisory stands from the Inyo/Mono Co line to the state line (Caltrans, {T})",
"Tioga Pass":f"<b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, {T})",
}
for name,status in rows.items():
    pat=r'(<tr><td><b>'+re.escape(name)+r'</b>.*?<td>[^<]*</td><td>)(.*?)(</td></tr>)'
    blk,n=re.subn(pat, lambda m: m.group(1)+status+m.group(3), blk, count=1, flags=re.S)
    if n==0: raise SystemExit(f"pass row not found: {name}")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Wed Dec 30, 2026, 5:28–5:31 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 5:18–5:24 AM today (twelve incidents, one of them the standing SR-88 chain-control posting) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> What do you call a factory that makes okay products\? …A satisfactory\.</p>','<p><b>Today’s joke:</b> I tried to write with a broken pencil this morning. …It was pointless.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday’s riddle: What has a bottom at the top\? — Answer: Your legs\.</b></p>','<p><b>Yesterday’s riddle: What belongs to you, but everyone else uses it more? — Answer: Your name.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What belongs to you, but everyone else uses it more\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> I follow you all the time and copy your every move, but you can&#8217;t touch me or catch me. What am I?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
