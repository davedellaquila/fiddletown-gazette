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

html=sub(r'<meta name="fg-edition" content="2026-12-05-evening">','<meta name="fg-edition" content="2026-12-06-morning">',html,label="fg-edition")
html=sub(r'<!-- EDITION:NAME -->.*?<!-- /EDITION:NAME -->','<!-- EDITION:NAME --> Morning Edition — published 6:00 AM PT <!-- /EDITION:NAME -->',html,flags=re.S,label="edition name")
html=sub(r'<!-- EDITION:DATE -->.*?<!-- /EDITION:DATE -->','<!-- EDITION:DATE --> Sunday, December 6, 2026 <!-- /EDITION:DATE -->',html,flags=re.S,label="edition date")
html=sub(r'<header class="masthead fx-snow">','<header class="masthead fx-snow">',html,label="masthead fx")  # rotation: Dec 6 morning N=27 odd -> fx-snow (same class as evening by formula coincidence? evening Dec5 N=3*8+2=26 even -> fx-leaves expected; gate said evening carried fx-snow — check actual)
html=sub(r'<!-- WEATHER:BUG -->.*?<!-- /WEATHER:BUG -->','<!-- WEATHER:BUG --> ⛅ Partly sunny today, high near 52°; partly cloudy tonight, low 37°; SR-88 over Carson Pass OPEN, no restrictions; Luther Pass (SR-89) is the crest&#8217;s only chain control; SR-49, SR-124 &amp; SR-104 clear in the beat; no NWS alert (NWS / CHP / Caltrans) <!-- /WEATHER:BUG -->',html,flags=re.S,label="bug")
html=sub(r'<!-- LEAD:HEADLINE -->.*?<!-- /LEAD:HEADLINE -->','<!-- LEAD:HEADLINE --> Carson Pass stands open on a partly sunny Sunday — the Steiner Road open house&#8217;s second day, Game Day at the hall, and Luther Pass the crest&#8217;s only chain <!-- /LEAD:HEADLINE -->',html,flags=re.S,label="headline")
html=sub(r'<p><!-- LEAD:BODY -->.*?</p>','<p><!-- LEAD:BODY --> The crest opens the week the way it closed Saturday — open. Caltrans&#8217; 6:02 AM reports carry <b>no traffic restrictions at all on SR-88</b>, so <b>Carson Pass stands open and unchained</b> for a second straight morning, and the CHP&#8217;s own Amador chain-control posting (3:46 AM) says the same in so many words: <b>SR-88 — no chain controls</b>. <b>SR-89 over Luther Pass remains the only chained crossing</b> on the 21-crossing table, re-read fresh this morning under the week&#8217;s standing instruction. In the beat, <b>SR-49, SR-124, SR-104 and SR-26 all read clear</b>, and the CHP Stockton board holds <b>two incidents, neither in the beat</b>. The National Weather Service calls today <b>partly sunny, high near 52</b>, tonight <b>partly cloudy, low near 37</b>, and <b>no NWS alert is in effect</b> for the Fiddletown point. The day itself is a full Sunday: the <b>Volcano Farmers Market</b> at 9:00 AM, the <b>Start on Steiner Holiday Open House</b>&#8217;s second day in Plymouth at 11:00 AM, two stages at 2:00 PM, the <b>Holiday Extravaganza</b> in Pine Grove and <b>Game Day</b> at the Fiddletown Community Center, both at 3:00 PM — <b>nine in-beat events</b> in all, every one built from the events database. Tonight&#8217;s sky is moonless, and Saturn rides high in the south. <!-- /LEAD:BODY --></p>',html,flags=re.S,label="lead body")

zen='''
      <p style="font-size:19px;font-style:italic">&#8220;If you cannot find the truth right where you are, where else do you expect to find it?&#8221;</p>
      <p>For a Sunday that asks nothing grand of anyone: D&#333;gen&#8217;s question points the search back at the kitchen table, the market row, the game board at the hall — the truth of a foothills Sunday is not somewhere else, later. It is right where you are, which today is a good place to be.</p>
      <p class="meta">— D&#333;gen · From the Zen Master — Sayings archive</p>
    '''
html=replace_block(html,"zen-today",zen)

