#!/usr/bin/env python3
"""Generate the front page's five-day FORECAST PANEL for The Fiddletown Gazette.

Dave's feature (Nov 5, 2026): a visual multi-day forecast at the top of the front page,
generated at edition-render time from the SAME National Weather Service forecast the
editions write their weather prose from — never a static image with baked-in numbers.

Usage:
    python3 tools/forecast_panel.py            # fetch NWS + splice panel into index.html
    python3 tools/forecast_panel.py --dry-run  # print the panel HTML, change nothing

The panel is spliced between <!-- FORECAST:BEGIN --> and <!-- FORECAST:END --> markers
in index.html; on first run (no markers) it inserts right after the lead headline.
The panel's <style id="forecast-panel-style"> block is inserted before </head> once.
If the NWS fetch fails, the script exits nonzero and leaves index.html UNTOUCHED —
the previous panel stands (editions note the stale timestamp, per PUBLISHING.md).

SNOW LINE (Dave, Dec 6, 2026): the panel's closing line is the NWS snow
level for the point, read fresh from the grid data's snowLevel field on
every run (see snowline_text) — a standing item in the weather coverage.
If the grid fetch fails the line drops out; it never repeats a stale
value.

DAY PAGES (Dave, Nov 16, 2026): each panel column links to a full day page,
wx-<YYYY-MM-DD>.html in the repo root — an hour-by-hour breakdown for that date
(hourly temperature, precipitation chance by hour, conditions, wind), the day's
high/low and NWS narrative, sunrise/sunset computed for the Fiddletown point,
noteworthy flags (frost, thunderstorms, fog, gusty wind) read off the hourly
data, and any NWS alert overlapping the date. The same run generates the five
pages and prunes day pages older than a three-day grace window (see
the prune block in build_day_pages). The alerts fetch is
best-effort: if it fails the pages still generate, without the alerts block.

ALMANAC CARD (Dave, Nov 16, 2026): every day page also carries a "🌅 The
Almanac — <date>" card under its summary card: first light (civil dawn),
sunrise, solar noon, sunset, last light (civil dusk), day length, moonrise,
moonset, and the moon's phase + illumination at local noon. Sun times extend
this script's NOAA calc to the 96° civil-twilight zenith; moon data comes from
tools/almanac_moon.py run under the sky desk's venv python
(~/workspace/briefings/.venv-sky, skyfield + the cached de421.bsp in
~/workspace/briefings/ephemeris) — best-effort: if that call fails, the card
prints its sun rows only and the run still succeeds.
"""
import json
import re
import sys
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

REPO = Path(__file__).resolve().parent.parent
INDEX = REPO / "index.html"
FORECAST_URL = "https://api.weather.gov/gridpoints/STO/66,60/forecast"  # Fiddletown point 38.5035,-120.7574
HOURLY_URL = "https://api.weather.gov/gridpoints/STO/66,60/forecast/hourly"
ALERTS_URL = "https://api.weather.gov/alerts/active?point=38.5035,-120.7574"
GRID_URL = "https://api.weather.gov/gridpoints/STO/66,60"  # raw grid data (snowLevel lives here)
LAT, LON = 38.5035, -120.7574
UA = {"User-Agent": "GazetteBuddy/1.0 (dave@dellaquila.com)"}
PT = ZoneInfo("America/Los_Angeles")
DAYS = 5

GOLD = "#b8860b"
INK = "#3a3f45"
CLOUD = "#93a3b1"
RAIN = "#4a7fa5"

# --- Drawn weather icons (inline SVG, viewBox 0 0 48 48) — no emoji, per Dave's spec ---
def _sun(cx, cy, r):
    rays = ""
    import math
    for a in range(0, 360, 45):
        rad = math.radians(a)
        x1, y1 = cx + (r + 3.5) * math.cos(rad), cy + (r + 3.5) * math.sin(rad)
        x2, y2 = cx + (r + 7.5) * math.cos(rad), cy + (r + 7.5) * math.sin(rad)
        rays += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>'
    return (f'<g stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round" fill="none">{rays}</g>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GOLD}"/>')

MOON = (f'<path d="M33 6a17.5 17.5 0 1 0 9 24.6A14 14 0 0 1 33 6Z" fill="{GOLD}"/>')

def _cloud(dx=0, dy=0, fill=CLOUD, scale=1.0):
    return (f'<g transform="translate({dx} {dy}) scale({scale})">'
            f'<path d="M13 37a8.5 8.5 0 0 1-.8-16.9 12.5 12.5 0 0 1 24-2.3A9 9 0 0 1 35 37Z" fill="{fill}"/></g>')

def icon(kind):
    if kind == "sun":
        return f'<svg viewBox="0 0 48 48" aria-hidden="true">{_sun(24, 24, 8)}</svg>'
    if kind == "moon":
        return f'<svg viewBox="0 0 48 48" aria-hidden="true">{MOON}</svg>'
    if kind == "partly-day":
        return f'<svg viewBox="0 0 48 48" aria-hidden="true">{_sun(15, 14, 5.5)}{_cloud(6, 8)}</svg>'
    if kind == "partly-night":
        return (f'<svg viewBox="0 0 48 48" aria-hidden="true">'
                f'<path d="M20 4a11 11 0 1 0 5.6 15.4A8.6 8.6 0 0 1 20 4Z" fill="{GOLD}"/>{_cloud(6, 10)}</svg>')
    if kind == "mostly-cloudy":
        return f'<svg viewBox="0 0 48 48" aria-hidden="true">{_cloud(-4, -6, "#b6c1cb", 0.82)}{_cloud(5, 5)}</svg>'
    if kind == "overcast":
        return f'<svg viewBox="0 0 48 48" aria-hidden="true">{_cloud(0, 2, "#7e8fa0")}</svg>'
    if kind == "cloud":
        return f'<svg viewBox="0 0 48 48" aria-hidden="true">{_cloud(0, 2)}</svg>'
    if kind == "rain":
        drops = "".join(f'<line x1="{x}" y1="38" x2="{x-2}" y2="45"/>' for x in (17, 25, 33))
        return (f'<svg viewBox="0 0 48 48" aria-hidden="true">{_cloud(0, -3)}'
                f'<g stroke="{RAIN}" stroke-width="2.6" stroke-linecap="round">{drops}</g></svg>')
    if kind == "showers":
        drops = "".join(f'<line x1="{x}" y1="39" x2="{x-1.5}" y2="43.5"/>' for x in (19, 29))
        return (f'<svg viewBox="0 0 48 48" aria-hidden="true">{_cloud(0, -3)}'
                f'<g stroke="{RAIN}" stroke-width="2.6" stroke-linecap="round">{drops}</g></svg>')
    if kind == "thunder":
        return (f'<svg viewBox="0 0 48 48" aria-hidden="true">{_cloud(0, -5)}'
                f'<polygon points="26,32 19.5,43 24,43 21.5,47.5 30,37 25.5,37" fill="{GOLD}"/></svg>')
    if kind == "snow":
        flakes = "".join(
            f'<g stroke="{RAIN}" stroke-width="1.8" stroke-linecap="round">'
            f'<line x1="{x-3}" y1="42" x2="{x+3}" y2="42"/><line x1="{x}" y1="39" x2="{x}" y2="45"/></g>'
            for x in (17, 25, 33))
        return f'<svg viewBox="0 0 48 48" aria-hidden="true">{_cloud(0, -4)}{flakes}</svg>'
    if kind == "fog":
        lines = "".join(f'<line x1="13" y1="{y}" x2="35" y2="{y}"/>' for y in (39, 44))
        return (f'<svg viewBox="0 0 48 48" aria-hidden="true">{_cloud(0, -5)}'
                f'<g stroke="{CLOUD}" stroke-width="2.4" stroke-linecap="round">{lines}</g></svg>')
    return f'<svg viewBox="0 0 48 48" aria-hidden="true">{_cloud(0, 2)}</svg>'

