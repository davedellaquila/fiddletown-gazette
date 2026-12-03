#!/usr/bin/env python3
import re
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

html=sub(r'<meta name="fg-edition" content="2026-12-02-midday">','<meta name="fg-edition" content="2026-12-02-evening">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Evening Edition — published 5:30 PM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
# Masthead fx rotation: N = 3*5 + 2 = 17; 17 mod 2 = 1 -> fx-snow (evening watermark already dusk)
html=sub(r'<header class="masthead fx-[a-z]+">','<header class="masthead fx-snow">',html,label="masthead fx")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ⚠️ Four CHP incidents in the beat at dusk — collisions on SR-49 and SR-88, a hazard at SR-104 / SR-88; no chain control anywhere; tonight mostly cloudy, low 46°; Thursday rain near certain (98%) (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> A rough hour on the foothill roads at dusk — four incidents in the beat, the passes still open, Ioneberry on tonight, and Thursday&#8217;s rain nearly certain <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The drive home needs care tonight. The CHP Stockton board, read at 5:27 PM, holds <b>four incidents — and all four stand in the beat</b>: no-injury collisions at <b>SR-49 / Sutter Creek Rd</b> (4:50 PM) and <b>SR-88 / Dufrene Rd</b> (5:22 PM), an unknown-injury collision at <b>SR-16 / SR-49</b> (5:00 PM), and a traffic hazard at <b>SR-104 / SR-88</b> (5:09 PM) — the full board is in the Safety Wire; slow down and expect crews on those stretches. The mountains stay kind: <b>Caltrans&#8217; evening reports list no restrictions on SR-88</b> — Carson Pass is open with no chain control, as it has been since midday. The day was <b>mostly sunny, high near 57</b>; <b>tonight turns mostly cloudy, low near 46</b>, and <b>no National Weather Service alert is in effect</b>. Tomorrow is the week&#8217;s wet day: <b>Thursday brings rain and possible thunderstorms, chance of precipitation 98%</b>, high near 51 — then Friday turns sunny again. The day&#8217;s events, built only from the events database, ran to <b>four in-beat events</b>: <b>Christmas in Ioneberry R.F.D.</b> at Cornerstone Church in Ione takes the stage at 5:30 PM tonight, the <b>Amador All Stars</b> play Feist Wines in Drytown, and Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> are lit tonight under the cloud. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

safety='''
    <div class="item"><p><b>Roads — no chain control anywhere; SR-88 over Carson Pass open.</b> Caltrans&#8217; evening reports (5:26 PM) list <b>no traffic restrictions on SR-88, SR-49, SR-124 or SR-104</b> — the chain control that came off Carson Pass at midday stays off into the night. SR-26&#8217;s only control remains one-way traffic for nighttime construction from the SR-99 junction east 10.7 miles in San Joaquin County (8 PM–5 AM, through Dec 4), well west of the beat. On I-80 over Donner Summit there is <b>no chain requirement</b> this evening; all westbound trucks must still stop at the brake-check area west of Nyack. On SR-108&#8217;s open lower stretch, chains are still required from 5 miles west of Long Barn to 6 miles east of Strawberry. The hazard on the roads tonight is not weather — it is the incident cluster in the CHP item below.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-49, SR-124, SR-104, SR-26, I-80 &amp; SR-108, checked 5:26 PM PT, Dec 2 · CHP CAD Traffic — Stockton center, read 5:27 PM PT, Dec 2</p></div>
    <div class="item"><p><b>Weather — no alert in effect; tonight mostly cloudy, Thursday&#8217;s rain nearly certain, with thunderstorms possible.</b> At the evening check (5:26 PM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Tonight:</b> mostly cloudy, low near 46 rising to around 48 overnight, with a slight chance of rain late (12%). <b>Thursday:</b> rain, then showers and thunderstorms, high near 51, chance of precipitation 98% — the week&#8217;s wet day; a slight chance of showers lingers Thursday evening before skies turn partly cloudy, low near 41. <b>Friday:</b> sunny, high near 52 — the storm is a one-day affair.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 5:26 PM PT, Dec 2</p></div>
    <div class="item"><p><b>CHP board — four incidents at the evening read, and all four are in the beat.</b> The Stockton center&#8217;s board, updated <b>5:26 PM</b>, holds <b>four incidents</b>, every one of them on foothill roads — a sharp change from the quiet midday board. In time order: a <b>no-injury collision at <a href="https://maps.apple.com/?q=SR-49+%2F+Sutter+Creek+Rd%2C+Amador+County%2C+CA">SR-49 / Sutter Creek Rd</a></b> (Incident 0214, reported 4:50 PM); an <b>unknown-injury collision at <a href="https://maps.apple.com/?q=SR-16+%2F+SR-49%2C+Plymouth%2C+CA">SR-16 / SR-49</a></b> (Incident 0217, reported 5:00 PM; the log carries no further detail, units assigned 5:04 PM); a <b>traffic hazard at <a href="https://maps.apple.com/?q=SR-104+%2F+SR-88%2C+Amador+County%2C+CA">SR-104 / SR-88</a></b> (Incident 0220, reported 5:09 PM; units en route 5:15 PM); and a <b>no-injury collision at <a href="https://maps.apple.com/?ll=38.585588,-120.238537&amp;q=SR-88+%2F+Dufrene+Rd">SR-88 / Dufrene Rd</a></b> (Incident 0223, reported 5:22 PM; the pin is the CHP report&#8217;s own coordinates). No chain-control posting stands on the board. Drive the evening commute gently on SR-49, SR-88 and SR-104, and expect crews at those four spots.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:27 PM PT, Dec 2</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the evening check.</b> No fire incident in the beat appears on the CHP board this evening. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 5:27 PM PT, Dec 2</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

# Today intro — evening form; four DB cards stand (feed re-verified this evening, unchanged)
s,e=block_span(html,"today-events"); blk=html[s:e]
blk2,n=re.subn(r'<p><b>A mostly sunny Wednesday — four in-beat events today, the evening still ahead\.</b>.*?</p>','<p><b>A mostly sunny Wednesday — four in-beat events today, and the evening is on.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>four in-beat events stand today</b>, listed below as cards in time order, verified against the feed this evening and unchanged from the midday edition. On now: <b>Christmas in Ioneberry R.F.D.</b> at Cornerstone Church in Ione, on stage from 5:30 PM, and Jackson&#8217;s <b>Tunnel of Lights</b> and <b>Great Christmas Light Show</b> lit tonight under a mostly cloudy sky; the <b>Amador All Stars</b> play their Wednesday showcase at Feist Wines in Drytown. Tomorrow&#8217;s look-ahead: the <b>Amador City Holiday Market</b> opens (Dec 3–6), Ioneberry returns at 5:30 PM, and the <b>Fiddletown Community Center holds its Annual Meeting</b> — board at 4:30 PM, membership meeting and elections at 5:30 PM.</p>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("today intro not found")
html=html[:s]+blk2+html[e:]

# Community Wire — two new Dec 2 items at the top (dated items ride; Sierra Oak today-only item stands for tonight)
s,e=block_span(html,"community-wire"); blk=html[s:e]
new_items='''<div class="item"><p><b>Plymouth&#8217;s Angel Tree still has angels waiting — gifts due Dec 7.</b> The City of Plymouth posted at midday that <b>many angels remain on the Angel Tree at City Hall</b>, and the gift drop-off deadline is <b>Monday, December 7</b> — a small errand with a short clock for anyone passing through town this week.</p><p class="meta">Source: <a href="https://www.facebook.com/CityofPlymouthCA">City of Plymouth, California - Government — Facebook post, 12:03 PM PT, Dec 2</a> · Summarized by the Gazette</p></div><div class="item"><p><b>The Community Center says thank you for Giving Tuesday.</b> The Fiddletown Community Center posted this morning thanking everyone who <b>renewed memberships, came out for Giving Tuesday on Dec 1, and gave</b> — the porch day that opened the Center&#8217;s December.</p><p class="meta">Source: <a href="https://www.facebook.com/fiddletown">Fiddletown Community Center — Facebook post, 9:06 AM PT, Dec 2</a> · Summarized by the Gazette</p></div>'''
html=html[:s]+new_items+blk+html[e:]

# Star Chart viewing note refresh for evening conditions (box otherwise carried forward)
html=sub(r'<p><b>Viewing note \(honest\):</b> this afternoon is <b>mostly sunny, high near 58</b>, and tonight turns <b>mostly cloudy, low near 43</b> — cloud may veil Saturn at times this evening\. Try the early evening gaps; the moonless sky stays dark either way\.</p>','<p><b>Viewing note (honest):</b> tonight is <b>mostly cloudy, low near 46</b> — cloud will veil Saturn for stretches this evening. Take the gaps when they open; the moonless sky stays dark behind them, and Thursday&#8217;s rain closes the sky tomorrow night.</p>',html,label="star viewing note")

# Almanac civic note refresh (sun/moon facts unchanged)
html=sub(r'A mostly sunny Wednesday in the foothills\.','A mostly sunny Wednesday in the foothills, closing under cloud.',html,label="almanac note")

# Sierra Passes — FULL fresh rebuild (standing instruction through Sun Dec 6 Evening)
html=sub(r'<p>The desk re-read <b>all 21 crossings fresh at midday</b>.*?</p>','<p>The desk re-read <b>all 21 crossings fresh this evening</b> — and the picture holds from midday: <b>SR-88 over Carson Pass is open with no restrictions</b> (Caltrans, 5:26 PM today; see the Safety Wire), joining <b>SR-49 over Yuba Pass and I-80 over Donner Summit, both clear of chain control</b> — I-80&#8217;s only standing order is the westbound truck brake check west of Nyack. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road; SR-108&#8217;s open lower stretch still carries chain control (Long Barn to Strawberry); and the three Nevada-side passes stay marked Check before you go — NDOT could not be freshly read this evening, so those rows carry their last known status with its read time stated, never a silent carry. Eleven crossings read fully open, and no crossing carries a chain-control row this evening. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
T="5:30 PM today"
rows=[
 (r'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td>.*?</td></tr>',
  '<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td><b>Open</b> — no restrictions at the pass (Caltrans, '+T+'); one-way controlled traffic on SR-36&#8217;s coast stretch in Humboldt County (slide removal and emergency work)</td></tr>'),
 (r'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td>.*?</td></tr>',
  '<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td><b>Open</b> — no restrictions reported on SR-44 (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td>.*?</td></tr>',
  '<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td><b>Open</b> — no restrictions at the pass (Caltrans, '+T+'); nighttime one-way controlled traffic on SR-70 near the Plumas/Lassen county line for utility work (7 PM–7 AM, through Dec 4)</td></tr>'),
 (r'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td>.*?</td></tr>',
  '<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td><b>Open</b> — no restrictions reported on SR-49 (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td><b>Open</b> — no restrictions reported on SR-89 north of Truckee (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Open</b> — no chain requirement posted this evening (Caltrans, '+T+'); all westbound trucks are required to stop at the brake-check area 0.5 mi west of Nyack, to reduce the risk of brake fires</td></tr>'),
 (r'<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td><b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this evening)</td></tr>'),
 (r'<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this evening, Wed Dec 2; last known (Nov 30): no current condition report for SR-431 (segments last updated Nov 3–21), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td>.*?</td></tr>',
  '<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td><b>Open</b> — no restrictions reported on SR-267 (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this evening, Wed Dec 2; last known (Nov 30): no fresh NDOT report for the Nevada side; Caltrans lists no restrictions on US-50 this evening</td></tr>'),
 (r'<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this evening, Wed Dec 2; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td>.*?</td></tr>',
  '<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td><b>Open</b> — no restrictions reported on US-50 at the pass (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td><b>Open</b> — no restrictions reported on SR-89 (Caltrans, '+T+'; the SR-89 report&#8217;s only closure is Monitor Pass, below)</td></tr>'),
 (r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td>.*?</td></tr>',
  '<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Open</b> — no restrictions on SR-88 this evening (Caltrans, '+T+'); the chain control lifted at midday stays off</td></tr>'),
 (r'<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td>.*?</td></tr>',
  '<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td><b>Closed</b> — for the winter, US 395 to SR-4 (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, Mt. Reba turnoff to SR-89 (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td>.*?</td></tr>',
  '<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, same SR-4 closure (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, 6 mi east of Strawberry to US 395 (Caltrans, '+T+')</td></tr>'),
 (r'<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td>.*?</td></tr>',
  '<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, same SR-108 closure (Caltrans, '+T+'); chain control on the open lower stretch — chains required on all vehicles except 4-wheel-drive with snow tires, 5 mi west of Long Barn to 6 mi east of Strawberry</td></tr>'),
 (r'<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td>.*?</td></tr>',
  '<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td><b>Open</b> — no restrictions reported on US-395 in the northern area, this summit&#8217;s stretch included (Caltrans, '+T+'); chains or snow tires are required far south in Mono County, from 8 mi north of SR-203 to the SR-158 junction</td></tr>'),
 (r'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td>.*?</td></tr>',
  '<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td><b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, '+T+')</td></tr>'),
]
for pat,repl in rows:
    html=sub(pat,repl,html,flags=re.S,label="pass row "+pat[12:40])
html=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Wed Dec 2, 2026, 12:30 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Wed Dec 2, 2026, 5:30 PM PT for this Evening Edition · CHP CAD Traffic — Stockton center, read 5:27 PM today (four incidents, all in the beat, no chain-control posting) · NDOT could not be freshly read this evening — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

open(p,"w",encoding="utf-8").write(html)
print("evening build ok",len(html))