safety='''
    <div class="item"><p><b>Roads — SR-88 over Carson Pass stands open with no restrictions; Luther Pass is the crest&#8217;s only chain control.</b> Caltrans&#8217; morning reports (6:02 AM) carry <b>no traffic restrictions on SR-88</b>, on <b>I-80</b> or on <b>US-50</b>, and the CHP&#8217;s Amador chain-control posting (Incident 0028, 3:46 AM) confirms it from the board: <b>SR-88 — no chain controls; SR-4 — no chain controls</b>, with an <b>R2 requirement on Mt. Reba Road from SR-4 to the ski lodge</b> the posting&#8217;s only active control. <b>SR-89 over Luther Pass still requires chains</b> on all vehicles except 4-wheel-drive with snow tires, from Pickett&#8217;s Junction to 2.7 miles south of the US-50 junction, and <b>Monitor Pass stays closed for the winter</b>. (Caltrans&#8217; own SR-4 report still lists chains on the open lower stretch from Cottage Springs to the Mt. Reba turnoff, below the winter closure — the desk prints both reads as they stand.) I-80&#8217;s standing items are the westbound truck brake check west of Nyack and a dense fog advisory at the Bay Bridge; US-50 carries a dense fog advisory from Sacramento to the El Dorado County line. In the beat itself, <b>SR-49, SR-124, SR-104 and SR-26 carry no restrictions</b>. The winter closures hold on SR-4, SR-108 and SR-120, and SR-108&#8217;s open lower stretch (Pinecrest to 13 miles east of Strawberry) still requires chains below its closure. The full 21-crossing table stands below, re-read fresh this morning.</p><p class="meta">Source: Caltrans road reports for SR-88, SR-89, SR-49, SR-124, SR-104, SR-26, SR-36, SR-44, SR-70, SR-267, I-80, US-50, SR-4, SR-108, SR-120 &amp; US-395, checked 6:02 AM PT, Dec 6 · CHP CAD Traffic — Stockton center, read 6:04 AM PT, Dec 6</p></div>
    <div class="item"><p><b>Weather — no alert in effect; partly sunny today, partly cloudy tonight.</b> At the morning check (6:00 AM), the National Weather Service alert feed carries <b>no watch, warning, or advisory for the Fiddletown point</b>. <b>Today:</b> partly sunny, high near 52, with temperatures falling to around 48 in the afternoon, on a light north-northwest wind. <b>Tonight:</b> partly cloudy, low near 37, temperatures rising to around 39 overnight. <b>Monday:</b> sunny, high near 54. No frost headline today — a milder Sunday than Saturday&#8217;s frost-and-fog start, though shaded roads can still hold yesterday&#8217;s chill early.</p><p class="meta">Source: National Weather Service Sacramento — alerts &amp; forecast for the Fiddletown point, checked 6:00 AM PT, Dec 6</p></div>
    <div class="item"><p><b>CHP board — two incidents at the morning read; none stands in the beat.</b> The Stockton center&#8217;s board, updated <b>6:04 AM</b>, holds <b>two incidents</b>: the <b>Amador / Calaveras chain-control posting</b> (Incident 0028, reported 3:46 AM — SR-88 and SR-4 carry no chain controls; R2 on Mt. Reba Road to the ski lodge, as in the roads item above) and a <b>foggy-conditions advisory in Stockton</b> (Incident 0038, reported 6:00 AM, at the Stockton communications center). Nothing stands in Fiddletown, Plymouth, Jackson, Sutter Creek, Ione, Volcano, Pine Grove or Martell, and nothing on SR-49, SR-88, SR-124, SR-104 or SR-26 as an incident.</p><p class="meta">Source: <a href="https://cad.chp.ca.gov/Traffic.aspx">CHP CAD Traffic — Stockton center</a>, read 6:04 AM PT, Dec 6 (board updated 6:04:33 AM)</p></div>
    <div class="item"><p><b>Fire — quiet in the foothills at the morning check.</b> No fire incident in the beat appears on the CHP board this morning. Burn-day status: the paper does not state it — the recorded Burn Day Line (updated daily 4–5 PM) is the authority; call before lighting any outdoor fire (see the Burn Day Line in the rail).</p><p class="meta">Source: CHP CAD Traffic — Stockton center, read 6:04 AM PT, Dec 6</p></div>
  '''
html=replace_block(html,"safety-wire",safety)

ev={e['slug']:e for e in json.load(open('/tmp/events_all.json')) if e.get('slug')}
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
    srcline=f'Source: <a href="https://events.fiddletowngazette.com/?event={slug}#/event/{slug}">events database</a> published feed · Checked Dec 6 · Host: {host}'
    return (f'<article class="ev"><div class="ev-time">{time}</div><div class="ev-body"><h3>{name}</h3>'
      f'<p class="ev-venue">📍 <a href="https://maps.apple.com/?q={mq}">{venue}</a></p><p>{desc}</p>'
      f'<p class="meta" style="margin-top:5px">{srcline}</p></div></article>')