def icon_kind(nws_icon_url, is_day):
    """Map an NWS icon URL (…/day/skc, …/night/rain,80/…) to a drawn-icon kind."""
    m = re.search(r"/icons/land/(?:day|night)/([^?]+)", nws_icon_url or "")
    code = m.group(1).split("/")[0].split(",")[0] if m else ""
    base = {
        "skc": "sun" if is_day else "moon",
        "few": "partly-day" if is_day else "partly-night",
        "sct": "partly-day" if is_day else "partly-night",
        "bkn": "mostly-cloudy",
        "ovc": "overcast",
        "cloudy": "cloud",
        "rain": "rain",
        "rain_showers": "showers",
        "hi_shwrs": "showers",
        "tsra": "thunder",
        "snow": "snow",
        "fog": "fog",
        "haze": "fog",
        "wind_skc": "sun" if is_day else "moon",
        "wind_few": "partly-day" if is_day else "partly-night",
        "wind_sct": "partly-day" if is_day else "partly-night",
        "wind_bkn": "mostly-cloudy",
        "wind_ovc": "overcast",
    }
    return base.get(code, "cloud")

STYLE = """<style id="forecast-panel-style">
/* Forecast panel (Dave, Nov 5, 2026): visual five-day outlook at the top of the front page,
   generated at edition time from the NWS forecast by tools/forecast_panel.py — standing element,
   preserved/regenerated by every edition. Phone-first: five flex columns, no horizontal scroll. */
.fc-panel{border-top:3px double var(--ink,#2b2b2b);border-bottom:1px solid var(--border,#d8cfba);padding:10px 2px 12px;margin:12px 0 6px}
.fc-head{display:flex;justify-content:space-between;align-items:baseline;gap:8px;flex-wrap:wrap}
.fc-title{font-family:Georgia,'Times New Roman',serif;font-size:13px;font-weight:700;letter-spacing:.16em;text-transform:uppercase}
.fc-src{font-family:-apple-system,sans-serif;font-size:10.5px;color:var(--muted,#6b6252)}
.fc-days{display:flex;gap:2px;margin-top:8px}
.fc-day{flex:1 1 0;min-width:0;text-align:center;padding:4px 1px 0}
.fc-day + .fc-day{border-left:1px solid var(--border,#d8cfba)}
.fc-name{font-family:-apple-system,sans-serif;font-size:11.5px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fc-day svg{width:34px;height:34px;display:block;margin:3px auto 1px}
.fc-cond{font-size:11px;line-height:1.25;min-height:2.5em}
.fc-temps{font-family:Georgia,'Times New Roman',serif;font-size:16px;margin-top:2px;white-space:nowrap}
.fc-hi{font-weight:700}
.fc-lo{color:var(--muted,#6b6252)}
.fc-pop{font-family:-apple-system,sans-serif;font-size:10.5px;color:#4a7fa5;min-height:1.25em;margin-top:1px}
a.fc-day{color:inherit;text-decoration:none;-webkit-tap-highlight-color:transparent}
a.fc-day:active{background:rgba(184,134,11,.10)}
.fc-more{font-family:-apple-system,sans-serif;font-size:9.5px;color:var(--muted,#6b6252);margin-top:2px}
.fc-snow{font-family:-apple-system,sans-serif;font-size:11.5px;color:var(--muted,#6b6252);margin-top:8px;border-top:1px dotted var(--border,#d8cfba);padding-top:6px}
.fc-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media (max-width:380px){.fc-day svg{width:28px;height:28px}.fc-temps{font-size:14px}.fc-name{font-size:10px}.fc-cond{font-size:10px}}
</style>"""

def build_days(periods):
    """Group NWS periods into day entries: [{label, cond, kind, hi, lo, pop}]."""
    days = []
    cur = None
    for p in periods:
        start = datetime.fromisoformat(p["startTime"])
        pop = (p.get("probabilityOfPrecipitation") or {}).get("value")
        if p["isDaytime"]:
            cur = {"label": start.strftime("%a"), "cond": p["shortForecast"],
                   "kind": icon_kind(p.get("icon", ""), True),
                   "hi": p["temperature"], "lo": None,
                   "pop": pop, "date": start.date(),
                   "detail": p.get("detailedForecast", ""), "detail_night": "",
                   "wind": p.get("windSpeed", ""), "wind_dir": p.get("windDirection", "")}
            days.append(cur)
        else:
            if cur is not None and cur["lo"] is None and start.date() in (cur["date"],):
                cur["lo"] = p["temperature"]
                cur["detail_night"] = p.get("detailedForecast", "")
                if pop is not None:
                    cur["pop"] = max(cur["pop"] or 0, pop)
            elif cur is None:
                # Edition built in the evening: first column is tonight.
                days.append({"label": "Tonight", "cond": p["shortForecast"],
                             "kind": icon_kind(p.get("icon", ""), False),
                             "hi": None, "lo": p["temperature"],
                             "pop": pop, "date": start.date(),
                             "detail": "", "detail_night": p.get("detailedForecast", ""),
                             "wind": p.get("windSpeed", ""), "wind_dir": p.get("windDirection", "")})
                cur = days[-1]
        if len(days) >= DAYS and cur is not None and cur["lo"] is not None:
            break
    days = days[:DAYS]
    if days and days[0]["label"] not in ("Tonight",):
        days[0]["label"] = "Today"
    return days

def _r100(ft):
    return int(round(ft / 100.0) * 100)


def snowline_text(days):
    """The SNOW LINE (Dave, Dec 6, 2026 — a standing item in the weather
    coverage): the NWS grid data's snowLevel for the Fiddletown point,
    fetched fresh on every run. Returns '' on any failure — the line
    DROPS OUT rather than ever carrying a stale value forward. Phrasing
    care: on a dry day the number is where snow WOULD fall, and the line
    says so; Ham's Station (5,430 ft) is the reference point readers know
    when the numbers land near it."""
    try:
        grid = fetch_json(GRID_URL)["properties"]["snowLevel"]["values"]
    except Exception:
        return ""
    pts = []
    for v in grid:
        try:
            start_s, dur_s = v["validTime"].split("/")
            start = datetime.fromisoformat(start_s.replace("Z", "+00:00"))
            hrs = int(re.search(r"PT(\d+)H", dur_s).group(1))
            pts.append((start, start + timedelta(hours=hrs), v["value"] * 3.28084))
        except Exception:
            continue
    if not pts:
        return ""
    now = datetime.now(PT)
    aft_target = now.replace(hour=15, minute=0, second=0, microsecond=0)
    aft = None
    for a, b, ft in pts:
        if a.astimezone(PT) <= aft_target < b.astimezone(PT):
            aft = ft
            break
    if aft is None:
        for a, b, ft in pts:
            if a.astimezone(PT) <= now < b.astimezone(PT):
                aft = ft
                break
    if aft is None:
        return ""
    t0 = now.replace(hour=18, minute=0, second=0, microsecond=0)
    t1 = (now + timedelta(days=1)).replace(hour=6, minute=0, second=0, microsecond=0)
    tonight = [ft for a, b, ft in pts if b.astimezone(PT) > t0 and a.astimezone(PT) < t1]
    aft_r = _r100(aft)
    line = f"\u2744\ufe0f Snow level around {aft_r:,} ft this afternoon"
    ton_r = None
    if tonight:
        ton_r = _r100(min(tonight))
        if ton_r < aft_r - 150:
            line += f", dropping toward {ton_r:,} ft tonight"
        elif ton_r > aft_r + 150:
            line += f", climbing toward {ton_r:,} ft tonight"
        else:
            line += ", holding about there into tonight"
    line += "."
    if any(abs(x - 5430) <= 200 for x in (aft_r, ton_r) if x):
        line += " That\u2019s right around Ham\u2019s Station (5,430 ft)."
    pop = days[0]["pop"] if days else None
    if not pop:
        line += " Clear skies, though \u2014 that\u2019s where snow would fall, if any were falling."
    return line


