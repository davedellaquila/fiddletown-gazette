#!/usr/bin/env python3
"""Build article-archive.html — every article ever run in The Fiddletown
Gazette, indexed from the edition snapshots, with the standard database-page
filter pattern (faceted pills, search with clear, chips, counts)."""
import json, subprocess, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

subprocess.run([sys.executable, str(REPO / "tools" / "extract_articles.py")],
               check=True, capture_output=True)
data = json.loads((REPO / "hidden_files" / "article-index.json").read_text(encoding="utf-8"))

# Dave's ruling, Sat Jan 2, 2027: the Nerdy Stuff section is REMOVED from
# the Gazette — its pieces no longer index in the Article Archive (the
# frozen edition snapshots they ran in stand as they ran).
data = [a for a in data if a.get("s") != "Nerdy Stuff"]

# Standing extras: pieces the paper points to that never ran in an edition
# (standalone guides formerly in the Resources rail — Dave's ruling, Dec 17,
# 2026). Hand-kept in hidden_files/archive-extras.json; merged by URL so a
# rebuild never drops or duplicates them.
_extras_path = REPO / "hidden_files" / "archive-extras.json"
if _extras_path.exists():
    _have = {a["u"] for a in data}
    for _e in json.loads(_extras_path.read_text(encoding="utf-8")):
        if _e["u"] not in _have:
            data.append(_e)
    data.sort(key=lambda a: a["d"], reverse=True)

base = (REPO / "sightings.html").read_text(encoding="utf-8")
head_end = base.index('<main style=')
head = base[:head_end]
head = head.replace("<title>The Sightings Archive — The Fiddletown Gazette</title>",
                    "<title>The Article Archive — The Fiddletown Gazette</title>")
head = head.replace("ON THE WING · THE COMPLETE RECORD", "EVERY ARTICLE · SINCE OCT 31, 2026")
head = head.replace("The Sightings Archive</h1>", "The Article Archive</h1>")
# swap the sightings dateline paragraph for the archive's own
import re
head = re.sub(r'<p class="dateline">.*?</p>',
              '<p class="dateline">Every article the paper has published, in one searchable place — '
              'each entry links to the edition where it first ran, exactly as it printed — and the paper&#8217;s standalone guides stand here too.</p>',
              head, count=1, flags=re.S)
tail_start = base.index("<footer>")
tail = base[tail_start:]
tail = tail.replace("The Sightings Archive · The Fiddletown Gazette · Opened Oct 31, 2026",
                    "The Article Archive · The Fiddletown Gazette · Opened Oct 31, 2026")