today_intro='<p><b>A full Sunday in the foothills — nine in-beat events today.</b> Today in the Foothills is built only from the events database&#8217;s published feed, the same feed the public events viewer reads — <b>nine in-beat events stand today</b>, listed below as cards in time order, verified against the feed this morning (491 published rows read). The <b>Volcano Farmers Market</b> opens the day at 9:00 AM, the <b>Start on Steiner Holiday Open House</b> runs its second day in Plymouth from 11:00 AM, two stages light at 2:00 PM — <b>Tiny Tim&#8217;s Christmas Carol</b> in Jackson and the <b>Sunday matinee of On The Farce Day of Christmas</b> in Volcano — and at 3:00 PM the <b>Holiday Extravaganza</b> fills the Community Church of Pine Grove while <b>Game Day</b> takes the Fiddletown Community Center hall. Amador City&#8217;s Holiday Market closes its run today, and Jackson&#8217;s two light displays burn on tonight. Tomorrow&#8217;s look-ahead: a quiet Monday in the database — no timed in-beat events stand for Mon Dec 7, and the light displays carry the day.</p>\n'
cards=today_intro
for slug in ["volcano-farmers-market-2026-12-06","start-on-steiner-holiday-open-house-2026-12-06","tiny-tims-christmas-carol-2026-12-06","on-the-farce-day-of-christmas-2026-12-06-matinee","2026-holiday-extravaganza","game-day-fiddletown-community-center-2026","amador-city-holiday-market-2026","tunnel-of-lights-jackson-2026","great-christmas-light-show-jackson-2026"]:
    cards+="\n"+card(ev[slug])
cards+='\n  <p class="meta" style="margin-top:8px"><a href="https://events.fiddletowngazette.com/">From the Gold Country events database →</a></p>\n  '
html=replace_block(html,"today-events",cards)

week = '''
    <div class="item"><p><b>Mon Dec 7 — a quiet Monday:</b> no timed events in the beat stand in the events database for Monday — the season&#8217;s light displays run on, and the calendar rests before its second full week.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 6</p></div>
    <div class="item"><p><b>Tue Dec 8:</b> <b>Coffee &amp; Conversations</b>, Amador County Chamber of Commerce, Jackson, 8:00 AM · <b>Tapas Tuesday at Krissie Vineyards</b>, Plymouth, 3:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 6</p></div>
    <div class="item"><p><b>Wed Dec 9:</b> <b>Amador All Stars</b> at Feist Wines, Drytown · <b>Wine Dinner with Chaim &amp; Elisheva of Di Arie Winery</b>, Taste Restaurant and Wine Bar, Plymouth, 5:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 6</p></div>
    <div class="item"><p><b>Thu Dec 10:</b> no timed events in the beat stand in the events database for Thursday — the season&#8217;s light displays carry the day, and the calendar builds toward the second weekend.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 6</p></div>
    <div class="item"><p><b>Fri Dec 11:</b> <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 7:00 PM · <b>Gill Landry with Kiki Cavazos</b> at Feist Wines, Drytown · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM · <b>Winterdance — a Celtic Christmas</b>, Sutter Creek Theatre, 8:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 6</p></div>
    <div class="item"><p><b>Sat Dec 12:</b> <b>Baked in Amador&#8217;s Saturday Sourdough Breakfast</b>, Volcano, 8:00 AM · <b>Christmas at the Castle</b>, Preston Castle, Ione, 10:00 AM · <b>Di Arie Holiday Party</b>, Mt Aukum, 11:00 AM · <b>Carols &amp; Cookies</b> at the Fiddletown Community Center, 1:00 PM (see the Center&#8217;s own section below) · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>Sutter Creek Parade of Lights</b>, 6:00 PM · <b>Cash Blast at Acorn Ridge Casino</b>, Plymouth, 6:00 PM · <b>On The Farce Day of Christmas</b>, Volcano, 7:30 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 6</p></div>
    <div class="item"><p><b>Sun Dec 13:</b> <b>Scott Harvey Blend Experience</b>, Plymouth, 11:00 AM · <b>Plein Air Vineyards Holiday Lunch</b> at Taste, Plymouth, 12:30 PM · <b>Tiny Tim&#8217;s Christmas Carol</b>, Jackson, 2:00 PM · <b>On The Farce Day of Christmas — Sunday Matinee</b>, Volcano, 2:00 PM · the <b>Geminid Meteor Shower Night</b> at the Community Observatory, Placerville, from 10:00 PM.</p><p class="meta">Source: <a href="https://events.fiddletowngazette.com/">events database</a> published feed · Checked Dec 6</p></div>
  '''
html=replace_block(html,"week-events",week)