def render(days, stamp, snow=""):
    cols, spoken = [], []
    for d in days:
        temps = ""
        if d["hi"] is not None:
            temps += f'<span class="fc-hi">{d["hi"]}°</span>'
        if d["hi"] is not None and d["lo"] is not None:
            temps += ' <span class="fc-lo">/</span> '
        if d["lo"] is not None:
            temps += f'<span class="fc-lo">{d["lo"]}°</span>'
        pop = f'Precip {d["pop"]}%' if d["pop"] else ("Dry" if d["pop"] == 0 else "")
        s = f'{d["label"]}: {d["cond"].lower()}'
        if d["hi"] is not None:
            s += f', high {d["hi"]}'
        if d["lo"] is not None:
            s += f', low {d["lo"]}'
        if d["pop"]:
            s += f', {d["pop"]}% chance of precipitation'
        spoken.append(s)
        href = f'wx-{d["date"].isoformat()}.html'
        cols.append(
            f'<a class="fc-day" href="{href}" aria-label="{s}. Hour-by-hour forecast.">'
            f'<div class="fc-name">{d["label"]}</div>{icon(d["kind"])}'
            f'<div class="fc-cond">{d["cond"]}</div><div class="fc-temps">{temps}</div>'
            f'<div class="fc-pop">{pop}</div><div class="fc-more">hour by hour ›</div></a>')
    aria = "Five-day forecast for Fiddletown — " + ". ".join(spoken) + "."
    return (
        "<!-- FORECAST:BEGIN — generated by tools/forecast_panel.py from the National Weather "
        "Service forecast at edition time; do not hand-edit (regenerate instead) -->\n"
        f'<div class="fc-panel">\n'
        f'<p class="fc-sr">{aria} Tap a day for its hour-by-hour forecast.</p>\n'
        f'<div class="fc-head"><span class="fc-title">The Outlook — Five Days</span>'
        f'<span class="fc-src">National Weather Service · {stamp}</span></div>\n'
        f'<div class="fc-days">{"".join(cols)}</div>\n'
        + (f'<p class="fc-snow">{snow}</p>\n' if snow else "")
        + '</div>\n'
        "<!-- FORECAST:END -->")


# --- Day pages (Dave, Nov 16, 2026): one wx-<date>.html per panel day ---------
import math
from datetime import timedelta, timezone

def sun_times(d, zenith=90.833):
    """Sunrise/sunset for the Fiddletown point (NOAA approximation, ±~2 min).
    Zenith 90.833 = sunrise/sunset; 96.0 = civil twilight (first/last light)."""
    N = d.timetuple().tm_yday
    lng_hour = LON / 15.0
    def calc(sunrise):
        t = N + (((6 if sunrise else 18) - lng_hour) / 24.0)
        M = (0.9856 * t) - 3.289
        L = (M + 1.916 * math.sin(math.radians(M)) + 0.020 * math.sin(math.radians(2 * M)) + 282.634) % 360
        RA = math.degrees(math.atan(0.91764 * math.tan(math.radians(L)))) % 360
        RA += (math.floor(L / 90) * 90 - math.floor(RA / 90) * 90)
        RA /= 15.0
        sin_dec = 0.39782 * math.sin(math.radians(L))
        cos_dec = math.cos(math.asin(sin_dec))
        cos_h = (math.cos(math.radians(zenith)) - sin_dec * math.sin(math.radians(LAT))) / (cos_dec * math.cos(math.radians(LAT)))
        H = ((360 - math.degrees(math.acos(cos_h))) if sunrise else math.degrees(math.acos(cos_h))) / 15.0
        T = H + RA - 0.06571 * t - 6.622
        UT = (T - lng_hour) % 24
        base = datetime(d.year, d.month, d.day, tzinfo=timezone.utc) + timedelta(hours=UT)
        local = base.astimezone(PT)
        # The % 24 wrap can land an evening event on the previous local date
        # (its time-of-day is still right, which hid this until solar noon was
        # computed as the sunrise-sunset midpoint, Nov 16, 2026). Every event
        # for date d happens ON date d locally — normalize the date, keep the
        # computed time-of-day.
        while local.date() < d:
            local += timedelta(days=1)
        while local.date() > d:
            local -= timedelta(days=1)
        return local
    return calc(True), calc(False)

def sun_events(d):
    """The day's sun listing: civil dawn, sunrise, solar noon, sunset, civil dusk."""
    sr, ss = sun_times(d)
    dawn, dusk = sun_times(d, zenith=96.0)
    noon = sr + (ss - sr) / 2
    return {"sunrise": sr, "sunset": ss, "dawn": dawn, "dusk": dusk, "noon": noon}

MOON_HELPER = Path(__file__).resolve().parent / "almanac_moon.py"
SKY_PYTHON = Path.home() / "workspace" / "briefings" / ".venv-sky" / "bin" / "python"

def moon_data(dates):
    """Moonrise/moonset/phase per date via tools/almanac_moon.py under the sky
    desk's venv python (skyfield + the cached de421 ephemeris). Best-effort:
    any failure returns {} and the Almanac cards print their sun rows only."""
    if not SKY_PYTHON.exists():
        return {}
    try:
        import subprocess
        out = subprocess.run(
            [str(SKY_PYTHON), str(MOON_HELPER)] + [d.isoformat() for d in dates],
            capture_output=True, text=True, timeout=90)
        if out.returncode != 0:
            return {}
        return {datetime.strptime(k, "%Y-%m-%d").date(): v
                for k, v in json.loads(out.stdout).items()}
    except Exception:
        return {}

def _max_mph(s):
    nums = [int(x) for x in re.findall(r"\d+", s or "")]
    return max(nums) if nums else 0

def _fmt_hour(dt):
    return dt.strftime("%-I %p").replace("AM", "AM").replace("PM", "PM")

WX_STYLE = """<style>
:root{--bg:#f7f1e3;--paper:#fffdf6;--text:#1c1917;--muted:#6b6259;--border:#d8cdb4;--ink:#1c1917;--accent:#8a1f1f;--gold:#b8860b;--rain:#4a7fa5}
@media (prefers-color-scheme: dark){:root{--bg:#141210;--paper:#1e1b18;--text:#ece5d8;--muted:#a89f92;--border:#3d362e;--ink:#ece5d8;--accent:#e0685f;--gold:#e3b341;--rain:#7fb0d6}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font-family:Georgia,'Times New Roman',serif;line-height:1.5}
.wrap{max-width:760px;margin:0 auto;padding:0 14px 40px}
.topbar{position:sticky;top:0;background:var(--paper);border-bottom:2px solid var(--ink);padding:8px 14px;display:flex;justify-content:space-between;align-items:center;z-index:10}
@media (max-width:640px){.topbar{position:static}}
.topbar .brand{font-weight:700;letter-spacing:.14em;text-transform:uppercase;font-size:12.5px}
.topbar a,.backlink{color:var(--accent);text-decoration:none;font-family:-apple-system,sans-serif;font-size:13px;font-weight:600}
.kicker{font-family:-apple-system,sans-serif;font-size:11.5px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--accent);margin:22px 0 2px}
h1{font-size:30px;line-height:1.15;margin:0 0 4px}
.sub{color:var(--muted);font-size:14px;margin:0 0 14px}
.card{background:var(--paper);border:1px solid var(--border);border-radius:4px;padding:14px 16px;margin:0 0 14px}
.bigtemps{font-size:34px;margin:2px 0 6px}
.bigtemps .lo{color:var(--muted)}
.detail{font-size:15.5px;margin:6px 0}
.meta{font-family:-apple-system,sans-serif;font-size:12px;color:var(--muted)}
.alert{border:2px solid var(--accent);border-radius:4px;padding:10px 14px;margin:0 0 14px;background:var(--paper)}
.alert b{color:var(--accent)}
.notes li{margin:4px 0}
table.wx{width:100%;border-collapse:collapse;font-size:13.5px}
table.wx th{font-family:-apple-system,sans-serif;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);text-align:left;border-bottom:2px solid var(--ink);padding:4px 6px}
table.wx td{border-bottom:1px solid var(--border);padding:5px 6px;vertical-align:top}
table.wx td.t{font-weight:700;white-space:nowrap}
table.wx td.temp{font-weight:700;white-space:nowrap}
table.wx td.pop{color:var(--rain);white-space:nowrap}
table.wx td.wind{white-space:nowrap;color:var(--muted);font-size:12.5px}
tr.wx-now td{background:rgba(184,134,11,.13)}
.nowtag{font-family:-apple-system,sans-serif;font-size:10px;font-weight:800;letter-spacing:.06em;color:var(--gold);text-transform:uppercase}
.wxh{font-family:-apple-system,sans-serif;font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin:16px 0 2px}
.wxchart{width:100%;height:auto;display:block}
.wxgrid{display:grid;grid-template-columns:1fr 1fr;gap:2px 14px}
.wxcell{min-width:0}
.wxcell .wxh{margin-top:10px}
.wxchart text{font-family:-apple-system,sans-serif;fill:var(--muted)}
.daynav{display:flex;justify-content:space-between;gap:10px;font-family:-apple-system,sans-serif;font-size:13.5px;font-weight:600;margin:18px 0 6px}
.daynav a{color:var(--accent);text-decoration:none}
.foot{border-top:3px double var(--ink);margin-top:22px;padding-top:10px}
</style>"""

