# Midday Edition — Weather — Fri Dec 11, 2026 (gathered ~12:30 PM PT)

Source: NWS api.weather.gov, point 38.5035,-120.7574 — grid STO/66,60, zone CAZ134.

## Alerts
- **NONE.** Active alerts for the point: 0. No headline/expiry to print.

## Current conditions (approx, hourly forecast)
- 12 PM: 50°F, Mostly Sunny, PoP 0%, wind 6 mph
- 1 PM: 51°F, Mostly Sunny, PoP 0%, wind 6 mph
- Clear/dry, no precipitation expected through the outlook.

## This Afternoon (Fri)
- Sunny. High near 52, temperatures falling to around 46 in the afternoon.
- North-northwest wind around 6 mph. PoP 0%.
- Hourly: 2 PM 51°F, 3 PM 50°F, 4 PM 48°F Sunny, 5 PM 46°F Sunny.

## Tonight (Fri night)
- Patchy fog between 11pm and midnight, then areas of frost.
- Partly cloudy, low around 34. East-northeast wind around 3 mph. PoP 0%.
- Evening hourly: 6 PM 41°F Mostly Clear, 8–9 PM 39°F Mostly Cloudy, 11 PM 38°F Patchy Fog.

## Tomorrow — Saturday Dec 12
- Widespread frost before 9am. Sunny. High near 48, temperatures falling to around 43 in the afternoon. North wind around 3 mph. PoP 0%.
- Saturday Night: Mostly clear, low around 34, ENE wind ~3 mph.

## Extended (for panel context)
- Sunday: Sunny, high 51 / low 38 (Mostly Clear night).
- Monday: Sunny, high 55 / low 40.
- All dry, PoP 0% throughout.

## Snow Level (gridpoints STO/66,60 `snowLevel`, metres → feet, converted to PT)
Dry conditions — this is where snow *would* fall, not snow on the ground.
- Fri 10 AM PT (18Z): 1,448 m = 4,751 ft
- Fri 1 PM PT (21Z): 1,304 m = 4,277 ft — **~4,300 ft this afternoon**
- Fri 4 PM PT (00Z Sat): 1,160 m = 3,805 ft
- Fri 7 PM PT (03Z): 1,240 m = 4,068 ft
- Fri 10 PM PT (06Z): 1,288 m = 4,226 ft — **tonight roughly 3,800–4,200 ft**
- Sat 4 AM PT (12Z): 1,072 m = 3,517 ft
- Sat 7 AM PT (15Z): 1,024 m = 3,360 ft
- Gazette phrasing: "around 4,300 ft this afternoon, easing to around 3,800–4,200 ft tonight." Reference: Ham's Station ~5,430 ft (above the snow level, but no precipitation forecast).

## Forecast Panel Run
- Command: `python3 tools/forecast_panel.py` in ~/workspace/projects/fiddletown-gazette
- **Exit status: 0 (success)**
- Output: "Forecast panel spliced into index.html (NWS generated Fri Dec 11, 12:30 PM PT); day pages: wx-2026-12-11.html, wx-2026-12-12.html, wx-2026-12-13.html, wx-2026-12-14.html, wx-2026-12-15.html."
- `git diff --stat`: 6 files changed, 30 insertions(+), 30 deletions(-) — index.html (6 lines), wx-2026-12-11.html (12), wx-2026-12-12.html (14), wx-2026-12-13.html (12), wx-2026-12-14.html (8), wx-2026-12-15.html (8).
- Panel now stamped "National Weather Service · Fri Dec 11, 12:30 PM PT" (was 6:09 AM PT). New panel summary: Today high 52 / low 34; Sat frost then sunny 48/34 (panel day values per regenerated forecast); Sun sunny; Mon sunny 55/40 — all Dry.
- Change left in place in the working tree for the edition commit. Not committed/pushed by this gather step.