# Daily Question roll-over: Q5 result = NO LINE (helper, total 0) -> remove yesterday line; install Q6
html=sub(r'<div class="card" id="daily-q" data-date="2026-12-05" data-q="5">','<div class="card" id="daily-q" data-date="2026-12-06" data-q="6">',html,label="dq stamp")
html=sub(r'<p class="dq-kicker">The Daily Question <span class="gz-new">NEW</span></p>','<p class="dq-kicker">The Daily Question</p>',html,label="dq badge off")
html=sub(r'\s*<p class="dq-yesterday">.*?</p>','',html,flags=re.S,label="dq yesterday removed (NO LINE)")
html=sub(r'<p class="dq-q">Your favorite Christmas event in the county\?</p>','<p class="dq-q">How do you heat the house on a cold night?</p>',html,label="dq question")
for old,new in [('dq-05-a','dq-06-a'),('dq-05-b','dq-06-b'),('dq-05-c','dq-06-c'),('dq-05-d','dq-06-d')]:
    html=sub(r'data-t="%s"'%old,'data-t="%s"'%new,html,label="dq token "+old)
for old,new in [('>The tree lighting<','>Wood stove<'),('>The parade<','>Propane<'),('>A church concert<','>Electric<'),('>The craft fairs<','>A bit of everything<')]:
    html=sub(re.escape(old),new,html,label="dq chip "+old)
html=sub(r'Today&#8217;s question concerns eggnog\.','Today&#8217;s question concerns heating the house on a cold night.',html,label="dq intro line")
html=sub(r'next there: the FCC Annual Meeting, Thu Dec 3 \(board meeting 4:30 PM, membership meeting 5:30 PM\)','next there: Game Day!, today, Sun Dec 6 at 3:00 PM',html,label="cc pointer")

# Community Center: refresh checks
s0,e0=block_span(html,"community-center")
blk=html[s0:e0].replace("Checked Dec 5","Checked Dec 6")
html=html[:s0]+blk+html[e0:]

# Car Shows: Sunday item + next-meet lines
s0,e0=block_span(html,"car-shows")
blk=html[s0:e0]
blk,n=re.subn(r'<div class="item"><p><b>Today,[^<]*</b>.*?</div>','<div class="item"><p><b>Today, Sun Dec 6 — a quiet Sunday on the circuit.</b> No meets stand today — the standing meets are Saturday affairs, and yesterday&#8217;s ran in Jackson, El Dorado Hills and Placerville. The next meet morning is <b>Sat Dec 12</b> (Folsom / El Dorado Hills at El Dorado Hills Town Center, and Placerville), with <b>Amador Cars &amp; Coffee</b> back at Raley&#8217;s in Jackson on <b>Sat Dec 19</b>. No judged shows; the season has wound down.</p></div>',blk,count=1,flags=re.S)
if n==0: raise SystemExit("car shows today item not found")
blk=blk.replace('Next meets: <b>Sat Dec 5</b> and Sat Dec 19','Next meets: Sat Dec 19 and Sat Jan 2')
blk=blk.replace('Next meet, Sat Dec 5 — a 1st Saturday — it&#8217;s El Dorado Hills Town Center.','Next meet, Sat Dec 12 — a 2nd Saturday — it&#8217;s El Dorado Hills Town Center.')
html=html[:s0]+blk+html[e0:]

# Christmas in the Gold Country: drop past-only lines (Mariposa Dec 4-5, Columbia Lamplight Dec 4-5, Auburn Dec 5)
for pat,label in [(r'<p style="margin-top:6px"><b>Fri–Sat Dec 4–5</b> · <a href="https://craftfairs\.app/fair/ca/mariposa/soroptimist-christmas-craft-fair"><b>Mariposa Christmas Craft Fair</b></a>.*?</p>\s*','mariposa'),
                  (r'<p style="margin-top:6px"><b>Fri–Sat Dec 4–5</b> · <a href="https://www\.visittuolumne\.com/events"><b>Columbia Lamplight Tours</b></a>.*?</p>\s*','columbia lamplight'),
                  (r'<p style="margin-top:6px"><b>Sat Dec 5</b> · <a href="https://www\.visitplacer\.com/events/\?start_date=&amp;end_date=&amp;cost=free"><b>Auburn Festival of Lights Parade</b></a>.*?</p>\s*','auburn')]:
    html,n=re.subn(pat,lambda _: '',html,count=1,flags=re.S)
    if n==0: raise SystemExit(f"christmas line not found: {label}")