BODY = r"""
<style>
.aa-panel{background:var(--card,#fffdf7);border:1px solid #d8cdb4;border-radius:12px;padding:14px 14px 10px;margin:0 0 14px}
.aa-search{position:relative;margin-bottom:10px}
.aa-search input{width:100%;box-sizing:border-box;font-size:16px;padding:10px 40px 10px 12px;border:1px solid #b9ab8a;border-radius:9px;background:#fff;color:#222}
.aa-clear{position:absolute;right:8px;top:50%;transform:translateY(-50%);width:26px;height:26px;border-radius:50%;border:1.5px solid #8a7c5c;background:#fff;color:#6b5f45;font-size:15px;line-height:1;cursor:pointer;display:none;padding:0}
.aa-clear.show{display:block}
.aa-rowlabel{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#8a7c5c;margin:8px 0 5px}
.aa-pills{display:flex;flex-wrap:wrap;gap:6px}
.aa-pill{border:1px solid #b9ab8a;background:#fff;border-radius:999px;padding:5px 11px;font-size:14px;cursor:pointer;color:#333}
.aa-pill .n{color:#8a7c5c;font-size:12.5px}
.aa-pill[aria-pressed="true"]{background:#7d2a1e;border-color:#7d2a1e;color:#fff}
.aa-pill[aria-pressed="true"] .n{color:#f0d9d2}
.aa-pill.zero{opacity:.55}
.aa-chips{display:none;flex-wrap:wrap;gap:6px;align-items:center;margin-top:10px}
.aa-chips.show{display:flex}
.aa-chip{border:1px solid #7d2a1e;color:#7d2a1e;border-radius:999px;padding:3px 6px 3px 10px;font-size:13px;background:#fdf3ef;display:inline-flex;gap:6px;align-items:center}
.aa-chip button{border:none;background:none;color:#7d2a1e;font-size:14px;cursor:pointer;padding:0 2px;line-height:1}
.aa-clearall{border:none;background:none;color:#7d2a1e;text-decoration:underline;font-size:13px;cursor:pointer;padding:2px}
.aa-count{font-size:14px;color:#6b5f45;margin:10px 2px 12px}
.aa-item{border-bottom:1px solid #e3dac4;padding:10px 2px}
.aa-item .d{font-size:12.5px;color:#8a7c5c;letter-spacing:.03em}
.aa-item h3{margin:2px 0 3px;font-size:19px;line-height:1.25}
.aa-item h3 a{color:inherit;text-decoration:none}
.aa-item h3 a:hover{text-decoration:underline}
.aa-item .x{font-size:15px;color:#444;margin:0}
.aa-item .m{font-size:13px;color:#8a7c5c;margin-top:3px}
.aa-tag{display:inline-block;border:1px solid #d8cdb4;border-radius:5px;padding:0 6px;font-size:12px;color:#6b5f45;margin-right:6px}
.aa-empty{border:1px dashed #b9ab8a;border-radius:12px;padding:18px;text-align:center;color:#6b5f45}
.aa-empty button{margin:4px;border:1px solid #7d2a1e;background:#fff;color:#7d2a1e;border-radius:999px;padding:6px 14px;font-size:14px;cursor:pointer}
.aa-more[hidden]{display:none}
.aa-more{display:block;margin:16px auto;border:1px solid #7d2a1e;background:#7d2a1e;color:#fff;border-radius:999px;padding:9px 22px;font-size:15px;cursor:pointer}
@media (prefers-color-scheme: dark){.aa-panel{background:#221d16}.aa-search input{background:#171310;color:#eee}.aa-pill{background:#171310;color:#ddd;border-color:#5c5138}.aa-item .x{color:#ccc}}
</style>
<main style="max-width:760px;margin:0 auto">
<div class="aa-panel" id="aa-panel">
  <div class="aa-search">
    <input type="text" id="aa-q" placeholder="Search titles and text…" aria-label="Search articles" autocomplete="off">
    <button type="button" class="aa-clear" id="aa-clear" aria-label="Clear search">✕</button>
  </div>
  <p class="aa-rowlabel">Section</p>
  <div class="aa-pills" id="aa-sections"></div>
  <p class="aa-rowlabel">By</p>
  <div class="aa-pills" id="aa-authors"></div>
  <div class="aa-chips" id="aa-chips"></div>
</div>
<p class="aa-count" id="aa-count"></p>
<div id="aa-list"></div>
<div class="aa-empty" id="aa-empty" hidden></div>
<button type="button" class="aa-more" id="aa-more" hidden>Show more</button>
<script type="application/json" id="article-data">__DATA__</script>
<script>
(function(){
  var DATA = JSON.parse(document.getElementById('article-data').textContent);
  var state = {q:'', section:null, author:null, shown:100};
  var qEl = document.getElementById('aa-q'), clearEl = document.getElementById('aa-clear');
  var secEl = document.getElementById('aa-sections'), authEl = document.getElementById('aa-authors');
  var chipsEl = document.getElementById('aa-chips'), countEl = document.getElementById('aa-count');
  var listEl = document.getElementById('aa-list'), emptyEl = document.getElementById('aa-empty'), moreEl = document.getElementById('aa-more');
  var SECTIONS = [], AUTHORS = [];
  DATA.forEach(function(a){ if(SECTIONS.indexOf(a.s)<0) SECTIONS.push(a.s); if(a.a && AUTHORS.indexOf(a.a)<0) AUTHORS.push(a.a); });
  SECTIONS.sort(); AUTHORS.sort();
  function matchQ(a){ if(!state.q) return true; var q = state.q.toLowerCase(); return (a.t+' '+(a.k||a.x)+' '+a.s+' '+(a.a||'')).toLowerCase().indexOf(q)>=0; }
  function filtered(except){ return DATA.filter(function(a){
    if(!matchQ(a)) return false;
    if(except!=='section' && state.section && a.s!==state.section) return false;
    if(except!=='author' && state.author && a.a!==state.author) return false;
    return true; }); }
  function pill(label, count, active, zero, fn){
    var b = document.createElement('button'); b.type='button'; b.className='aa-pill'+(zero?' zero':'');
    b.setAttribute('aria-pressed', active?'true':'false');
    b.innerHTML = ''; b.appendChild(document.createTextNode(label+' '));
    var n = document.createElement('span'); n.className='n'; n.textContent='('+count+')'; b.appendChild(n);
    b.addEventListener('click', fn); return b; }
  function renderPills(){
    var fs = filtered('section'), fa = filtered('author');
    secEl.innerHTML=''; authEl.innerHTML='';
    SECTIONS.forEach(function(s){ var c = fs.filter(function(a){return a.s===s;}).length;
      secEl.appendChild(pill(s, c, state.section===s, c===0, function(){ state.section = state.section===s?null:s; state.shown=100; render(); })); });
    AUTHORS.forEach(function(s){ var c = fa.filter(function(a){return a.a===s;}).length;
      authEl.appendChild(pill(s, c, state.author===s, c===0, function(){ state.author = state.author===s?null:s; state.shown=100; render(); })); });
  }
  function renderChips(){
    chipsEl.innerHTML=''; var any=false;
    function chip(label, fn){ any=true; var s=document.createElement('span'); s.className='aa-chip';
      s.appendChild(document.createTextNode(label)); var x=document.createElement('button'); x.type='button'; x.textContent='✕'; x.setAttribute('aria-label','Remove filter '+label);
      x.addEventListener('click', fn); s.appendChild(x); chipsEl.appendChild(s); }
    if(state.q) chip('Search: “'+state.q+'”', function(){ state.q=''; qEl.value=''; clearEl.classList.remove('show'); state.shown=100; render(); });
    if(state.section) chip('Section: '+state.section, function(){ state.section=null; state.shown=100; render(); });
    if(state.author) chip('By: '+state.author, function(){ state.author=null; state.shown=100; render(); });
    if(any){ var c=document.createElement('button'); c.type='button'; c.className='aa-clearall'; c.textContent='Clear all';
      c.addEventListener('click', function(){ state.q=''; qEl.value=''; clearEl.classList.remove('show'); state.section=null; state.author=null; state.shown=100; render(); });
      chipsEl.appendChild(c); }
    chipsEl.className = 'aa-chips'+(any?' show':'');
  }
  var DAYS=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'], MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  function fmtD(d){ var p=d.split('-'); var dt=new Date(+p[0], +p[1]-1, +p[2]); return DAYS[dt.getDay()]+' '+MON[dt.getMonth()]+' '+dt.getDate()+', '+p[0]; }
  function renderList(rows){
    listEl.innerHTML='';
    rows.slice(0, state.shown).forEach(function(a){
      var div=document.createElement('div'); div.className='aa-item';
      var d=document.createElement('p'); d.className='d'; d.textContent=fmtD(a.d)+' · '+a.e+(['Morning','Midday','Evening'].indexOf(a.e)>=0?' Edition':''); div.appendChild(d);
      var h=document.createElement('h3'); var link=document.createElement('a'); link.href=a.u; link.textContent=a.t; h.appendChild(link); div.appendChild(h);
      var x=document.createElement('p'); x.className='x'; x.textContent=a.x; div.appendChild(x);
      var m=document.createElement('p'); m.className='m';
      var tag=document.createElement('span'); tag.className='aa-tag'; tag.textContent=a.s; m.appendChild(tag);
      if(a.a) m.appendChild(document.createTextNode('By '+a.a));
      div.appendChild(m); listEl.appendChild(div); });
    moreEl.hidden = rows.length <= state.shown;
  }
  function renderEmpty(rows){
    if(rows.length){ emptyEl.hidden=true; return; }
    emptyEl.hidden=false; emptyEl.innerHTML='';
    var p=document.createElement('p'); var blockers=[];
    if(state.q) blockers.push('the search “'+state.q+'”');
    if(state.section) blockers.push('the section '+state.section);
    if(state.author) blockers.push('the author '+state.author);
    p.textContent='No articles match '+blockers.join(' + ')+'. Try one of these escapes:';
    emptyEl.appendChild(p);
    function esc(label, fn){ var b=document.createElement('button'); b.type='button'; b.textContent=label; b.addEventListener('click', fn); emptyEl.appendChild(b); }
    if(state.q) esc('Clear the search', function(){ state.q=''; qEl.value=''; clearEl.classList.remove('show'); state.shown=100; render(); });
    if(state.section) esc('Clear the section', function(){ state.section=null; state.shown=100; render(); });
    if(state.author) esc('Clear the author', function(){ state.author=null; state.shown=100; render(); });
    esc('Clear everything', function(){ state.q=''; qEl.value=''; clearEl.classList.remove('show'); state.section=null; state.author=null; state.shown=100; render(); });
  }
  function render(){
    var rows = filtered(null);
    countEl.textContent = 'Showing '+Math.min(state.shown, rows.length)+' of '+rows.length+' articles'+(rows.length!==DATA.length ? ' — '+DATA.length+' in the archive' : '');
    renderPills(); renderChips(); renderList(rows); renderEmpty(rows);
  }
  qEl.addEventListener('input', function(){ state.q=qEl.value.trim(); clearEl.classList.toggle('show', !!qEl.value); state.shown=100; render(); });
  clearEl.addEventListener('click', function(){ state.q=''; qEl.value=''; clearEl.classList.remove('show'); state.shown=100; render(); qEl.focus(); });
  moreEl.addEventListener('click', function(){ state.shown+=100; render(); });
  render();
})();
</script>
</main>
"""

page = head + BODY.replace("__DATA__", json.dumps(data, ensure_ascii=False)) + tail
(REPO / "article-archive.html").write_text(page, encoding="utf-8")
print("article-archive.html written:", len(page), "bytes;", len(data), "articles")
