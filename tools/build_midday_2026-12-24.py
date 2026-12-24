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

html=sub(r'<meta name="fg-edition" content="2026-12-24-morning">','<meta name="fg-edition" content="2026-12-24-midday">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Midday Edition — published 12:30 PM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ⛈️ Winter Storm Warning for the Sierra above 4,000 ft takes hold at 4 PM today through Sun 10 AM — 1 to 3 ft of snow above 5,000 ft; Christmas Eve in the foothills mostly cloudy, high near 52, rain tonight; every crest crossing still runs clear of chains except three summits (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Midday on Christmas Eve: the crest is still wide open — and the Winter Storm Warning takes hold at 4 PM, so the crossing window is this afternoon, early <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Christmas Eve at midday: the foothills stay mild and mostly cloudy, the Sierra passes stand unchanged from this morning — and the clock is the story. The Winter Storm Warning takes hold over the crest at 4 PM; cross early this afternoon, or not until the weekend clears.</p>
<ul class="lead-board">
<li><b>Roads —</b> Caltrans&#8217; 12:30 PM reports carry no restriction on SR-49, SR-88, SR-124, SR-104 or SR-26 in the beat. SR-88 over Carson Pass remains off chain control entirely.</li>
<li><b>Weather —</b> No alert stands for the Fiddletown point. This afternoon mostly cloudy, high near 52 falling to about 47; tonight rain, then showers and thunderstorms after 1 AM, low near 41, gusts to 28 mph. The Sierra above 4,000 feet is under a <b>Winter Storm Warning from 4 PM today through Sunday 10 AM</b> — 1 to 3 feet of snow above 5,000 feet.</li>
<li><b>CHP —</b> The Stockton board (updated 12:30 PM) lists four incidents — two no-injury collisions, an animal hazard and a traffic hazard — all in the Stockton area, none in the beat, and no chain-control postings.</li>
<li><b>Chains —</b> Chain control stands on only three crossings at midday — Little Truckee Summit, Brockway Summit and Luther Pass — plus the open lower stretches of SR-4 and SR-108 below their winter closures. I-80, US-50, SR-70, SR-49 at Yuba and SR-88 at Carson all run clear.</li>
<li><b>Still ahead today —</b> From the events database below: Saloon 1848 in Jackson is open from noon, the Christmas Eve Service at Fiddletown Community Church is at 2:00 PM, Christmas Eve at Plate 88 in Pioneer at 3:00 PM, and KVGC&#8217;s student radio <i>A Christmas Carol</i> at 6:00 PM; Jackson&#8217;s light displays and Sutter Creek&#8217;s Miracle on Main carry the night.</li>
<li><b>Tonight —</b> The Moon is essentially full — a waning gibbous, 99% lit — rising at 5:42 PM; Saturn rides the southwest early, but rain arriving tonight makes tonight&#8217;s sky mostly a rumor.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

safety='''
    <div class="item"><p><b>Winter Storm Warning — in force for the Sierra above 4,000 feet from 4 PM today through Sunday 10 AM; cross the crest early this afternoon, not tonight.</b> The National Weather Service Sacramento warning (issued <b>9:22 AM Wed Dec 23</b>): total snow accumulations of <b>1 to 3 feet above 5,000 feet and up to 1 foot between 4,000 and 5,000 feet</b> through Sunday morning, minor accumulations possible down to 3,500 feet, southwest winds gusting as high as <b>60 mph</b>, snowfall rates of 1 to 2 inches per hour at times, and travel very difficult to impossible at times over the holiday. <b>Fiddletown itself carries no alert</b> at the midday check — the foothill picture is a mostly cloudy Christmas Eve, high near 52, with rain tonight (100% in the current forecast, then showers and thunderstorms after 1 AM). The desk updates this item every edition while the storm develops.</p><p class="meta">Source: National Weather Service Sacramento — Winter Storm Warning, issued 9:22 AM PT, Dec 23 (in force Thu Dec 24, 4:00 PM – Sun Dec 27, 10:00 AM PT) · NWS alerts for the Fiddletown point (grid STO 66,60), checked 12:30 PM PT, Dec 24 — no alert in effect for the point itself</p></div>
    <div class="item"><p><b>Roads — unchanged at midday: the crest runs clear of chains on SR-88, I-80, US-50, SR-70 and SR-49 at Yuba; chain control stands on only three crossings.</b> Caltrans&#8217; 12:30 PM reports: <b>SR-88</b> reports no traffic restrictions — Carson Pass remains off chain control; <b>I-80</b> over Donner Summit carries no chain control (only the standing westbound truck brake check west of Nyack); <b>US-50</b> carries no chain control over Echo Summit; <b>SR-70</b> and <b>SR-44</b> report no restrictions, and <b>SR-49</b> reports none, so Yuba Pass is clear. Chain control remains on <b>SR-89</b> (Bliss State Park to Truckee, and the Luther Pass stretch from the Alpine/El Dorado county line to 2.7 mi south of the US-50 junction), <b>SR-267</b> (Kings Beach to I-80) and the open lower stretches of <b>SR-4</b> (Camp Connell to the Mt Reba Turnoff) and <b>SR-108</b> (Mono side, below its closure) below their winter closures. SR-49, SR-124, SR-104 and SR-26 carry no restriction in the beat; SR-16&#8217;s dense-fog advisory stands west of the beat. The full 21-crossing table stands below: <b>seven crossings closed for the winter, three carrying chain control, eight fully open, Mount Rose open on its last fresh read, and two Nevada-side crossings marked check before you go</b>.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 12:30 PM PT, Dec 24 · CHP CAD Traffic — Stockton center, read 12:30 PM PT, Dec 24</p></div>
    <div class="item"><p><b>CHP board — four postings at the midday read; none stands in the beat.</b> The Stockton center&#8217;s board, updated <b>12:30:52 PM</b>, lists <b>four incidents</b>: a no-injury collision on Harris Ave in Stockton (11:58 AM), a no-injury collision at the Main St off-ramp from SR-120 east in the Stockton area (11:50 AM), an animal hazard at E Emerson Rd / N Palmer Rd (10:53 AM), and a traffic hazard at N Tully Rd / Brandt Rd (9:29 AM). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Drytown or Volcano, nothing stands on SR-49, SR-88, SR-124, SR-104 or SR-16 in the beat, and there are <b>no chain-control postings</b>.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 12:30 PM PT, Dec 24 (board updated 12:30:52 PM, 4 incidents listed)</p></div>
    <div class="item"><p><b>Weather — no alert in effect for the Fiddletown point; a mostly cloudy Christmas Eve afternoon, high near 52, rain tonight.</b> At the midday check (12:30 PM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b> — the Winter Storm Warning above covers the Sierra crest. <b>This afternoon:</b> mostly cloudy, high near 52 falling to about 47, south-southeast wind 3 to 7 mph gusting to 18. <b>Tonight:</b> rain, then showers and thunderstorms after 1 AM, low near 41, southeast wind 9 to 15 mph gusting to 28. <b>Christmas Day:</b> rain likely early, then mostly sunny, high near 51; rain returns Friday night and Saturday.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 12:30 PM PT, Dec 24</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the midday check.</b> No fire incident in the beat appears on the CHP board at midday. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 12:30 PM PT, Dec 24</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('hidden_files/midday-2026-12-24-events.json')) if e.get('slug')}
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
today_intro='<p><b>Christmas Eve in the foothills.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (546 published rows read at midday). Four timed events stand in the beat today — Saloon 1848 open in Jackson from noon, the Christmas Eve Service in Fiddletown at 2:00 PM, Christmas Eve at Plate 88 in Pioneer at 3:00 PM and KVGC&#8217;s student radio <i>A Christmas Carol</i> at 6:00 PM — and the season-long displays carry the night.</p>\n'
cards=today_intro
for slug in ["saloon-1848-open-christmas-eve-and-christmas-day-2026","christmas-eve-service-fiddletown-community-church-2026","christmas-eve-at-plate-88-2026","a-christmas-carol-student-radio-production-2026","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026","miracle-on-main-hotel-sutter-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Thu Dec 24 — Christmas Eve:</b> <b>Saloon 1848 — Open Christmas Eve &amp; Christmas Day</b>, Jackson, from 12:00 PM · <b>Christmas Eve Service</b> at Fiddletown Community Church, 14474 Jibboom Street, Fiddletown, 2:00 PM · <b>Christmas Eve at Plate 88</b>, Pioneer, 3:00 PM · <b>A Christmas Carol — Student Radio Production</b> on KVGC 96.5 FM / 1340 AM, 6:00 PM · the season-long light displays run on.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 24</p></div>
    <div class="item"><p><b>Fri Dec 25 — Christmas Day:</b> <b>Saloon 1848</b> in Jackson is open again from noon (in the database for both days); no other dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 24</p></div>
    <div class="item"><p><b>Sat Dec 26:</b> <b>Community Observatory Public Viewing Night</b>, Placerville, 7:30 PM · the season-long light displays run on.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 24</p></div>
    <div class="item"><p><b>Sun Dec 27:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 24</p></div>
    <div class="item"><p><b>Mon Dec 28:</b> no dated event in the beat stands in the database for the day yet — Jackson&#8217;s season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 24</p></div>
    <div class="item"><p><b>Tue Dec 29:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · the season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 24</p></div>
    <div class="item"><p><b>Wed Dec 30:</b> <b>Amador All Stars</b> at Feist Wines, Drytown, 5:00 PM · the season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 24</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the midday check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar this morning. The midday&#8217;s standing news is the open crest, the warning that closes over it at 4 PM, and Christmas Eve itself — all covered above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 24</p></div>
  '''
html=replace_block(html,"community-wire",wire)

# Passes: update intro, Devil's Gate row (SR-108 lower Long Barn line no longer in midday Caltrans read), source line
s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest is at its easiest of the season this morning:.*?</p>','<p>The crest is at its easiest of the season at midday — unchanged from this morning, with the warning clock running: <b>seven crossings are closed for the winter, three carry chain control, eight read fully open, Mount Rose stands open on its last fresh read, and two are marked check before you go</b> — and the Winter Storm Warning takes hold over all of it at 4 PM today. <b>SR-88 over Carson Pass carries no restrictions at all</b> at midday (Caltrans, 12:30 PM today). <b>I-80 over Donner Summit runs clear of chains</b> — only the westbound truck brake check west of Nyack — <b>US-50 over Echo Summit carries no chain control</b>, and SR-70, SR-49 at Yuba Pass and US-395 at Conway Summit all read open. Chain control stands only at Little Truckee Summit, Brockway Summit and Luther Pass, plus the open lower stretches of SR-4 and SR-108 below their winter closures. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained at midday. This midday table is refreshed from today&#8217;s 12:30 PM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
# Refresh read-time wording in rows: morning -> midday where Caltrans-based
blk=blk.replace('5:28 AM today','12:30 PM today').replace('5:29 AM today','12:30 PM today').replace('this morning&#8217;s','today&#8217;s').replace('this morning','at midday')
blk=blk.replace('no fresher county read at midday','no fresher county read at midday')
# Devil's Gate: midday SR-108 read carries only the Mono-side chain line below the closure
pat=r'(<tr><td><b>Devil&#8217;s Gate Pass</b>.*?<td>[^<]*</td><td>)(.*?)(</td></tr>)'
blk,n=re.subn(pat, lambda m: m.group(1)+"<b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 (Caltrans, 12:30 PM today); below the closure, on the Mono side chains or snow tires are required from 3.8 mi west of the US-395 junction to the junction itself (Caltrans, 12:30 PM today) — the Long Barn chain line from this morning&#8217;s read no longer stands in the midday report"+m.group(3), blk, count=1, flags=re.S)
if n==0: raise SystemExit("devils gate row not found")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Thu Dec 24, 2026, 5:28–5:29 AM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Thu Dec 24, 2026, 12:30 PM PT for this Midday Edition · CHP CAD Traffic — Stockton center, read 12:30 PM today (four incidents, all in the Stockton area, no chain-control postings) · Nevada 511 could not be freshly read at midday — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

open(p,"w",encoding="utf-8").write(html)
print("midday build ok",len(html))