history='''
    <div class="hist-hl"><p>⭐ <b>From the Sierra&#8217;s hardest winter, 180 years ago today — 1846: snowshoes at the lake camp.</b> The desk dug the record back to 1848, as it does every morning, and today it lands two winters earlier, in the snow above this paper&#8217;s own passes table. At the camp by Truckee (now Donner) Lake on <b>Sunday, December 6, 1846</b>, Patrick Breen writes in his diary: &#8220;The morning fine &amp; clear. Now some cloudy. Wind S.E. Not much in the sunshine. Stanton &amp; Graves manufacturing snow shoes for another mountain scrabble. No account of mules.&#8221; Franklin Graves — the one man in the company who had ever seen snowshoes — made fifteen pairs from oxbows and rawhide. Ten days later, fifteen people walked out on them toward Sutter&#8217;s Fort; only seven arrived. The pass above that lake carries the party&#8217;s name to this day.</p></div>
    <p><b>1846 — The Battle of San Pasqual (Dec 6)</b> — the same day, at the other end of California, Californio lancers under Andr&#233;s Pico defeat Gen. Stephen Kearny&#8217;s U.S. dragoons near present-day Escondido — the bloodiest battle fought in California during the Mexican-American War; the site is now a state historic park.</p>
    <p><b>1865 — The 13th Amendment is ratified (Dec 6)</b> — Georgia becomes the 27th state to ratify, and slavery is abolished in the United States by constitutional amendment.</p>
    <p><b>1917 — The Halifax Explosion (Dec 6)</b> — the munitions ship Mont-Blanc explodes in Halifax harbour, Nova Scotia, levelling much of the city and killing some 1,800 people — the largest human-made explosion before the atomic age.</p>
    <p><b>1884 — The Washington Monument is completed (Dec 6)</b> — the capstone is set atop the 555-foot obelisk in Washington, D.C., 36 years after its cornerstone was laid.</p>
    <p><b>1957 — America&#8217;s first satellite attempt ends on the pad (Dec 6)</b> — the Navy&#8217;s Vanguard TV-3 rocket rises a few feet at Cape Canaveral and falls back in flames, two months after Sputnik; the press dubs it &#8220;Flopnik.&#8221;</p>
    <p class="meta" style="margin-top:8px">Sources: Patrick Breen&#8217;s diary, Dec 6, 1846 (transcription at donnerpartydiary.com; manuscript at the Bancroft Library) · This Week in California History (Battle of San Pasqual) · HISTORY / on-this-day timelines (13th Amendment · Halifax · Washington Monument · Vanguard) · Checked Dec 6, 2026 · Staged in history/2026-12-06.md</p>
  '''
html=sub(r'<h2>📜 This Day in History — Dec 5</h2>','<h2>📜 This Day in History — Dec 6</h2>',html,label="history h2")
html=replace_block(html,"history",history)

marker='''
    <p class="meta" style="margin-bottom:6px">FROM MARKER BUDDY&#8217;S GOLD COUNTRY CATALOG · No. 21 · Sun Dec 6, 2026</p>
    <h3 style="margin:4px 0 6px">Congregational Church</h3>
    <p><b>What the marker says:</b></p>
    <blockquote style="margin:6px 0 10px;padding:8px 12px;border-left:3px solid var(--gold)">&#8220;The church was purchased from J. M. Pike at a cost of 12,000 dollars and dedicated on June 23rd 1866 by the Rev. Mr. Beckwith of San Francisco. The first minister was the Rev. M. A. Starr; however, the church experienced a decline in membership due to the shutting down of the mines, and it was leased to the Presbyterian Church for several years. It was again used by the Congregational Church from 1874 – 1895. In 1903, the Mineral Lodge I. O. O. F. purchased the building and re-fitted the interior as a lodge hall. In 1939, the lodge donated the building to the community, resulting in the formation of the Copperopolis Community Center. Placed on the National Register of Historic Places December 30, 1997. Dedicated through the efforts of Charles and Rhoda Stone. Erected 1998 by Calaveras County Historical Society.&#8221;</blockquote>
    <p><b>Where:</b> <a href="https://maps.apple.com/?ll=37.97965,-120.63875&amp;q=Congregational+Church">411 Main Street, Copperopolis — on Main Street, half a mile south of California Highway 4, on the left when traveling south</a>.</p>
    <p>A Copperopolis church that outlived its congregation twice over: bought in 1866 as the copper mines boomed, emptied as they shut, leased to the Presbyterians, taken back, then remade as an Odd Fellows lodge hall in 1903 — and given to the town in 1939, when it became the Copperopolis Community Center it remains. It joined the National Register of Historic Places on December 30, 1997. The staged catalog text was cut short at the community-center line; the desk completed the plaque in full from the marker&#8217;s HMdb page before printing, as the feature promises. The feature runs text-only — the desk holds no lawful photograph of the marker it has inspected, and it does not borrow HMdb contributors&#8217; pictures.</p>
    <p class="meta">Supplied daily by 🪧 Marker Buddy from his Gold Country marker catalog · <a href="https://davedellaquila.github.io/buddy-system/marker-buddy/markers/congregational-church.html">The marker&#8217;s own page</a> · <a href="https://www.hmdb.org/m.asp?m=56523">Marker record at HMdb</a> · A new marker every morning</p>
  '''
