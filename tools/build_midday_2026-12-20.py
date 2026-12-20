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

html=sub(r'<meta name="fg-edition" content="2026-12-20-morning">','<meta name="fg-edition" content="2026-12-20-midday">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Midday Edition — published 12:30 PM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌧️ Showers and thunderstorms arriving after 4 PM in the foothills, high near 58 and falling; the Sierra Winter Storm Warning was refreshed at 11:02 AM — 8 to 18 inches above 5,000 feet (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Midday on storm Sunday: the foothills’ dry morning is spent, rain and thunderstorms arrive after 4 PM, the Sierra warning is refreshed with the heaviest snow tonight — and a cappella in Plymouth and tamales in Volcano still run ahead of the weather <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>The storm day is half spent — the foothills kept the dry morning; the afternoon and the Sierra now belong to the weather.</p>
<ul class="lead-board">
<li><b>Roads —</b> Caltrans&#8217; 12:31 PM reports carry no restriction on SR-88, SR-49, SR-124, SR-104, SR-26 or SR-16 in the beat; a dense-fog advisory still stands on SR-16&#8217;s western stretch, west of the beat.</li>
<li><b>Weather —</b> No alert stands for the Fiddletown point: showers and thunderstorms after 4 PM (87% chance), high near 58 falling to around 51, south gusts to 35 mph; tonight showers and thunderstorms before 7 PM, then rain (100%), low near 36. The Sierra above 3,500 feet stands under a <b>Winter Storm Warning through Monday 4:00 PM, refreshed at 11:02 AM</b> — totals trimmed to 2 to 8 inches above 3,500 feet and 8 to 18 above 5,000, winds gusting to 65 mph, the heaviest rates (1 to 3 inches an hour) this evening.</li>
<li><b>CHP —</b> The Stockton board (updated 12:31 PM) holds three incidents, all on SR-99 in the Stockton area — a traffic hazard (12:12 PM), a minor-injury collision at Liberty Rd (11:54 AM) and an unknown-injury collision at Eight Mile Rd (10:36 AM) — nothing in the beat, and no chain-control posting.</li>
<li><b>Chains —</b> No open crossing carries chain control at midday; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, below its winter closure. On I-80, trucks are being screened at Truckee, Mogul and Applegate and must carry maximum chains — the crest is staging for tonight&#8217;s snow.</li>
<li><b>Still ahead today —</b> From the events database below: Christmas A Cappella at Crush Pizzeria in Plymouth at 3:00 PM, the Tamale Class in Volcano at 4:30 PM, Darin Sexton at Feist Wines in Drytown, and Jackson&#8217;s two season-long light displays tonight — all of it ahead of, or under, the arriving rain.</li>
<li><b>Tonight —</b> The waxing gibbous Moon, about 85% lit, rose at 1:38 PM; rain and patchy fog close the sky tonight, and the solstice arrives tomorrow.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

safety='''
    <div class="item"><p><b>Winter Storm Warning — the Sierra above 3,500 feet, in force since 10:00 AM today through Monday 4:00 PM — refreshed at 11:02 AM.</b> The National Weather Service Sacramento reissued the warning this morning (Dec 20, 11:02 AM) with the totals trimmed a notch: heavy snow above 3,500 feet — <b>2 to 8 inches above 3,500 feet, 8 to 18 inches above 5,000</b>, a dusting possible down to 2,000 feet, and southwest winds gusting as high as 65 mph. Snow levels start around 5,000–6,500 feet today and lower to 1,500–3,000 feet by Monday morning; the heaviest snow rates — <b>1 to 3 inches an hour at times</b> — are expected this evening, and blowing snow could make crest travel very difficult to impossible. <b>Fiddletown itself carries no alert</b> and stays on the rain side (next item). Anyone with Sierra travel tonight or Monday should plan around the storm, not through it.</p><p class="meta">Source: National Weather Service Sacramento — Winter Storm Warning for the Sierra above 3,500 feet, issued Dec 20, 11:02 AM PT, checked 12:30 PM PT, Dec 20 · NWS forecast for the Fiddletown point (grid STO 66,60)</p></div>
    <div class="item"><p><b>Weather — no alert in effect for Fiddletown; showers and thunderstorms after 4 PM, rain certain tonight.</b> At the midday check (12:30 PM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b> — the Winter Storm Warning above covers the Sierra crest, not the foothills. <b>This afternoon:</b> showers and thunderstorms after 4 PM, mostly cloudy, high near 58 with temperatures falling to around 51, south wind 8 to 15 mph gusting to 35, chance of precipitation 87%. <b>Tonight:</b> showers and thunderstorms before 7 PM, then rain, low around 36 with temperatures rising to around 39 overnight, south gusts to 37 mph, chance of precipitation 100%. <b>Monday:</b> rain likely (70%), high near 42. <b>Monday night:</b> widespread frost, low near 28.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 12:30 PM PT, Dec 20</p></div>
    <div class="item"><p><b>Roads — Caltrans reports no restrictions on SR-88, SR-49, SR-124, SR-104, SR-26 or SR-16 in the beat at the midday read, and no open crossing carries chain control.</b> The dense-fog advisory on <b>SR-16</b> stands on its western stretch (Colusa/Yolo line to the Yolo/Sacramento line), west of the beat. <b>I-80</b> runs open at Donner Summit, but the storm staging has begun: eastbound and westbound trucks are being screened at Applegate, Truckee and Mogul and must have maximum chains in their possession to proceed, permit loads are prohibited, and all westbound trucks still stop at the brake-check area 0.5 mi west of Nyack. <b>US-50</b> over Echo Summit stands open with no restrictions on the route (a dense-fog advisory stands on its West Sacramento stretch). SR-89 over Luther Pass, SR-267, SR-70 and SR-44 stand open. <b>The winter closures hold</b> on SR-4, SR-108, SR-120 and Monitor Pass, and SR-4&#8217;s open lower stretch (Cottage Springs to the Mt Reba Turnoff) still requires chains on all vehicles except four-wheel-drive with snow tires — the crest&#8217;s only chain requirement. The full 21-crossing table stands below, refreshed at midday — expect it to change when tonight&#8217;s snow reaches the crest.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 12:31 PM PT, Dec 20 · CHP CAD Traffic — Stockton center, read 12:31 PM PT, Dec 20</p></div>
    <div class="item"><p><b>CHP board — three incidents at the midday read; none stands in the beat.</b> The Stockton center&#8217;s board, updated <b>12:31 PM</b>, holds <b>three incidents</b>, all on SR-99 in the Stockton area: a traffic hazard on the northbound SR-99 east frontage road at E Calimyrna Rd (12:12 PM); a minor-injury collision on southbound SR-99 at the Liberty Rd on-ramp (11:54 AM); and a collision with unknown injuries on northbound Hwy-99 at E Eight Mile Rd (10:36 AM). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Drytown or Volcano, nothing stands on SR-49, SR-88, SR-124, SR-104, SR-26 or SR-16 in the beat, and no chain-control posting stands on the board at midday.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 12:31 PM PT, Dec 20 (board updated 12:31:53 PM)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the midday check.</b> No fire incident in the beat appears on the CHP board at midday. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 12:31 PM PT, Dec 20</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

s,e=block_span(html,"today-events"); blk=html[s:e]
blk=blk.replace('(541 published rows read this morning)','(541 published rows read at midday)')
blk=blk.replace('<b>A storm Sunday, front-loaded.</b>','<b>A storm Sunday at midday — the morning ran dry, the rest runs ahead of the rain.</b>')
blk=blk.replace('The day starts early and dry:','The day started early and dry:')
blk=blk.replace('run their second days;','ran their second days;')
html=html[:s]+blk+html[e:]

html=sub(r'<b>The wire is quiet at the morning check\.</b>','<b>The wire is quiet at the midday check.</b>',html,label="cw quiet")
html=sub(r'No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight\.','No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar this morning.',html,label="cw quiet2")
html=html.replace('the Sierra Winter Storm Warning from 10 AM and the foothills rain arriving this afternoon, both covered above.','the Sierra Winter Storm Warning, refreshed at 11:02 AM, and the foothills rain arriving after 4 PM, both covered above.')
html=html.replace('Today&#8217;s public business is in Today in the Foothills: railbikes at 8, the last Volcano Farmers Market at 9, a cappella at 3 and tamales at 4:30.','The rest of today&#8217;s public business is in Today in the Foothills: a cappella at 3 and tamales at 4:30, both ahead of the rain.')

s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest reads the same winter shape this morning:.*?</p>','<p>The crest reads the same winter shape at midday: <b>twelve crossings read fully open, seven are closed for the winter, and two are marked check before you go</b>. <b>SR-88 over Carson Pass stands open with no restrictions reported</b> — Caltrans&#8217; 12:31 PM report carries no restriction — and no open crossing carries chain control; SR-4&#8217;s open lower stretch still requires chains on all vehicles except four-wheel-drive with snow tires, Cottage Springs to the Mt Reba Turnoff, below the winter closure — the crest&#8217;s only chain requirement. I-80 runs open at Donner Summit at midday, but trucks are being screened at Applegate, Truckee and Mogul and must carry maximum chains, and the standing westbound truck brake check west of Nyack holds; US-50 runs open at Echo Summit. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. All of that is expected to change tonight: the refreshed Winter Storm Warning (Safety Wire) brings 8 to 18 inches above 5,000 feet tonight into Monday, and chain control on the crest should be expected. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained at midday. This midday table is refreshed from today&#8217;s 12:31 PM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
blk=blk.replace("(Caltrans, 6:02 AM today)","(Caltrans, 12:31 PM today)")
blk=blk.replace("no fresher NDOT read could be obtained this morning","no fresher NDOT read could be obtained at midday")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Sun Dec 20, 2026, 6:02.*?PT for this Morning Edition.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Sun Dec 20, 2026, 12:31 PM PT for this Midday Edition · CHP CAD Traffic — Stockton center, read 12:31 PM today (three incidents, all on SR-99 in the Stockton area, none in the beat, no chain-control posting) · Nevada 511 could not be freshly read at midday — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

open(p,"w",encoding="utf-8").write(html)
print("midday build ok",len(html))