BEACON = '<script async src="https://visitor-counter.dave-5d7.workers.dev/beacon.js" data-site="fiddletown-gazette"></script>'


# --- Charts (Dave, Nov 16, 2026): inline SVG from the same hourly data --------
# The NWS hourly feed for this point carries NO per-hour precipitation amounts
# and NO gust figures (verified Nov 16, 2026) — the precipitation chart is the
# probability by hour, and the wind chart is sustained speed; the builders use
# windGust the day the feed starts carrying it.
def _cx(h):
    return 30 + (h + 0.5) * 13.5

def _cxS(h):
    # Half-width charts (Dave, Nov 30, 2026): the same day squeezed into a
    # 180-unit canvas — x positions halve, font sizes stay in absolute units,
    # so the labels render RELATIVELY larger and stay legible at half width.
    return 24 + (h + 0.5) * (148 / 24)

def _hour_ticks(y, small=False):
    cx = _cxS if small else _cx
    out = []
    for h in (0, 3, 6, 9, 12, 15, 18, 21):
        lab = {0: "12a", 3: "3a", 6: "6a", 9: "9a", 12: "12p", 15: "3p", 18: "6p", 21: "9p"}[h]
        out.append(f'<text x="{cx(h):.0f}" y="{y}" font-size="8" text-anchor="middle">{lab}</text>')
    return "".join(out)

def _slots(hours):
    return {h["_dt"].hour: h for h in hours}

def _temp_scale(temps, top, bottom):
    lo, hi = min(temps) - 2, max(temps) + 2
    return lambda v: top + (hi - v) / (hi - lo) * (bottom - top), lo, hi

def chart_glance(slots, sr, ss):
    hrs = sorted(slots)
    temps = [slots[h]["temperature"] for h in hrs]
    y, tlo, thi = _temp_scale(temps, 16, 84)
    parts = ['<svg class="wxchart" viewBox="0 0 360 118" role="img" aria-label="Day at a glance: temperature line over precipitation bars, with sunrise and sunset marked.">']
    for h in hrs:
        pop = (slots[h].get("probabilityOfPrecipitation") or {}).get("value")
        if pop:
            bh = pop / 100 * 44
            parts.append(f'<rect x="{_cx(h)-4.5:.1f}" y="{88-bh:.1f}" width="9" height="{bh:.1f}" fill="var(--rain)" opacity="0.55"/>')
    parts.append('<line x1="30" y1="88" x2="354" y2="88" stroke="var(--border)"/>')
    for dt, lab in ((sr, "sunrise"), (ss, "sunset")):
        fx = 30 + (dt.hour + dt.minute / 60) / 24 * 324
        parts.append(f'<line x1="{fx:.1f}" y1="12" x2="{fx:.1f}" y2="88" stroke="var(--gold)" stroke-dasharray="2 3" opacity="0.8"/>')
        parts.append(f'<text x="{min(max(fx, 34), 326):.0f}" y="9" font-size="6.5" text-anchor="middle">{lab}</text>')
    pts = " ".join(f"{_cx(h):.1f},{y(slots[h]['temperature']):.1f}" for h in hrs)
    parts.append(f'<polyline points="{pts}" fill="none" stroke="var(--gold)" stroke-width="2"/>')
    hi_h = max(hrs, key=lambda h: slots[h]["temperature"])
    lo_h = min(hrs, key=lambda h: slots[h]["temperature"])
    parts.append(f'<circle cx="{_cx(hi_h):.1f}" cy="{y(slots[hi_h][chr(39) and 'temperature']):.1f}" r="2.6" fill="var(--accent)"/>')
    parts.append(f'<text x="{_cx(hi_h):.0f}" y="{y(slots[hi_h]['temperature'])-5:.0f}" font-size="9" font-weight="700" text-anchor="middle" fill="var(--text)">{slots[hi_h]["temperature"]}°</text>')
    parts.append(f'<circle cx="{_cx(lo_h):.1f}" cy="{y(slots[lo_h]['temperature']):.1f}" r="2.6" fill="var(--rain)"/>')
    parts.append(f'<text x="{_cx(lo_h):.0f}" y="{y(slots[lo_h]['temperature'])+11:.0f}" font-size="9" font-weight="700" text-anchor="middle" fill="var(--text)">{slots[lo_h]["temperature"]}°</text>')
    parts.append(_hour_ticks(102))
    parts.append('</svg>')
    return "".join(parts)

def chart_temp(slots, small=False):
    CX = _cxS if small else _cx
    L, R, AX, W = (24, 172, 20, 180) if small else (30, 354, 26, 360)
    CLO, CHI = (46, 134) if small else (62, 298)
    hrs = sorted(slots)
    temps = [slots[h]["temperature"] for h in hrs]
    y, tlo, thi = _temp_scale(temps, 16, 98)
    hi_v, lo_v = max(temps), min(temps)
    mid_v = round((hi_v + lo_v) / 2)
    parts = [f'<svg class="wxchart" viewBox="0 0 {W} 130" role="img" aria-label="Temperature curve across the day.">']
    for v in (hi_v, mid_v, lo_v):
        parts.append(f'<line x1="{L}" y1="{y(v):.1f}" x2="{R}" y2="{y(v):.1f}" stroke="var(--border)" stroke-dasharray="1 3"/>')
        parts.append(f'<text x="{AX}" y="{y(v)+3:.0f}" font-size="8.5" text-anchor="end">{v}°</text>')
    pts = " ".join(f"{CX(h):.1f},{y(slots[h]['temperature']):.1f}" for h in hrs)
    area = f"M{CX(hrs[0]):.1f},98 L" + " L".join(f"{CX(h):.1f},{y(slots[h]['temperature']):.1f}" for h in hrs) + f" L{CX(hrs[-1]):.1f},98 Z"
    parts.append(f'<path d="{area}" fill="var(--gold)" opacity="0.16"/>')
    parts.append(f'<polyline points="{pts}" fill="none" stroke="var(--gold)" stroke-width="2.2"/>')
    hi_h = max(hrs, key=lambda h: slots[h]["temperature"])
    lo_h = min(hrs, key=lambda h: slots[h]["temperature"])
    def _hlab(h):
        return slots[h]["_dt"].strftime("%-I %p")
    parts.append(f'<circle cx="{CX(hi_h):.1f}" cy="{y(hi_v):.1f}" r="3.2" fill="var(--accent)"/>')
    parts.append(f'<text x="{min(max(CX(hi_h), CLO), CHI):.0f}" y="{max(y(hi_v)-7, 9):.0f}" font-size="9.5" font-weight="700" text-anchor="middle" fill="var(--text)">High {hi_v}° · {_hlab(hi_h)}</text>')
    parts.append(f'<circle cx="{CX(lo_h):.1f}" cy="{y(lo_v):.1f}" r="3.2" fill="var(--rain)"/>')
    parts.append(f'<text x="{min(max(CX(lo_h), CLO), CHI):.0f}" y="{min(y(lo_v)+13, 110):.0f}" font-size="9.5" font-weight="700" text-anchor="middle" fill="var(--text)">Low {lo_v}° · {_hlab(lo_h)}</text>')
    parts.append(_hour_ticks(114, small))
    parts.append('</svg>')
    return "".join(parts)

