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

html=sub(r'<meta name="fg-edition" content="2026-12-25-evening">','<meta name="fg-edition" content="2026-12-26-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 5:30 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Saturday, December 26, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> 🌨️ Winter Storm Warning in force for the Sierra above 4,000 ft through tonight 10 PM, and a Backcountry Avalanche Warning stands for the Tahoe–central Sierra backcountry through Sun 5 AM — SR-88 remains chained (R-2) over Carson Pass; Saturday in the foothills brings rain and thunderstorms, high near 50 (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Saturday: the storm’s second round — rain and thunderstorms for the foothills, a Winter Storm Warning on the crest through tonight, a backcountry Avalanche Warning above Tahoe, and SR-88 still chained over Carson Pass <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")

lead='''<div><!-- LEAD:BODY --><p>Saturday morning in the foothills, the day after Christmas, and the storm is not done with us. The crest warnings run through tonight, the avalanche forecasters have raised a warning of their own for the backcountry, and down here the day turns wet — rain, then showers and thunderstorms. If the mountains are in your Saturday, read the wire first.</p>
<ul class="lead-board">
<li><b>Roads —</b> Caltrans&#8217; 5:28 AM reports carry no restriction on SR-49, SR-124, SR-104 or SR-26 in the beat — but <b>SR-88 remains under chain control (R-2) from Dew Drop to 5 mi west of Picketts Jct</b>, over Carson Pass: chains required on all vehicles except 4-wheel-drive with snow tires.</li>
<li><b>Weather —</b> No alert stands for the Fiddletown point. Today: rain before 1 PM, then showers and thunderstorms, high near 50 falling to about 47, gusts to 35 mph. Tonight a chance of rain before 8 PM, then partly cloudy, low near 38. The Sierra above 4,000 feet remains under a <b>Winter Storm Warning through tonight 10 PM</b>, and a <b>Backcountry Avalanche Warning</b> (Sierra Avalanche Center, issued 5:15 AM today) covers the central Sierra backcountry between Yuba Pass and Ebbetts Pass through Sunday 5 AM — backcountry only, not ski areas or highways.</li>
<li><b>CHP —</b> The Stockton board (updated 5:28 AM) lists three incidents — a minor-injury collision at N Dustin Rd / Peltier Rd and a hit-and-run with injuries at Mistletoe Ave / N Wilson Way, both in the Stockton area, and foggy conditions at I-205 / I-580 — none in the beat, and no chain-control postings on the board.</li>
<li><b>Chains —</b> Chain control now stands on <b>four crossings</b> — Morgan Summit, Fredonyer Pass, Carson Pass and Conway Summit — plus the open lower stretches of SR-4 and SR-108 below their winter closures. Donner, Echo, Yuba, Beckwourth, Brockway, Luther and Little Truckee all read open at the morning read, with trucks screened for maximum chains on I-80.</li>
<li><b>Today —</b> From the events database below: the Community Observatory in Placerville opens its Public Viewing Night at 7:30 PM — weather permitting, on a night that starts wet — and Jackson&#8217;s light displays and Sutter Creek&#8217;s Miracle on Main carry the night.</li>
<li><b>Tonight —</b> The Moon is a waning gibbous, 89% lit, rising at 8:19 PM; Saturn rides high in the southwest early, but the rain comes first — viewing is a gamble in any late gap, with Jupiter rising about 8:50 PM as skies turn partly cloudy.</li>
</ul><!-- /LEAD:BODY --></div>'''
html=sub(r'<div><!-- LEAD:BODY -->.*?</div>',lead,html,flags=re.S,label="lead body")

s,e=block_span(html,"safety-banner"); html=html[:s]+""+html[e:]
# Zen: final check at build time — Dec 26 pick absent in zen-quotes-used.md; carry Dec 25 saying, flagged in report + catch-up job.
html=sub(r'A Christmas Day saying, and a kind one\.','A Saturday saying, and a kind one — carried over for this morning.',html,label="zen weekday")

safety='''
    <div class="item"><p><b>Backcountry Avalanche Warning — IN FORCE for the central Sierra backcountry through Sunday 5 AM, and Winter Storm Warnings stand on the crest through tonight 10 PM.</b> The Sierra Avalanche Center&#8217;s warning (issued <b>5:15 AM today</b>, relayed by NWS Reno) declares <b>HIGH avalanche danger in the backcountry today and tonight</b> for the central Sierra between Yuba Pass (SR-49) and Ebbetts Pass (SR-4), including the greater Lake Tahoe area — high-intensity snowfall with gale-force winds; it applies to backcountry areas only, not to ski areas or highways. Above it, NWS Sacramento&#8217;s <b>Winter Storm Warning</b> (issued 12:08 PM Dec 25) runs through <b>tonight 10 PM</b> for the Sierra above 4,000 feet, including SR-50 and I-80: an additional <b>1 to 2 feet above 5,000 feet and up to 8 inches between 4,000 and 5,000 feet</b>, minor accumulations possible down to 3,500 feet, southwest gusts to 60 mph, travel very difficult to impossible at times. NWS Reno&#8217;s Tahoe warning runs the same hours: 3 to 10 inches, 10 to 20 above 7,000 feet, ridge gusts to 110 mph. <b>Fiddletown itself carries no alert</b> — the foothill picture is rain and thunderstorms today, high near 50. The desk updates this item every edition while the storm develops.</p><p class="meta">Source: Sierra Avalanche Center backcountry warning via NWS Reno, issued 5:15 AM PT, Dec 26 (in force Sat 5:15 AM – Sun 5:00 AM PT) · NWS Sacramento Winter Storm Warning, issued 12:08 PM PT, Dec 25 (through Sat Dec 26, 10:00 PM PT) · NWS Reno Winter Storm Warning, issued 10:10 AM PT, Dec 25 (through Sat 10:00 PM PT) · NWS alerts for the Fiddletown point (grid STO 66,60), checked 5:28 AM PT, Dec 26 — no alert in effect for the point itself</p></div>
    <div class="item"><p><b>Roads — SR-88 stays chained over Carson Pass; the rest of the beat runs clear, and chain control now stands on four crossings.</b> Caltrans&#8217; 5:28 AM reports: <b>SR-88</b> requires chains on all vehicles except 4-wheel-drive vehicles with snow tires from <b>Dew Drop (Amador Co) to 5 mi west of Picketts Jct (Alpine Co)</b> — the R-2 requirement, over Carson Pass itself. <b>SR-49</b> reports no restrictions in its northern stretch (a southern stretch far south of the beat, from the SR-41 junction to north of Oakhurst, carries chains), and SR-124, SR-104 and SR-26 carry no restriction in the beat; SR-16&#8217;s dense-fog advisory stands west of the beat. <b>I-80</b> over Donner Summit and <b>US-50</b> over Echo Summit read open, with trucks screened for maximum chains on I-80 at Applegate and Mogul. Chain control also stands at Morgan Summit (SR-36, chains or snow tires west of Mineral), Fredonyer Pass (SR-44, chains or snow tires at Eskimo Hill) and Conway Summit (US-395, chains or snow tires), plus the open lower stretches of SR-4 and SR-108 below their winter closures. The full 21-crossing table stands below: <b>seven crossings closed for the winter, four carrying chain control, seven fully open, Mount Rose open on its last fresh read, and two Nevada-side crossings marked check before you go</b>.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-16, SR-36, SR-44, SR-70, SR-267, SR-28, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 5:28 AM PT, Dec 26 · CHP CAD Traffic — Stockton center, read 5:28 AM PT, Dec 26</p></div>
    <div class="item"><p><b>CHP board — three postings at the morning read; none stands in the beat.</b> The Stockton center&#8217;s board, updated <b>5:28:58 AM</b>, lists <b>three incidents</b>: a minor-injury collision at N Dustin Rd / Peltier Rd in the Stockton area (4:23 AM), foggy conditions at I-205 / I-580 (1:23 AM), and a hit-and-run with injuries at Mistletoe Ave / N Wilson Way in the Stockton area (7:02 PM last evening). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Drytown or Volcano, nothing stands on SR-49, SR-88, SR-124, SR-104 or SR-16 in the beat, and there are <b>no chain-control postings on the CHP board</b> — the chain lines above are Caltrans&#8217;.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 5:28 AM PT, Dec 26 (board updated 5:28:58 AM, 3 incidents listed)</p></div>
    <div class="item"><p><b>Weather — no alert in effect for the Fiddletown point; rain, then showers and thunderstorms today, high near 50.</b> At the morning check (5:28 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b> — the warnings above cover the Sierra crest and backcountry. <b>Today:</b> rain before 1 PM, then showers and thunderstorms between 1 and 3 PM, then rain — cloudy, high near 50 falling to about 47 in the afternoon, south wind 5 to 17 mph gusting to 35, precipitation chance 100%. <b>Tonight:</b> a chance of rain before 8 PM, then partly cloudy, low near 38. <b>Sunday:</b> sunny, high near 56 — the break in the storm.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point (grid STO 66,60), checked 5:28 AM PT, Dec 26</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 5:28 AM PT, Dec 26</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('hidden_files/morning-2026-12-26-events.json')) if e.get('slug')}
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 26 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>Saturday in the foothills.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads (546 published rows read this morning). One timed event stands in the beat today — the Community Observatory&#8217;s Public Viewing Night in Placerville at 7:30 PM, on a night that starts wet and turns partly cloudy — and the season-long displays carry the night.</p>\n'
cards=today_intro
for slug in ["community-observatory-viewing-2026-12-26","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026","miracle-on-main-hotel-sutter-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Sat Dec 26:</b> <b>Community Observatory Public Viewing Night</b>, Placerville, 7:30 PM · the season-long light displays run on.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 26</p></div>
    <div class="item"><p><b>Sun Dec 27:</b> no dated event in the beat stands in the database for the day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 26</p></div>
    <div class="item"><p><b>Mon Dec 28:</b> no dated event in the beat stands in the database for the day yet — Jackson&#8217;s season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 26</p></div>
    <div class="item"><p><b>Tue Dec 29:</b> <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM · the season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 26</p></div>
    <div class="item"><p><b>Wed Dec 30:</b> <b>Amador All Stars</b> at Feist Wines, Drytown, 5:00 PM · the season-long light displays run through Dec 31.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 26</p></div>
    <div class="item"><p><b>Thu Dec 31:</b> <b>New Year&#8217;s Eve Dinner at Taste</b>, Plymouth · the season-long light displays close their season tonight.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 26</p></div>
    <div class="item"><p><b>Fri Jan 1:</b> no dated event in the beat stands in the database for New Year&#8217;s Day yet — the desk keeps watching the feed.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 26</p></div>
  '''
html=replace_block(html,"week-events",week)

wire='''
    <div class="item"><p><b>The wire is quiet at the morning check.</b> No new post from the wire&#8217;s watch list has cleared the paper&#8217;s importance bar overnight. This morning&#8217;s standing news is the storm&#8217;s second round — the crest warnings, the backcountry avalanche warning, and SR-88 chained over Carson Pass — all covered above.</p><p class="meta">Source: the Gazette&#8217;s Community Wire watch list · Checked Dec 26</p></div>
  '''
html=replace_block(html,"community-wire",wire)

tasting='''
    <p class="meta" style="margin-bottom:6px">THE WINERY DESK — SPECIAL EVENTS IN THE SHENANDOAH VALLEY &amp; AMADOR WINE COUNTRY · ONLY WHAT THE REST OF THE PAPER HASN&#8217;T ALREADY RUN</p>
    <div class="item"><p><b>C.G. Di Arie, Shenandoah School Road &#8212; pouring today:</b> the tasting room pours <b>today and tomorrow, Sat&#8211;Sun Dec 26&#8211;27, 11 AM&#8211;4:30 PM</b>, with complimentary tastings across the open holiday days — and again Jan 2&#8211;3. It is <b>closed New Year&#8217;s Day (Fri Jan 1)</b>, a Friday it would normally pour. (Regular pattern: Fri&#8211;Mon, 11 AM&#8211;4:30 PM.)</p><p class="meta">Source: hours posted at the winery, photographed Dec 24 &#183; also on the winery&#8217;s Places record</p></div>
    <div class="item"><p><b>No winery event stands in the database for today</b> — the next one is Tapas Tuesday at Krissie Vineyards, Plymouth, Tue Dec 29 at 3:00 PM (in The Week Ahead, above).</p><p class="meta">Source: the winery desk · Checked Dec 26</p></div>
    <div class="item"><p><b>Quiet on the calendar:</b> Cooper Vineyards — the desk&#8217;s home club — publishes no dated event through December; Deaver, Karmère, and Vino Noceto are likewise between events. The desk keeps watching all three.</p><p class="meta">Gazette note · Dec 26</p></div>
    <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>
  '''
html=replace_block(html,"tasting-room",tasting)

# Christmas in the Gold Country retires with this Morning Edition (per the Dec 25 Evening note)
html=sub(r'<a class="ticker-item" href="#gold-country-christmas">🎄 Christmas in the Gold Country</a>','',html,label="christmas ticker")
s0,e0=block_span(html,"gold-country-christmas",tag="section")
# include the preceding h2
hstart=html.rfind('<h2>🎄 Christmas in the Gold Country</h2>',0,s0)
if hstart==-1: raise SystemExit("christmas h2 not found")
html=html[:hstart]+html[e0:]

history='''
    <div class="hist-hl"><p>⭐ <b>1848: the first gold seekers reach Panama on their way to San Francisco — the Gold Rush&#8217;s Panama route opens.</b> The desk dug the record back to 1848, as it does every morning, and today the find is a road-to-California one. On <b>December 26, 1848</b> — weeks after President Polk confirmed the gold reports to Congress — the first party of gold seekers arrived in <b>Panama</b>, bound for San Francisco: sail down to the isthmus, cross it by canoe and mule, then catch a ship north up the Pacific. It was the fastest of the three great roads to the diggings, and the one that filled San Francisco&#8217;s harbor with ships and the Mother Lode with forty-niners through 1849. No in-beat item for this date turned up in the dig — the gold panel is honestly the California find.</p></div>
    <p><b>1776 — Washington wins at Trenton (Dec 26)</b> — the morning after the Christmas-night crossing of the Delaware, Washington&#8217;s 2,400 soldiers surprise and defeat the Hessian garrison at Trenton — the victory that saves the Revolution, 250 years ago today.</p>
    <p><b>1862 — the Mankato execution (Dec 26)</b> — 38 Dakota men are hanged at Mankato, Minnesota, after the Dakota War — the largest mass execution in United States history.</p>
    <p><b>1941 — Churchill addresses Congress (Dec 26)</b> — less than three weeks after Pearl Harbor, Winston Churchill speaks to a joint meeting of the U.S. Congress in Washington.</p>
    <p><b>1946 — the Flamingo opens in Las Vegas (Dec 26)</b> — Bugsy Siegel opens the Flamingo Hotel &amp; Casino on the Strip — the resort that remakes Las Vegas.</p>
    <p><b>2004 — the Boxing Day tsunami (Dec 26)</b> — a magnitude-9.1 earthquake off Sumatra sends a tsunami across the Indian Ocean, killing more than 200,000 people in fourteen countries.</p>
    <p class="meta" style="margin-top:8px">Sources: This Week in California History — &#8220;December 26 · Gold Rush in 1848: The first gold seekers arrived in Panama on their way to San Francisco&#8221; · Britannica / standard references (Trenton, Dec 26, 1776; Mankato, Dec 26, 1862; Churchill&#8217;s address to Congress, Dec 26, 1941; the Flamingo&#8217;s opening, Dec 26, 1946; the Indian Ocean tsunami, Dec 26, 2004) · Checked Dec 26, 2026 · Staged in history/2026-12-26.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 25</h2>','<h2>📜 This Day in History — Dec 26</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 41 · Sat Dec 26, 2026</p>
    <h3 style="margin:4px 0 6px">Toll Road Stake</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;Across the street from this location is a tree stump in which the original stake exists that was used to close off the passage to travelers from Grass Valley to Penn Valley. Drivers who frequented this road had to stop at this location and pay the toll. Once appropriate compensation was provided, the gate would be opened to allow passage.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=39.230117,-121.136467&amp;q=Toll+Road+Stake">On Rough and Ready Highway, Rough and Ready</a> — on the right when traveling west, at or near 14365 Rough and Ready Highway. An E Clampus Vitus marker (erected 2010 by the Wm. Bull Meek – Wm. Morris Stewart Chapter No. 10) in Nevada County.</p>
    <p>The whole toll-road age in one stump: before the public highways, the roads between the mining towns were private turnpikes, and the gate came down until the toll was paid. The stake that worked this gate still sits in its stump across the road. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/toll-road-stake.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=39821">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-26.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn high in the southwest at 8 PM, Jupiter rising later in the evening, the waning gibbous Moon rising at 8:19 PM"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — high in the southwest at 8 PM, up all evening. The Moon, a waning gibbous 89% lit, rises at 8:19 PM in the east, and Jupiter rises about 8:50 PM to take the late night.</p>
    <p>🌕 <b>Moon:</b> waning gibbous — about 89% lit. It set at 9:40 AM today, rises at 8:19 PM tonight and rides most of the night.</p>
    <p><b>Planets up:</b> Saturn takes the early evening, high in the southwest. Jupiter rises later in the evening and is brilliant before dawn. Venus, Mars and Mercury are not evening targets tonight.</p>
    <p><b>Notable:</b> a bright waning gibbous Moon over the night after Christmas, with Jupiter joining it late; no meteor shower competes this week.</p>
    <p><b>Viewing note (honest):</b> today brings <b>rain and thunderstorms, with a chance of rain before 8 PM tonight, then partly cloudy, low near 38</b> — Saturn is a gamble in any early gap through the wet; the clearing later favors the Moon and Jupiter.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 26, 2026 · Staged in sky/2026-12-26.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:19 AM · Sunset 4:48 PM — a 9-hour-29-minute day, holding at the solstice-week floor as the lengthening begins, a minute at a time.</p>
    <p>Moon: waning gibbous — about 89% lit. It set at 9:40 AM today and rises at 8:19 PM tonight, riding most of the night.</p>
    <p>📅 Saturday in the foothills, the day after Christmas. Today, Sat Dec 26, the foothills run on PST (standard time) until March. Ahead on the civic clock: the Sierra Winter Storm Warning runs through tonight 10 PM, the backcountry Avalanche Warning through Sunday 5 AM, the Community Observatory in Placerville opens at 7:30 PM tonight, and New Year&#8217;s Eve falls Thursday, Dec 31.</p>
    <p>Day 360 of 2026 · 5 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

# Album of the Day — Dec 26 pick, verbatim from Music Buddy's page
album='''<!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/bob-marley-the-wailers/3174628">Bob Marley &amp; The Wailers</a> — <a href="https://music.apple.com/us/album/burnin-remastered-2001/1440821911"><i>Burnin&#8217;</i></a> (1973)</b></p>
    <p>A Saturday record from Dave&#8217;s roots-reggae shelf — the last Wailers album with Bob Marley, Peter Tosh and Bunny Wailer together, with &#8220;Get Up, Stand Up,&#8221; &#8220;I Shot the Sheriff&#8221; and &#8220;Burnin&#8217; and Lootin&#8217;.&#8221; Fire and melody in equal measure; the sub will carry the basslines while the Quests float the harmonies.</p>
    <p class="meta">Music Buddy's pick for Saturday, December 26, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->'''
html=sub(r'<!-- ALBUM:BEGIN.*?<!-- ALBUM:END -->',album,html,flags=re.S,label="album")

s0,e0=block_span(html,"sierra-passes")
blk=html[s0:e0]
blk=sub(r'<p>The crest lets go at evening.*?</p>','<p>The storm&#8217;s second round is on the crest this morning: <b>seven crossings are closed for the winter, four carry chain control, seven read fully open, Mount Rose stands open on its last fresh read, and two are marked check before you go</b>. <b>SR-88 over Carson Pass is chained (R-2) from Dew Drop to 5 mi west of Picketts Jct</b> (Caltrans, 5:28 AM today) — chains required on all vehicles except 4-wheel-drive with snow tires, from the upper foothills straight over the pass. Chain control also stands at <b>Morgan Summit</b> (SR-36, chains or snow tires on the climb west of Mineral), <b>Fredonyer Pass</b> (SR-44, chains or snow tires at Eskimo Hill) and <b>Conway Summit</b> (US-395, chains or snow tires over the summit stretch), plus the open lower stretches of SR-4 and SR-108 below their winter closures. <b>I-80 over Donner Summit and US-50 over Echo Summit read open</b> — trucks are screened for maximum chains on I-80 — and Yuba Pass, Beckwourth Pass, Brockway Summit, Luther Pass and Little Truckee Summit all read clear of a chain requirement at the morning read. The winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road. On the Nevada side, Mount Rose Summit carries its last fresh read (Fri Dec 11, 12:11 PM, Nevada 511: open, no chain control) with the read time stated, and Spooner and Daggett carry their last known status the same way — no fresher NDOT read could be obtained this morning. This morning&#8217;s table is refreshed from today&#8217;s 5:28 AM Caltrans reads of every California crossing route. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',blk,flags=re.S,label="passes intro")
rows={
"Morgan Summit":"<b>Chain control</b> — chains or snow tires are required on SR-36 from 3 mi west of Mineral to Mineral, on the climb to the summit (Caltrans, 5:28 AM today); SR-36&#8217;s other chain lines stand in Trinity and Shasta counties, clear of the summit",
"Fredonyer Pass":"<b>Chain control</b> — chains or snow tires are required on SR-44 from Viola to 8 mi west of Old Station, over Eskimo Hill on the approach to the pass (Caltrans, 5:28 AM today)",
"Beckwourth Pass":"<b>Open</b> — SR-70 reports no traffic restrictions at the morning read (Caltrans, 5:28 AM today)",
"Yuba Pass":"<b>Open</b> — SR-49 reports no traffic restrictions in its northern stretch this morning (Caltrans, 5:28 AM today); a southern SR-49 stretch far south of the beat, from the SR-41 junction to north of Oakhurst, carries chains — not this pass. SR-49&#8217;s foothill stretch in the beat is clear",
"Little Truckee Summit":"<b>Open</b> — SR-89 reports no chain requirement on the Truckee-to-Sierraville stretch over the summit at the morning read (Caltrans, 5:28 AM today); SR-89&#8217;s chain lines stand at Bliss State Park and from Markleeville to Woodfords",
"Donner Summit":"<b>Open</b> — I-80 carries no chain requirement at the morning read (Caltrans, 5:28 AM today); eastbound trucks are screened at Applegate and westbound trucks at Mogul — drivers must have maximum chains in their possession — permit loads are prohibited, and all westbound trucks stop at the Nyack brake check",
"Donner Pass":"<b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)",
"Mount Rose Summit":"<b>Open</b> — last fresh read Fri Dec 11, 12:11 PM (Nevada 511): open, no chain control on SR-431; no fresher NDOT read could be obtained this morning, so the row carries that read with its time stated",
"Brockway Summit":"<b>Open</b> — SR-267 reports no traffic restrictions at the morning read (Caltrans, 5:28 AM today)",
"Spooner Summit":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Sat Dec 26; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit",
"Daggett Pass":"<b>Check before you go</b> — no fresh NDOT read could be obtained this morning, Sat Dec 26; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted",
"Echo Summit":"<b>Open</b> — US-50 reports no traffic restrictions at the morning read (Caltrans, 5:28 AM today)",
"Luther Pass":"<b>Open</b> — SR-89 reports no chain requirement on the Picketts Jct stretch over the pass at the morning read (Caltrans, 5:28 AM today); SR-89&#8217;s chain lines stand from Markleeville to Woodfords and at Bliss State Park",
"Carson Pass":"<b>Chain control</b> — chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels on SR-88 from Dew Drop (Amador Co) to 5 mi west of Picketts Jct (Alpine Co) (Caltrans, 5:28 AM today); the CHP board carries no chain-control posting — the line is Caltrans&#8217;",
"Monitor Pass":"<b>Closed</b> — for the winter (seasonal closure, carried with its basis stated: today&#8217;s SR-89 central report prints no line for the pass segment, and the pass stands in its winter closure between the SR-4 and US-395 junctions)",
"Ebbetts Pass":"<b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction (Caltrans, 5:28 AM today); chain control on the open stretch below — chains required except 4-wheel-drive with snow tires from Blue Lake Springs, in Arnold, to the Mt Reba Turnoff (Caltrans)",
"Pacific Grade Summit":"<b>Closed</b> — for the winter, same SR-4 closure (Caltrans, 5:28 AM today)",
"Devil&#8217;s Gate Pass":"<b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 (Caltrans, 5:28 AM today); below the closure, chains are required except 4-wheel-drive with snow tires from Pinecrest to 7.2 mi east of Strawberry, and on the Mono side chains or snow tires are required from 3.8 mi west of the US-395 junction to the junction itself",
"Sonora Pass":"<b>Closed</b> — for the winter, same SR-108 closure (Caltrans, 5:28 AM today)",
"Conway Summit":"<b>Chain control</b> — chains or snow tires are required on US-395 from 8 mi north of Lee Vining to 26 mi north of Conway Summit, the stretch over the summit (Caltrans, 5:28 AM today)",
"Tioga Pass":"<b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 (Caltrans, 5:28 AM today)",
}
for name,status in rows.items():
    pat=r'(<tr><td><b>'+re.escape(name)+r'</b>.*?<td>[^<]*</td><td>)(.*?)(</td></tr>)'
    blk,n=re.subn(pat, lambda m: m.group(1)+status+m.group(3), blk, count=1, flags=re.S)
    if n==0: raise SystemExit(f"pass row not found: {name}")
blk=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Fri Dec 25, 2026,.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing route, read fresh Sat Dec 26, 2026, 5:28 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 5:28 AM today (three incidents, none in the beat, no chain-control postings) · Nevada 511 could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',blk,flags=re.S,label="passes source")
html=html[:s0]+blk+html[e0:]

html=sub(r'<p><b>Today’s joke:</b> Why did Santa go to music school\? …So he could improve his wrapping\.</p>','<p><b>Today’s joke:</b> Why did the snowman call his dog Frost? …Because Frost bites.</p>',html,label="joke")
html=sub(r'<p><b>Yesterday’s riddle: What has one eye but cannot see\? — Answer: A needle\.</b></p>','<p><b>Yesterday’s riddle: What can you hold in your left hand but not in your right? — Answer: Your right elbow.</b></p>',html,label="riddle answer")
html=sub(r'<p style="margin-top:6px"><b>Today’s riddle:</b> What can you hold in your left hand but not in your right\?</p>','<p style="margin-top:6px"><b>Today’s riddle:</b> What has words but never speaks?</p>',html,label="riddle new")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
