# Evening Edition report — Mon Dec 21, 2026

**Edition:** Evening Edition — published 5:30 PM PT, Mon Dec 21, 2026. https://davedellaquila.github.io/fiddletown-gazette/ · DOM gate PASS on the built index.html (fx-leaves per rotation, N=3×24+2).

## Lead items
- **SR-88 westbound REOPENED at the San Joaquin/Amador county line.** Caltrans' 5:26 PM SR-88 report no longer carries the midday westbound closure for the Collier Rd collision, and the CHP CAD Stockton board (live browser read, updated 5:27:06 PM) no longer lists that collision. Leads the Safety Wire and Lead board.
- **CHP board (7 incidents):** two no-injury SR-88 snow collisions in the high country — 2:26 PM west of Silver Lake / Bear River Dam (vehicles stuck in snow both directions; out of roadway by 4:47 PM) and 3:50 PM before Kirkwood (two Subarus, northbound lanes briefly blocked; both out of roadway by 5:00 PM, no tow needed); collision of unknown injury SR-4 / Moran Rd, San Andreas area, 4:33 PM; two I-5 / French Camp Rd collisions (Stockton area); Peltier Rd hazard; Amador/Calaveras chain-control posting (latest line 1:29 PM: R2 SR-88 Ham's Station to Crystal Springs; Carson Spur open). The midday Dufrene Rd hazard no longer appears.
- **Storm close-out:** Sierra Winter Storm Warning expired 4:00 PM today (verified: no Sacramento Sierra warning in the active CA alerts at the evening read; no alert for the Fiddletown point). No foothills storm totals were published by the evening read — none printed. Cold Weather Advisory (issued 12:17 PM) covers western Amador/El Dorado counties, 1 AM Tue–9 AM Wed, lows 24–32; Fiddletown's point not under it, scope stated.
- **Weather:** Tonight widespread frost after 7 PM, mostly clear, low near 28 rising to ~30 overnight. Tuesday frost before 10 AM, sunny, high near 45.
- **Caltrans fresh reads 5:26–5:27 PM** (hidden_files/evening-2026-12-21-caltrans.json): SR-49/124/104/26 clear in the beat; SR-16 dense-fog advisory west of the beat. Passes tally unchanged: 7 closed · 11 chain · 1 open (Mount Rose, last read Dec 11) · 2 NV check-before-you-go. All 21 rows rebuilt from the fresh reads (3-cell markup preserved; DOM gate PASS). Notable: I-80 chains both directions (EB Gold Run→Truckee; WB Donner Lake Interchange→Gold Run); SR-88 chains Ham's Station→3.5 mi E of Woodfords; SR-44 segment now Bogard→SR-36; SR-36 segment simplified to 4.3 mi W of Mineral→9 mi E.
- **Events (DB only):** 541 published rows from the Firestore widget feed (hidden_files/evening-2026-12-21-events.json) — unchanged from midday. Today: 2 cards (Tunnel of Lights + Great Christmas Light Show). Week Ahead carried forward unchanged.
- **Carried forward unchanged:** This Day in History (Dec 21), Star Chart (sky/2026-12-21.png), Almanac, Burn Day Line, Album of the Day, Editor's Desk.
- **Forecast panel:** tools/forecast_panel.py ran clean (NWS generated Mon Dec 21, 5:29 PM PT); wx day pages refreshed through Dec 25.
- **Stats:** refreshed via tools/build_stats_evening_2026-12-21.py + build_stats_charts.py (today=12, cumulative=584 reader-days, 37 days); passes 7·11·1; CHP board 7; Today count 2; editions 155.
- **Manifest:** build_manifest.py ran clean (edition=2026-12-21-evening, 22 bundles, today_items=2, urgent=False).
- **Snapshot:** editions/2026-12-21-evening.html (links rebased, 42 attributes) + thumbnail rendered + archive.html entry added.

## Flags / gaps
- **Community Wire:** no separate Facebook watch-list sweep was run in this edition; the wire carries a quiet-at-evening item (same disclosure pattern as recent editions).
- **FOR EVENTS BUDDY — not yet in the database:** carried over from midday, still open: (1) Holiday Hometown Gathering — Jackson, Mon Dec 21, 10:00 AM (Lode Down / Explore Amador); (2) Knight Foundry Open Saturday — Sutter Creek, Sat Dec 26, 10:00 AM (Explore Amador December guide); (3) standing Saturday Sourdough Breakfast at Baked in Amador — no record for Sat Dec 26, 2026 in the feed. No new discovery sweep was run this evening beyond the feed check.
- Burn-day status not stated (no machine-readable authority confirmed) — standing Burn Day Line box carries the call-in number.
- Sierra Passes full-fresh clause (Nov 30–Dec 6) has expired; CA routes were still re-read fresh this edition anyway. Nevada-side rows carry last-known status with read times stated.