def chart_precip(slots, small=False):
    CX = _cxS if small else _cx
    L, R, AX, W, BW = (24, 172, 20, 180, 5) if small else (30, 354, 26, 360, 9)
    parts = [f'<svg class="wxchart" viewBox="0 0 {W} 112" role="img" aria-label="Precipitation probability by hour.">']
    for v, lab in ((100, "100%"), (50, "50%"), (0, "0")):
        yy = 84 - v / 100 * 58
        parts.append(f'<line x1="{L}" y1="{yy:.1f}" x2="{R}" y2="{yy:.1f}" stroke="var(--border)" stroke-dasharray="1 3"/>')
        parts.append(f'<text x="{AX}" y="{yy+3:.0f}" font-size="8" text-anchor="end">{lab}</text>')
    best_h, best_v = None, -1
    for h in sorted(slots):
        pop = (slots[h].get("probabilityOfPrecipitation") or {}).get("value")
        if pop is None:
            continue
        if pop > best_v:
            best_v, best_h = pop, h
        if pop > 0:
            bh = pop / 100 * 58
            parts.append(f'<rect x="{CX(h)-BW/2:.1f}" y="{84-bh:.1f}" width="{BW}" height="{bh:.1f}" fill="var(--rain)"/>')
    if best_h is not None and best_v > 0:
        px = min(max(CX(best_h), 22), 158) if small else CX(best_h)
        parts.append(f'<text x="{px:.0f}" y="{84 - best_v/100*58 - 4:.0f}" font-size="9" font-weight="700" text-anchor="middle" fill="var(--text)">{best_v}%</text>')
    parts.append(_hour_ticks(98, small))
    parts.append('</svg>')
    return "".join(parts)