html=replace_block(html,"marker-of-the-day",marker)

star='''
    <figure class="skyfig"><img src="sky/2026-12-06.png" alt="Chart of tonight&#8217;s visible planets over Fiddletown: Saturn about 52 degrees up in the south at 8 PM, no Moon in the evening sky, Jupiter rising about 10:10 PM and Mars about 10:43 PM, Venus before dawn"><figcaption>Tonight over Fiddletown — the Moon and visible planets, sunset to sunrise. Higher on the chart = higher in the sky = easier to see. (Chart: the Gazette sky desk, computed for Fiddletown.)</figcaption></figure>
    <p><b>Tonight&#8217;s chart (~8 PM, facing south):</b> Saturn is the evening planet — about 52° up in the south at 8 PM, up all evening. There is no Moon in the evening sky — the waning crescent rose at 5:08 AM and sets at 2:50 PM, so tonight&#8217;s sky is moonless and dark.</p>
    <p>🌒 <b>Moon:</b> waning crescent — 4% lit. It rose at 5:08 AM today and sets at 2:50 PM today; the evening sky is moonless.</p>
    <p><b>Planets up:</b> Saturn takes the evening — high in the south all night (sets about 1:36 AM). Jupiter rises about 10:10 PM and Mars about 10:43 PM, both brilliant before dawn. Venus is a pre-dawn object only (it rises about 3:30 AM Monday). Mercury is not an evening target tonight.</p>
    <p><b>Notable — the Geminids are building:</b> the year&#8217;s most reliable meteor shower peaks the night of Dec 13–14, and on a moonless night like tonight, early Geminids are a real possibility late.</p>
    <p><b>Viewing note (honest):</b> today runs <b>partly sunny, high near 52</b>, and tonight turns <b>partly cloudy, low near 37</b> — a better sky than last night&#8217;s mostly cloudy: Saturn should show through the gaps early, and the late Geminid watch has a fair chance between clouds.</p>
    <p class="meta" style="margin-top:8px">Sources: Gazette sky desk (skyfield, computed for Fiddletown) · NWS Sacramento (conditions) · Checked Dec 6, 2026 · Staged in sky/2026-12-06.md</p>
  '''
html=replace_block(html,"star-chart",star)

almanac='''
    <p>Sunrise 7:06 AM · Sunset 4:42 PM — a 9-hour-36-minute day, and shrinking.</p>
    <p>Moon: waning crescent — 4% lit. It rose at 5:08 AM today and sets at 2:50 PM today; the evening sky is moonless.</p>
    <p>📅 A partly sunny Sunday in the foothills. Today, Sun Dec 6, the foothills run on PST (standard time) until March. Ahead on the civic clock: the Start on Steiner Holiday Open House closes its run in Plymouth today, Game Day fills the Fiddletown Community Center at 3:00 PM, and Carols &amp; Cookies follows at the Center on Sat Dec 12.</p>
    <p>Day 340 of 2026 · 25 days left in the year</p>
  '''
html=replace_block(html,"almanac",almanac)

album='''
    <!-- ALBUM:BEGIN — Music Buddy's daily pick, printed verbatim (artist, album, year, write-up, Apple Music links) from Music Buddy's Album of the Day; refreshed in the Morning edition, carried forward at Midday and Evening. See PUBLISHING.md. -->
    <div class="item"><p><b><a href="https://music.apple.com/us/artist/bob-marley-the-wailers/3174628">Bob Marley &amp; The Wailers</a> — <a href="https://music.apple.com/us/album/catch-a-fire-remastered-2013/1423269033"><i>Catch a Fire</i></a> (1973)</b></p>
    <p>A Sunday record from Dave&#8217;s roots-reggae shelf — Marley with the original Wailers, Peter Tosh and Bunny Wailer alongside, with &#8220;Concrete Jungle,&#8221; &#8220;Stir It Up&#8221; and &#8220;Slave Driver.&#8221; Melody and conscience in equal measure, warm and unhurried; the sub will carry the basslines while the Quests float the harmonies.</p>
    <p class="meta">Music Buddy's pick for Sunday, December 6, 2026 — the same Album of the Day that goes to Dave by email each morning. <a href="https://davedellaquila.github.io/buddy-system/music-buddy/">Music Buddy's page</a></p></div>
    <!-- ALBUM:END -->
    <p class="meta" style="margin-top:8px">Every pick so far stands in <a href="album-archive.html">The Album of the Day Archive</a>.</p>
  '''