def chart_wind(slots, small=False):
    CX = _cxS if small else _cx
    L, R, AX, W, BW = (24, 172, 20, 180, 5) if small else (30, 354, 26, 360, 9)
    speeds = {h: _max_mph(slots[h].get("windSpeed", "")) for h in slots}
    gusts = {h: _max_mph(slots[h].get("windGust") or "") for h in slots}
    top_v = max([10] + list(speeds.values()) + list(gusts.values()))
    top_v = int(math.ceil(top_v / 10.0) * 10)
    parts = [f'<svg class="wxchart" viewBox="0 0 {W} 112" role="img" aria-label="Wind speed by hour, sustained, with gusts where the forecast carries them.">']
    for v in (top_v, top_v // 2, 0):
        yy = 84 - v / top_v * 58
        parts.append(f'<line x1="{L}" y1="{yy:.1f}" x2="{R}" y2="{yy:.1f}" stroke="var(--border)" stroke-dasharray="1 3"/>')
        parts.append(f'<text x="{AX}" y="{yy+3:.0f}" font-size="8" text-anchor="end">{v}</text>')
    for h in sorted(slots):
        s = speeds[h]
        if s > 0:
            bh = s / top_v * 58
            parts.append(f'<rect x="{CX(h)-BW/2:.1f}" y="{84-bh:.1f}" width="{BW}" height="{bh:.1f}" fill="var(--muted)" opacity="0.75"/>')
    gpts = [(h, gusts[h]) for h in sorted(slots) if gusts[h] > 0]
    if gpts:
        pts = " ".join(f"{CX(h):.1f},{84 - g/top_v*58:.1f}" for h, g in gpts)
        parts.append(f'<polyline points="{pts}" fill="none" stroke="var(--accent)" stroke-width="1.6" stroke-dasharray="4 2"/>')
        for h, g in gpts:
            parts.append(f'<circle cx="{CX(h):.1f}" cy="{84 - g/top_v*58:.1f}" r="2.2" fill="var(--accent)"/>')
    parts.append(_hour_ticks(98, small))
    parts.append('</svg>')
    return "".join(parts)

def daylight_chart(date, ev, tev, moon, today):
    """The Almanac chart (Dave, Nov 16, 2026 — "a chart that shows the almanac
    versus the current day"): the page day's light drawn as one 24-hour band —
    slate night, pale twilight, gold daylight, the solar-noon tick, moonrise and
    moonset marked — against a slimmer band for TODAY underneath, with the
    daylight difference stated in words. Inline SVG, the wx-chart pattern."""
    def X(dt):
        mins = dt.hour * 60 + dt.minute + dt.second / 60
        return 6 + (mins / 1440) * 348
    def _ct(dt):
        return dt.strftime("%-I:%M").lower() + ("a" if dt.hour < 12 else "p")
    def segs(e, y, h):
        spans = [(6, X(e["dawn"]), "#5a6a86"), (X(e["dawn"]), X(e["sunrise"]), "#b9c4d6"),
                 (X(e["sunrise"]), X(e["sunset"]), "#e8c96a"), (X(e["sunset"]), X(e["dusk"]), "#b9c4d6"),
                 (X(e["dusk"]), 354, "#5a6a86")]
        out = [f'<rect x="{a:.1f}" y="{y}" width="{max(b - a, 0.5):.1f}" height="{h}" fill="{c}"/>' for a, b, c in spans]
        out.append(f'<line x1="{X(e["noon"]):.1f}" y1="{y}" x2="{X(e["noon"]):.1f}" y2="{y + h}" stroke="#7a6420" stroke-width="1"/>')
        return "".join(out)
    is_today = (date == today)
    parts = ['<svg class="wxchart" viewBox="0 0 360 %d" role="img" aria-label="Daylight chart comparing this day with today">' % (104 if not is_today else 76)]
    lbl = "Today" if is_today else date.strftime("%A, %B %-d")
    parts.append(f'<text x="6" y="10" font-size="8.5" font-weight="700" fill="var(--muted)">{lbl}</text>')
    parts.append(segs(ev, 14, 22))
    if moon:
        for key in ("moonrise", "moonset"):
            v = moon.get(key)
            if v and v[0].isdigit():
                try:
                    mdt = datetime.combine(date, datetime.strptime(v, "%I:%M %p").time())
                    parts.append(f'<text x="{X(mdt):.1f}" y="31" font-size="11" text-anchor="middle" fill="#f5efe0" stroke="#2e3a4a" stroke-width="2.5" paint-order="stroke">☾</text>')
                except ValueError:
                    pass
    def lab(dt, name, y):
        x = min(max(X(dt), 30), 330)
        return f'<text x="{x:.1f}" y="{y}" font-size="8" text-anchor="middle" fill="var(--muted)">{name} {_ct(dt)}</text>'
    parts.append(lab(ev["dawn"], "first light", 47))
    parts.append(lab(ev["sunset"], "sunset", 47))
    parts.append(lab(ev["sunrise"], "sunrise", 58))
    parts.append(lab(ev["dusk"], "last light", 58))
    if not is_today:
        parts.append(f'<text x="6" y="72" font-size="8.5" font-weight="700" fill="var(--muted)">Today — {today.strftime("%A, %B %-d")}</text>')
        parts.append(segs(tev, 76, 12))
        axis_y, h_total = 100, 104
    else:
        axis_y, h_total = 72, 76
    for hh, name in ((0, "12a"), (6, "6a"), (12, "12p"), (18, "6p"), (24, "12a")):
        x = 6 + (hh / 24) * 348
        parts.append(f'<text x="{x:.1f}" y="{axis_y}" font-size="8" text-anchor="middle" fill="var(--muted)">{name}</text>')
    parts.append('</svg>')
    dl_d = (ev["sunset"] - ev["sunrise"]).total_seconds() / 60
    dl_t = (tev["sunset"] - tev["sunrise"]).total_seconds() / 60
    diff = int(round(dl_d - dl_t))
    if is_today:
        delta = "This page is today — the band above is the reference the other four days in the outlook are drawn against."
    elif diff == 0:
        delta = "Daylight runs the same length as today."
    elif diff < 0:
        delta = f"Daylight runs {-diff} minute{'s' if -diff != 1 else ''} shorter than today."
    else:
        delta = f"Daylight runs {diff} minute{'s' if diff != 1 else ''} longer than today."
    note = (f'<p class="meta"><b>{delta}</b> Gold is daylight, pale blue the twilight at either end, '
            'slate the night; the thin line is solar noon and ☾ marks moonrise and moonset — times in the listing above.</p>')
    return "".join(parts) + note

# --- Text-size control (INHERITED, Dave's ruling Fri Dec 4, 2026): every Gazette page carries the
# front page's A-/A+ control reading/writing the one 'fg-font-size' preference. The day-page
# template below includes these blocks verbatim; the ladder aims at the page's .wrap column.
FSCTL_BOOT = '<script id="fsctl-boot">/* Text-size control (Dave, Nov 5, 2026; rebased): apply the reader\'s saved level before\n   first paint. Default is level 0 — the new floor, which renders at the paper\'s normal size.\n   A level saved under the pre-rebase scale is migrated once, preserving the reader\'s chosen\n   size where the new scale has it (old 2/3/4 → new 0/1/2; old 0/1 land on the new floor). */\ntry{var v2=localStorage.getItem(\'fg-font-size-v2\'),n=parseInt(localStorage.getItem(\'fg-font-size\'),10);\nif(!v2){ if(n>=0&&n<=4){ n=Math.max(0,n-2); try{localStorage.setItem(\'fg-font-size\',String(n));}catch(e){} } else n=0;\n  try{localStorage.setItem(\'fg-font-size-v2\',\'1\');}catch(e){} }\nif(!(n>=0&&n<=6))n=0;document.documentElement.classList.add(\'fs-\'+n);}catch(e){document.documentElement.classList.add(\'fs-0\');}</script>'
FSCTL_STYLE = '<style id="fsctl-style">\n/* Text-size control — the front page\'s, transplanted (Dave\'s amendment, Fri Dec 4, 2026): the same\n   seven levels, the same ladder, the same saved preference (\'fg-font-size\' / \'fg-font-size-v2\'), so a\n   reader\'s front-page size is this page\'s size and the control here writes the same key. On this\n   standing page the scaling container is <main> (+ the footer); the top bar and masthead keep their\n   designed size, exactly as on the front page. */\nhtml.fs-0 :is(.wrap,footer){font-size:16px}html.fs-1 :is(.wrap,footer){font-size:20.7px}html.fs-2 :is(.wrap,footer){font-size:25.3px}html.fs-3 :is(.wrap,footer){font-size:30px}html.fs-4 :is(.wrap,footer){font-size:34.7px}html.fs-5 :is(.wrap,footer){font-size:39.3px}html.fs-6 :is(.wrap,footer){font-size:44px}\nhtml{-webkit-text-size-adjust:none;text-size-adjust:none}\nhtml:is(.fs-1,.fs-2,.fs-3,.fs-4,.fs-5,.fs-6) :is(.wrap,footer) :is(p,li,td,div,blockquote,a){overflow-wrap:break-word}\n.fsctl{display:flex;align-items:center;gap:7px;flex:none}\n.fs-btn{background:none;border:none;color:var(--text);cursor:pointer;font-family:Georgia,serif;font-weight:700;line-height:1;padding:4px 2px;-webkit-tap-highlight-color:transparent}\n.fs-btn.fs-down{font-size:11px}\n.fs-btn.fs-up{font-size:18px}\n.fs-btn[disabled]{opacity:.3;cursor:default}\n.fs-dots{display:flex;gap:5px}\n.fs-dot{width:9px;height:9px;border-radius:50%;border:1.5px solid var(--muted,#6b6259);background:none;padding:0;cursor:pointer;-webkit-tap-highlight-color:transparent}\n.fs-dot.on{background:var(--gold);border-color:var(--gold)}\n@media (max-width:640px){.fsctl{gap:5px}.fs-dot{width:8px;height:8px}}\n</style>'
FSCTL_CTL = '<div class="fsctl" role="group" aria-label="Text size"><button type="button" class="fs-btn fs-down" id="fs-down" aria-label="Smaller text">A</button><span class="fs-dots"><button type="button" class="fs-dot" data-lvl="0" aria-label="Text size level 1 of 7" aria-pressed="false"></button><button type="button" class="fs-dot" data-lvl="1" aria-label="Text size level 2 of 7" aria-pressed="false"></button><button type="button" class="fs-dot" data-lvl="2" aria-label="Text size level 3 of 7" aria-pressed="false"></button><button type="button" class="fs-dot" data-lvl="3" aria-label="Text size level 4 of 7" aria-pressed="false"></button><button type="button" class="fs-dot" data-lvl="4" aria-label="Text size level 5 of 7" aria-pressed="false"></button><button type="button" class="fs-dot" data-lvl="5" aria-label="Text size level 6 of 7" aria-pressed="false"></button><button type="button" class="fs-dot" data-lvl="6" aria-label="Text size level 7 of 7" aria-pressed="false"></button></span><button type="button" class="fs-btn fs-up" id="fs-up" aria-label="Larger text">A</button></div>'
FSCTL_BEHAV = '<script id="fsctl-script">\n/* Text-size control behavior (Dave, Nov 5, 2026; scale rebased + extended the same evening —\n   level 0 is the floor at the paper\'s normal size and the default; seven levels climb to 1.48): small A steps down,\n   big A steps up, the seven dots show the level and jump straight to it. Level persists per\n   reader in localStorage; a pre-rebase saved level is migrated once, size preserved. */\n(function(){\n  var KEY=\'fg-font-size\', VKEY=\'fg-font-size-v2\', lvl=0;\n  try{var v2=localStorage.getItem(VKEY), n=parseInt(localStorage.getItem(KEY),10);\n    if(!v2){ if(n>=0&&n<=4) n=Math.max(0,n-2); else n=0;\n      try{localStorage.setItem(KEY,String(n)); localStorage.setItem(VKEY,\'1\');}catch(e){} }\n    if(n>=0&&n<=6) lvl=n;}catch(e){}\n  var root=document.documentElement;\n  var dots=[].slice.call(document.querySelectorAll(\'.fs-dot\'));\n  var down=document.getElementById(\'fs-down\'), up=document.getElementById(\'fs-up\');\n  function apply(){ for(var i=0;i<7;i++) root.classList.remove(\'fs-\'+i); root.classList.add(\'fs-\'+lvl);\n    dots.forEach(function(d,i){ d.classList.toggle(\'on\', i<=lvl); d.setAttribute(\'aria-pressed\', i===lvl?\'true\':\'false\'); });\n    if(down) down.disabled=(lvl===0); if(up) up.disabled=(lvl===6);\n    try{localStorage.setItem(KEY,String(lvl));}catch(e){} }\n  if(down) down.addEventListener(\'click\',function(){ if(lvl>0){lvl--; apply();} });\n  if(up) up.addEventListener(\'click\',function(){ if(lvl<6){lvl++; apply();} });\n  dots.forEach(function(d,i){ d.addEventListener(\'click\',function(){ lvl=i; apply(); }); });\n  apply();\n})();\n</script>'

def day_page(d, hours, day_alerts, stamp, prev_href, next_href, today, moon=None):
    date = d["date"]
    ev = sun_events(date)
    sr, ss = ev["sunrise"], ev["sunset"]
    daylen = ss - sr
    dl = f"{daylen.seconds // 3600} hours {(daylen.seconds % 3600) // 60} minutes"
    # --- The Almanac card (Dave, Nov 16, 2026): the day's full sun + moon listing ---
    def _t(dt):
        return dt.strftime("%-I:%M %p")
    alm_rows = [
        ("First light — civil dawn", _t(ev["dawn"])),
        ("Sunrise", _t(sr)),
        ("Solar noon", _t(ev["noon"])),
        ("Sunset", _t(ss)),
        ("Last light — civil dusk", _t(ev["dusk"])),
        ("Day length", dl),
    ]
    if moon:
        alm_rows.append(("Moonrise", moon.get("moonrise", "— none on this date")))
        alm_rows.append(("Moonset", moon.get("moonset", "— none on this date")))
        if moon.get("phase"):
            alm_rows.append(("Moon", f'{moon["phase"]} · {moon.get("illum", "")}% lit'))
    tev = sun_events(today)
    alm_html = ('<div class="card"><h2 style="margin-top:0">🌅 The Almanac — '
                + date.strftime("%A, %B %-d") + '</h2>'
                + '<table class="wx">'
                + "".join(f'<tr><td class="t">{k}</td><td>{v}</td></tr>' for k, v in alm_rows)
                + '</table>'
                + daylight_chart(date, ev, tev, moon, today)
                + '<p class="meta">Computed for the Fiddletown point (38.5035°, −120.7574°) by the Gazette sky desk — sun times by the NOAA approximation, moon times and phase by skyfield, the same engine as the nightly Star Chart.</p></div>')
    temps = [h["temperature"] for h in hours]
    hi = d["hi"] if d["hi"] is not None else (max(temps) if temps else None)
    lo = d["lo"] if d["lo"] is not None else (min(temps) if temps else None)
    # --- noteworthy flags read off the hourly data ---
    notes = []
    if lo is not None and lo <= 36 and hours:
        coldest = min(hours, key=lambda h: h["temperature"])
        notes.append(f"<b>Frost likely.</b> Temperatures bottom out near {lo}° around {_fmt_hour(coldest['_dt'])} — cover tender plants and mind icy patches on shaded roads at first light.")
    thunder = [h for h in hours if "thunderstorm" in h["shortForecast"].lower()]
    if thunder:
        notes.append(f"<b>Thunderstorms possible</b> from about {_fmt_hour(thunder[0]['_dt'])} to {_fmt_hour(thunder[-1]['_dt'])} — when thunder roars, go indoors.")
    fog = [h for h in hours if "fog" in h["shortForecast"].lower()]
    if fog:
        notes.append(f"<b>Fog</b> in the picture from about {_fmt_hour(fog[0]['_dt'])} to {_fmt_hour(fog[-1]['_dt'])} — slow down in the hollows and on the bridges.")
    if hours:
        windiest = max(hours, key=lambda h: _max_mph(h.get("windSpeed", "")))
        gust = _max_mph(windiest.get("windGust") or "")
        if _max_mph(windiest.get("windSpeed", "")) >= 20 or gust >= 30:
            g = f", gusting to {gust} mph" if gust else ""
            notes.append(f"<b>Gusty.</b> Winds build to {windiest.get('windSpeed','')} from the {windiest.get('windDirection','')} around {_fmt_hour(windiest['_dt'])}{g}.")
        wettest = max(hours, key=lambda h: (h.get("probabilityOfPrecipitation") or {}).get("value") or 0)
        wv = (wettest.get("probabilityOfPrecipitation") or {}).get("value") or 0
        if wv >= 80:
            notes.append(f"<b>Precipitation is near-certain</b> at its peak — a {wv}% chance in the hour around {_fmt_hour(wettest['_dt'])}.")
    notes_html = ""
    if notes:
        notes_html = '<div class="card"><h2 style="margin-top:0">Noteworthy</h2><ul class="notes">' + "".join(f"<li>{n}</li>" for n in notes) + "</ul></div>"
    alerts_html = ""
    for a in day_alerts:
        alerts_html += (f'<div class="alert"><b>⚠ {a["event"]}</b> — {a["headline"]}'
                        f'<br><span class="meta">In effect until {a["expires"]} · National Weather Service</span></div>')
    now_hour = datetime.now(PT).replace(minute=0, second=0, microsecond=0) if date == today else None
    rows = []
    for h in hours:
        pop = (h.get("probabilityOfPrecipitation") or {}).get("value")
        pop_s = f"{pop}%" if pop is not None else "—"
        wind = f'{h.get("windDirection","")} {h.get("windSpeed","")}'.strip()
        gust = h.get("windGust")
        if gust:
            wind += f" · G {gust}"
        cls = ' class="wx-now"' if (now_hour is not None and h["_dt"].replace(minute=0, second=0, microsecond=0) == now_hour) else ""
        tag = ' <span class="nowtag">Now</span>' if cls else ""
        rows.append(f'<tr{cls}><td class="t">{_fmt_hour(h["_dt"])}{tag}</td><td class="temp">{h["temperature"]}°</td>'
                    f'<td class="pop">{pop_s}</td><td>{h["shortForecast"]}</td><td class="wind">{wind}</td></tr>')
    nav = ['<a href="index.html">← Front page</a>']
    mid = ""
    if prev_href:
        mid += f'<a href="{prev_href[0]}">← {prev_href[1]}</a> '
    if next_href:
        mid += f'<a href="{next_href[0]}">{next_href[1]} →</a>'
    nav_html = f'<div class="daynav"><span>{nav[0]}</span><span>{mid}</span></div>'
    slots = _slots(hours)
    if slots:
        maxpop = max(((h.get("probabilityOfPrecipitation") or {}).get("value") or 0) for h in hours)
        dry_note = '<p class="meta">No precipitation expected — the chance reads 0% in every hour.</p>' if maxpop == 0 else ""
        charts_html = ('<div class="card"><h2 style="margin-top:0">The Day in Charts</h2>'
            '<h3 class="wxh">Day at a Glance — temperature over precipitation</h3>' + chart_glance(slots, sr, ss)
            + '<div class="wxgrid">'
            + '<div class="wxcell"><h3 class="wxh">Temperature</h3>' + chart_temp(slots, small=True) + '</div>'
            + '<div class="wxcell"><h3 class="wxh">Precipitation Chance by Hour</h3>' + chart_precip(slots, small=True) + dry_note + '</div>'
            + '<div class="wxcell"><h3 class="wxh">Wind — sustained speed, mph</h3>' + chart_wind(slots, small=True) + '</div>'
            + '</div>'
            + '<p class="meta">Charts drawn from the same National Weather Service hourly forecast as the table below. The hourly feed carries no per-hour precipitation amounts and no gust figures for this point — amounts, when the Weather Service states them, appear in the narrative below.</p></div>')
    else:
        charts_html = ""
    detail_night = f'<p class="detail"><b>Tonight:</b> {d["detail_night"]}</p>' if d.get("detail_night") else ""
    partial = " Showing the rest of today — the hourly forecast begins at the current hour." if (date == today and 0 < len(hours) < 24) else ""
    detail_day = f'<p class="detail">{d["detail"]}</p>' if d.get("detail") else ""
    wind_line = f' · Wind {d["wind_dir"]} {d["wind"]}' if d.get("wind") else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{date.strftime('%A, %B %-d')} Weather — Fiddletown · The Fiddletown Gazette</title>
<meta name="description" content="Hour-by-hour National Weather Service forecast for Fiddletown, California — {date.strftime('%A, %B %-d, %Y')}: temperatures, precipitation by hour, wind, sunrise and sunset.">
{WX_STYLE}
{FSCTL_BOOT}
{FSCTL_STYLE}
</head>
<body>
<div class="topbar"><span class="brand">🗞️ The Fiddletown Gazette</span><a href="index.html">← Front page</a>{FSCTL_CTL}</div>
<div class="wrap">
<p class="kicker">🌦️ The Weather Desk — Hour by Hour</p>
<h1>{date.strftime('%A, %B %-d, %Y')}</h1>
<p class="sub">Fiddletown, California · National Weather Service, Sacramento</p>
{alerts_html}
{notes_html}
<div class="card">
<div class="bigtemps">{(str(hi) + '°') if hi is not None else ''}{(' <span class="lo">/ ' + str(lo) + '°</span>') if lo is not None else ''}</div>
{detail_day}{detail_night}
<p class="meta">☀️ Sunrise {sr.strftime('%-I:%M %p')} · 🌇 Sunset {ss.strftime('%-I:%M %p')} · {dl} of daylight{wind_line}</p>
</div>
{charts_html}
<div class="card">
<h2 style="margin-top:0">Hour by Hour</h2>
<table class="wx"><tr><th>Hour</th><th>Temp</th><th>Precip</th><th>Conditions</th><th>Wind</th></tr>
{"".join(rows)}
</table>
<p class="meta">Precipitation is the National Weather Service's probability for that hour. Hours are Pacific Time.{partial}</p>
</div>
{alm_html}
{nav_html}
<div class="foot">
<p class="meta">Source: National Weather Service forecast for the Fiddletown point (Sacramento office, gridpoint 66,60) · Page generated {stamp} by the Gazette weather desk · <a class="backlink" href="index.html#the-lead">Back to the five-day outlook</a></p>
</div>
</div>
{BEACON}
{FSCTL_BEHAV}
</body>
</html>
"""

def build_day_pages(days, hourly_periods, alerts, stamp):
    by_date = {}
    for h in hourly_periods:
        dt = datetime.fromisoformat(h["startTime"]).astimezone(PT)
        h = dict(h)
        h["_dt"] = dt
        by_date.setdefault(dt.date(), []).append(h)
    today = datetime.now(PT).date()
    moons = moon_data([d["date"] for d in days])
    names = {d["date"]: d["date"].strftime("%a") for d in days}
    written = []
    for i, d in enumerate(days):
        date = d["date"]
        day_alerts = []
        for a in alerts:
            try:
                onset = datetime.fromisoformat(a["onset"].replace("Z", "+00:00")).astimezone(PT) if a.get("onset") else None
                expires = datetime.fromisoformat(a["expires"].replace("Z", "+00:00")).astimezone(PT) if a.get("expires") else None
            except Exception:
                continue
            day_start = datetime(date.year, date.month, date.day, tzinfo=PT)
            day_end = day_start + timedelta(days=1)
            if (onset is None or onset < day_end) and (expires is None or expires > day_start):
                day_alerts.append({"event": a.get("event", "Weather alert"),
                                   "headline": a.get("headline", ""),
                                   "expires": expires.strftime("%a %-I:%M %p") if expires else "further notice"})
        prev_href = (f'wx-{days[i-1]["date"].isoformat()}.html', names[days[i-1]["date"]]) if i > 0 else None
        next_href = (f'wx-{days[i+1]["date"].isoformat()}.html', names[days[i+1]["date"]]) if i < len(days) - 1 else None
        html = day_page(d, by_date.get(date, []), day_alerts, stamp, prev_href, next_href, today, moon=moons.get(date))
        fn = REPO / f"wx-{date.isoformat()}.html"
        fn.write_text(html, encoding="utf-8")
        written.append(fn.name)
    keep = set(written)
    # Grace window (desk fix, Nov 19, 2026): a day page must outlive the front
    # pages that link to it. Any still-open copy of a recent edition links that
    # edition's five days; deleting a page the moment it rolls out of the
    # window 404s yesterday's paper (Dave hit exactly this on Nov 19, tapping
    # the Nov 18 column of the previous night's edition after the morning run
    # had pruned wx-2026-11-18.html). Keep every page dated today-3 or later;
    # prune only older pages.
    grace = today - timedelta(days=3)
    for old in REPO.glob("wx-*.html"):
        if old.name in keep or not re.fullmatch(r"wx-\d{4}-\d{2}-\d{2}\.html", old.name):
            continue
        try:
            page_date = datetime.strptime(old.name[3:13], "%Y-%m-%d").date()
        except ValueError:
            continue
        if page_date < grace:
            old.unlink()
    return written


def fetch_json(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def bake_reader_counts(html):
    """Bake the current reader total into the front page's [data-visitor-count]
    spans (Dave, Nov 16, 2026 — "I don't see the reader count on the desktop
    version"): the spans' number is normally filled at view time by the counter
    beacon script, so anything on the reader's machine that blocks that script
    (a privacy/ad blocker on desktop is the usual case) leaves a blank where
    the number belongs. The baked number is refreshed on every run of this
    tool (i.e. every edition); where the beacon does run, it overwrites the
    baked number with the live one. Best-effort: any failure keeps the
    previously baked number — never blank the spans."""
    try:
        url = ("https://visitor-counter.dave-5d7.workers.dev/counts?site=fiddletown-gazette&paths="
               + urllib.parse.quote("/fiddletown-gazette/", safe=""))
        data = fetch_json(url)
        counts = data["counts"]["/fiddletown-gazette/"]
        total = counts["total"]
        today = counts["today"]
        html = re.sub(r"<span data-visitor-count>\d*</span>",
                      f"<span data-visitor-count>{total}</span>", html)
        # Today / all-time pair spans (Dave, Nov 20, 2026 — masthead + topbar,
        # filled live by readers.js; baked here so they are never blank).
        html = re.sub(r"<span data-rc-today>\d*</span>",
                      f"<span data-rc-today>{today}</span>", html)
        html = re.sub(r"<span data-rc-total>\d*</span>",
                      f"<span data-rc-total>{total}</span>", html)
        return html
    except Exception:
        return html

def main():
    dry = "--dry-run" in sys.argv
    data = fetch_json(FORECAST_URL)
    hourly = fetch_json(HOURLY_URL)["properties"]["periods"]
    try:
        alerts = [f["properties"] for f in fetch_json(ALERTS_URL).get("features", [])]
    except Exception:
        alerts = []  # best-effort: pages still generate without the alerts block
    gen = data["properties"].get("generatedAt") or data["properties"].get("updateTime")
    stamp = datetime.fromisoformat(gen.replace("Z", "+00:00")).astimezone(PT).strftime("%a %b %-d, %-I:%M %p PT")
    days = build_days(data["properties"]["periods"])
    panel = render(days, stamp, snowline_text(days))
    if dry:
        print(panel)
        return
    written = build_day_pages(days, hourly, alerts, stamp)
    html = INDEX.read_text(encoding="utf-8")
    if 'id="forecast-panel-style"' in html:
        html = re.sub(r'<style id="forecast-panel-style">.*?</style>', lambda m: STYLE, html, count=1, flags=re.S)
    else:
        html = html.replace("</head>", STYLE + "\n</head>", 1)
    if "<!-- FORECAST:BEGIN" in html:
        html = re.sub(r"<!-- FORECAST:BEGIN.*?<!-- FORECAST:END -->", panel, html, flags=re.S)
    else:
        m = re.search(r"(<!-- /LEAD:HEADLINE --></h2>\n)", html)
        if not m:
            sys.exit("ERROR: no FORECAST markers and no lead headline anchor found; index.html untouched.")
        html = html.replace(m.group(1), m.group(1) + panel + "\n", 1)
    html = bake_reader_counts(html)
    INDEX.write_text(html, encoding="utf-8")
    print(f"Forecast panel spliced into index.html (NWS generated {stamp}); day pages: {', '.join(written)}.")

if __name__ == "__main__":
    main()