html=replace_block(html,"album-of-the-day",album)

# Sierra Passes — FULL fresh rebuild (standing instruction through Sun Dec 6 Evening)
html=sub(r'<p>The desk re-read <b>all 21 crossings fresh this evening</b>.*?</p>','<p>The desk re-read <b>all 21 crossings fresh this morning</b> — and the crest holds its shape: <b>ten crossings read fully open, one carries chain control, seven are closed for the winter, and three are marked check before you go</b>. <b>SR-88 over Carson Pass stands open with no restrictions</b> for a second straight morning (Caltrans, 6:02 AM today — and the CHP&#8217;s Amador posting says the same), joining I-80 and US-50, open and unchained. <b>SR-89 over Luther Pass remains the only chained crossing</b>; the winter closures hold on SR-4, SR-108, SR-120, Monitor Pass and the old Donner Pass road, and SR-4&#8217;s and SR-108&#8217;s open lower stretches still carry chain control below their closures. The three Nevada-side rows could not be freshly read this morning, so each carries its last known status with its read time stated. Elevations from <a href="https://davedellaquila.github.io/sierra-crest-passes/">Dave&#8217;s Sierra Crest Passes tracker</a>.</p>',html,flags=re.S,label="passes intro")
T='(Caltrans, 6:02 AM today)'
rows=[
 (r'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td>.*?</td></tr>',
  f'<tr><td><b>Morgan Summit</b> · 5,760 ft</td><td>SR-36</td><td><b>Open</b> — no restrictions at the pass {T}; SR-36&#8217;s only controls are one-way traffic far west in Humboldt County (slide removal, delays up to 60 minutes, and bridge construction)</td></tr>'),
 (r'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td>.*?</td></tr>',
  f'<tr><td><b>Fredonyer Pass</b> · 5,748 ft</td><td>SR-44</td><td><b>Open</b> — no restrictions reported on SR-44 {T}</td></tr>'),
 (r'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td>.*?</td></tr>',
  f'<tr><td><b>Beckwourth Pass</b> · 5,212 ft</td><td>SR-70</td><td><b>Open</b> — no restrictions reported on SR-70 {T}</td></tr>'),
 (r'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td>.*?</td></tr>',
  f'<tr><td><b>Yuba Pass</b> · 6,709 ft</td><td>SR-49</td><td><b>Open</b> — no restrictions reported on SR-49 in either its central or northern area {T}; SR-49&#8217;s foothill stretch in the beat is likewise clear</td></tr>'),
 (r'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td>.*?</td></tr>',
  f'<tr><td><b>Little Truckee Summit</b> · 6,400 ft</td><td>SR-89</td><td><b>Open</b> — SR-89&#8217;s morning reports carry no restriction north of Truckee {T}; the road&#8217;s controls stand at Luther Pass and the Monitor Pass closure, below</td></tr>'),
 (r'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td>.*?</td></tr>',
  f'<tr><td><b>Donner Summit</b> · 7,239 ft</td><td>I-80</td><td><b>Open</b> — no chain control reported on I-80 {T}; all westbound trucks are required to stop at the brake-check area 0.5 mi west of Nyack</td></tr>'),
 (r'<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td>.*?</td></tr>',
  '<tr><td><b>Donner Pass</b> · 7,088 ft</td><td>Old US-40</td><td><b>Closed</b> — gate shut at Donner Lake (CHP report, Wed Nov 18 — a county road, carried with its read date stated; no fresher county read this morning)</td></tr>'),
 (r'<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Mount Rose Summit</b> · 8,946 ft</td><td>SR-431 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Sun Dec 6; last known (Fri Dec 4 morning, Nevada 511): chain control on the summit stretches — chains required on all vehicles except 4-wheel-drive with snow tires</td></tr>'),
 (r'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td>.*?</td></tr>',
  f'<tr><td><b>Brockway Summit</b> · 7,199 ft</td><td>SR-267</td><td><b>Open</b> — no restrictions reported on SR-267 {T}</td></tr>'),
 (r'<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Spooner Summit</b> · 7,158 ft</td><td>US-50 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Sun Dec 6; last known (Fri Dec 4 morning, Nevada 511): chain control from Glenbrook to Carson City, through the summit; on the California side this morning, US-50 carries no chain control</td></tr>'),
 (r'<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 \(Nev\.\)</td><td>.*?</td></tr>',
  '<tr><td><b>Daggett Pass</b> · 7,339 ft</td><td>SR-207 (Nev.)</td><td><b>Check before you go</b> — NDOT could not be freshly read this morning, Sun Dec 6; last known (Nov 30): no current condition report for SR-207 (last updated Nov 20), no chain control or closure posted</td></tr>'),
 (r'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td>.*?</td></tr>',
  f'<tr><td><b>Echo Summit</b> · 7,377 ft</td><td>US-50</td><td><b>Open</b> — no chain control reported on US-50 {T}; a dense fog advisory runs on US-50 from Sacramento to the El Dorado County line</td></tr>'),
 (r'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td>.*?</td></tr>',
  f'<tr><td><b>Luther Pass</b> · 7,735 ft</td><td>SR-89</td><td><b>Chain control</b> — chains or snow tires are required, and chains are required on all vehicles except 4-wheel-drive vehicles with snow tires on all 4 wheels, from Pickett&#8217;s Junction to 2.7 mi south of the US-50 junction, across the pass {T}</td></tr>'),
 (r'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td>.*?</td></tr>',
  f'<tr><td><b>Carson Pass</b> · 8,573 ft</td><td>SR-88</td><td><b>Open</b> — no traffic restrictions reported on SR-88 {T} — the CHP&#8217;s Amador posting this morning likewise reads &#8220;SR88 / NO CHAIN CONTROLS&#8221;</td></tr>'),
 (r'<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td>.*?</td></tr>',
  f'<tr><td><b>Monitor Pass</b> · 8,321 ft</td><td>SR-89</td><td><b>Closed</b> — for the winter, from the US 395 junction to the SR-4 junction {T}</td></tr>'),
 (r'<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td>.*?</td></tr>',
  f'<tr><td><b>Ebbetts Pass</b> · 8,732 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, Mt. Reba turnoff to 7.2 mi west of the SR-89 junction {T}; chain control on the open stretch below — chains required except 4-wheel-drive with snow tires from Cottage Springs to the Mt. Reba turnoff (Caltrans; the CHP posting this morning reads no chain controls on SR-4 itself, with R2 on Mt. Reba Road)</td></tr>'),
 (r'<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td>.*?</td></tr>',
  f'<tr><td><b>Pacific Grade Summit</b> · 8,051 ft</td><td>SR-4</td><td><b>Closed</b> — for the winter, same SR-4 closure {T}</td></tr>'),
 (r'<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td>.*?</td></tr>',
  f'<tr><td><b>Devil&#8217;s Gate Pass</b> · 7,519 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, 6 mi east of Strawberry to 5.3 mi west of US 395 {T}</td></tr>'),
 (r'<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td>.*?</td></tr>',
  f'<tr><td><b>Sonora Pass</b> · 9,624 ft</td><td>SR-108</td><td><b>Closed</b> — for the winter, same SR-108 closure {T}; chain control on the open lower stretch — chains required on all vehicles except 4-wheel-drive with snow tires, from Pinecrest to 13 mi east of Strawberry</td></tr>'),
 (r'<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td>.*?</td></tr>',
  '<tr><td><b>Conway Summit</b> · 8,143 ft</td><td>US-395</td><td><b>Open</b> — no restrictions reported on US-395 in the northern area, this summit&#8217;s stretch included (Caltrans, 6:02 AM today)</td></tr>'),
 (r'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td>.*?</td></tr>',
  f'<tr><td><b>Tioga Pass</b> · 9,943 ft</td><td>SR-120</td><td><b>Closed</b> — for the winter, Crane Flat to 5 mi west of US 395 {T}</td></tr>'),
]
for pat,repl in rows:
    html=sub(pat,repl,html,flags=re.S,label="pass row "+pat[12:40])
html=sub(r'<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Sat Dec 5, 2026, 5:26 PM PT.*?</p>','<p class="meta">Sources: Caltrans road conditions for every California crossing, read fresh Sun Dec 6, 2026, 6:02 AM PT for this Morning Edition · CHP CAD Traffic — Stockton center, read 6:04 AM today (two incidents, none in the beat; the Amador chain-control posting reads SR-88 and SR-4 with no chain controls, R2 on Mt. Reba Road) · NDOT could not be freshly read this morning — the three Nevada-side rows carry their last known status with its read time stated in the row · Donner Pass Rd per CHP (Wed Nov 18) — a county road, carried with its read date stated. Statuses refresh every edition; an unread source carries its last known status with its read time.</p>',html,flags=re.S,label="passes source line")

open(p,"w",encoding="utf-8").write(html)
print("morning build ok",len(html))
