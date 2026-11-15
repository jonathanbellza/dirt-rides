# Lesotho Dec 2026 – trip plan handoff

Planned with Claude Code on 2026-11-15. This file records the current state of the plan, the decisions behind it, and what is still open.

## The riders and the rules

- A group on **medium adventure bikes with off-road tyres**. 4x4-grade passes are fine.
- **Fuel range:** the shortest-range bike does **200–300 km**. Plan with fuel no more than about **200 km** apart, and everyone carries **5 L spare**.
- **Daily distance:** about **320 km** at most. Going over is acceptable when it buys a fuel stop or a key sight.
- **Surface:** as much dirt as possible. The riders are **heavily dirt-biased**: take dirt detours and village tracks off tar even when they're slower or a bit longer, and only back off for fuel, daily distance or safety. **Exception: Day 1 and the last day (to and from JHB) stay on tar.** Technical passes were explicitly asked for, but only in dry weather.
- **Overnights:** characterful country inns and pubs.
- **Activity in gpx.studio:** use **Motorcycle**. The Bike profile won't route on the N3, which explains the earlier "marker lands next to the road" problem.

## Files

The route files are in `files\Lesotho Dec 2026\` in this repo. Superseded versions are in `_archive\` there; nothing has been deleted.

| Day | File | km | Dirt | Overnight |
|---|---|---|---|---|
| 1 | `Day 1 - JHB to Underberg via Harrismith.gpx` | 516 | ~82 | Underberg |
| 2 | `Day 2 Sani Pass into Lesotho Dirt.gpx` (the user's own file) | 211 | ~76 (km 138 on is all dirt, ridden by the user in 2025; ~61% tar) | Motebong Lodge |
| 2 more dirt | `Day 2 - Sani Pass into Lesotho - More Dirt.gpx` (the user's line; Sani top → B17 turn re-routed at bias 0.15, via Mokhotlong fuel) | 207 | ~94 | Motebong Lodge |
| 3 | `Day 3 - Motebong to Semonkong.gpx` | 318 | 186 | Semonkong Lodge |
| 3 alt | `Day 3 - Motebong to Semonkong - Max Dirt.gpx` | 326 | 220 | Semonkong Lodge |
| 3 extra | `Optional - Semonkong Lodge to Maletsunyane Falls (Phororo viewpoint).gpx` | 11 (loop) | ~10 | Semonkong Lodge |
| 4 | `Day 4 - Semonkong to Rhodes.gpx` (edited by the user, via Bloumans Pass) | 384 | ~189 | Walkerbouts Inn, Rhodes |
| 5 (optional) | `Day 5 - Rhodes Loop - Bastervoetpad.gpx`. **Bastervoetpad is graded too extreme (X)** | 280 | 209 | Rhodes again (Rhodes Hotel) |
| 5 alt (optional) | `Day 5 - Rhodes Loop - Carlisleshoek and TTT.gpx` | 86 | 86 | Rhodes again |
| 6 | `Day 6 - Rhodes to Zastron - Technical.gpx` | 273 | 200 | Zastron (Ons Hotel / Nell's) |
| 6 alt | `Day 6 - Rhodes to Zastron - Easy Dirt.gpx` | 247 | 225 | Zastron |
| 7 | `Day 7 - Zastron to Fouriesburg.gpx` | 295 | 153 | Fouriesburg Country Inn |
| 7 alt | `Day 7 - Zastron to Clarens.gpx` | 323 | 156 | Clarens |
| 7 more dirt | `Day 7 - Zastron to Clarens - More Dirt.gpx` (bias 0.15 on the Zastron–Wepener, Ladybrand–Ficksburg and Ficksburg–Fouriesburg legs) | 342 | 210 | Clarens |
| 8 | `Day 8 - Fouriesburg to JHB.gpx` | 344 | — | Home |

### Route outlines

- **Day 1:** TotalEnergies Bonjour on the N3 → Harrismith Wimpy → N3 → leave at Mooi River → the old Day 2 dirt route through Kamberg and Himeville to Underberg.
- **Day 2:** Underberg → Sani Pass → Mokhotlong → B17 tar to the "Dirt or Tar" decision point (km 138). The user rode it in 2025, and everything after that is dirt. OpenStreetMap still tags the A8 (km 185–209) as asphalt. The route follows the B17 route to the "Around Katse or to B&B" decision point, then cuts west to Motebong. It doesn't go to Katse.
- **Day 3:** Motebong → **western side of Katse** (western arm, Mohale tunnel outfall, botanical garden, LHDA viewpoint, dam wall) → Katse village fuel → Thaba-Tseka → Mantšonyane → C502 gravel → Semonkong. Maletsunyane and Boala-Thapo Falls are near the lodge.
  - **Balanced:** dirt bias 0.3.
  - **Max Dirt:** dirt bias 0.1, about 15 km of village tracks.
- **Day 4:** Semonkong → A5 tar to Qacha's Nek (border) → **Bloumans Pass** → Mount Fletcher → Pitseng Pass → Naudé's Nek (2,584 m) → Rhodes. The first ~120 km is almost all tar. It doesn't go over Tsoelike River Pass, which is ~7.5 km away. The surface figures were rebuilt with GraphHopper because the gpx.studio export has no surface tags.
- **Rhodes → Clarens (alt Days 6–7):** about 570 km over two days on the SA side, without technical passes. Day 6: Rhodes → Barkly East (fuel, km 60) → Lundean's Nek → Tele Bridge → Telle valley → Zastron, mostly gravel (dirt bias 0.15). Day 7: Zastron → Wepener (km 70) → Ladybrand (km 164) → Ficksburg (km 232) → Fouriesburg → Clarens, half gravel and half tar (dirt bias 0.3). A single day would be 437–523 km, and the all-dirt line has no fuel for 245 km.
- **Day 5:** a loop from Rhodes. Naudé's Nek eastbound → Maclear → Ugie → **Bastervoetpad** (28 km of 4x4 track) → Barkly East → Rhodes.
- **Day 6:** Rhodes → **Carlisleshoek** up to Tiffindell → along the escarpment → **Volunteershoek** down to Bidstone → Moshesh's Ford → Barkly East → Wartrail → **Lundean's Nek** → Tele Bridge → Telle valley → Zastron.
- **Day 7:** Zastron → Wepener → Ladybrand → Modderpoort → Ficksburg → Fouriesburg.
- **Day 8:** Fouriesburg → Clarens Brewery → Golden Gate → Reitz → Frankfort → N3 → TotalEnergies Bonjour.

## Pass grades for medium ADV bikes (from the MPSA write-ups, 2026-11-15)

Grades: A = easy gravel, B = good ADV riding, C = technical but doable in the dry, X = too extreme for this group (big rocks or low-range crawling).

- **X, avoid:** Volunteershoek (private, 4x4 only, lots of loose and embedded rock; it's in the technical Day 6), Bastervoetpad (low range, about 4 h for 20 km; it's in the original Day 5 loop), Ongeluksnek, Botsoela (C252), Old Mill Drift, Bezuidenhout's Pass (KZN).
- **Closed or private:** Ben MacDhui (Tiffindell land, resort closed since 2020), Dawid se Kop, Mike's Pass, Braamhoek.
- **C, technical but OK in the dry:** Bloumans (Day 4), Tsoelike River, the Tiffindell–Tenahead Traverse (TTT; check gates and access), Heuningneskloof (borderline X: large loose rocks and a farm gate), Mount Paul.
- **B:** Sani, Naudé's Nek, Pitseng, Lundean's Nek, Carlisleshoek (dry only), Ramatselitso's, Fetcani, Pot River, Elandshoogte, Luzi Poort, Otto du Plessis, Bottelnek, Jouberts.
- Almost none of these are rated OK in the wet.

## Fuel notes

- **Rhodes has no fuel**, according to the Rhodes Info Centre. Fill up at Mount Fletcher on Day 4.
- **Longest gap:** about **218 km**, from Mount Fletcher (Day 4, km 210) through Rhodes to Maclear (Day 5, km 105). Use the spare fuel here.
- **Unreliable stations:** riders report that Semonkong's fuel is often dry and Thaba-Tseka's is sometimes patchy. Top up at Mantšonyane on Day 3.
- **Barkly East:** the 24-hour OVK garage isn't on OpenStreetMap, so its waypoint is at the town centre.

## Decisions and why

- **Day 3 goes round Katse's western side.** The user's Day 2 no longer visits Katse, so Day 3 covers it.
- **Day 3 Max Dirt includes the Katse fuel stop** even though it takes the day to 326 km. The user accepted going over the limit for fuel.
- **Day 3 variants:** both are kept. The user will choose later.
- **Technical passes:** the user asked for them, which added the Day 5 Rhodes loop. The trip is now **8 days**.
- **Bad-weather fallback for Day 6:** `_archive/Day 5 - Rhodes to Zastron (no technical passes).gpx`. It runs Rhodes → Barkly East → Lundean's Nek → Zastron, 226 km, with no 4x4 passes.
- **Ben Macdhui** is left out because Walkerbouts reports it's closed to vehicles.

## Surface verification (Google Earth, 2026-11-15)

I checked 26 sample points across all days against Google Earth imagery dated 2023–2024. **Every tar or dirt label in the files matched.** Two sections are rougher than their map class suggests:

- **Day 3, the C502 about 15 km before Semonkong:** a faint, rough track through eroded ground.
- **Day 1, around km 433:** a narrow two-wheel track, in the dirt section copied from the old Day 2.

## Open items

- [ ] Choose a Day 3 variant, then archive the other. With the dirt bias, **Max Dirt** is the natural choice. It already takes the A3 village tracks at -29.5296, 28.3644.
- [ ] Day 6: the technical version descends Volunteershoek, which is graded X. The suggestion is the Easy Dirt Day 6 (Bokspruit, Tierkrans, Wintersnek, Ballochs, Lundean's Nek, Dangershoek, all A/B), with Carlisleshoek and the TTT moved to the Day 5 loop.
- [ ] Day 5 Carlisleshoek/TTT loop: **fuel**. Rhodes has none, so Mount Fletcher (Day 4 km 271) → Rhodes → loop → Barkly East (Day 6 km 60) is about **259 km** without fuel. Carry extra, or confirm fuel in Rhodes. Also confirm Tiffindell and TTT access.
- [ ] Day 4 is 384 km, so there's no room for more dirt. Option: if the Day 5 loop is skipped, split Day 4 at Qacha's Nek. Semonkong → Qacha's Nek at bias 0.15 is 130 km with 55 km of dirt, instead of 11, and leaves room for Tsoelike River Pass.
- [ ] Choose between the technical Day 6 / Day 7 to Fouriesburg and the easy-dirt Day 6 / Day 7 to Clarens. If Clarens wins, Day 8 starts there (35 km shorter).
- [ ] Decide whether to add Tsoelike River Pass to Day 4. It's already 384 km.
- [ ] If more certainty is wanted, do a denser Google Earth check (one point every 5 km) on the C502 into Semonkong, Bastervoetpad, Carlisleshoek and Volunteershoek.
- [ ] Optionally remove the "Katse View Point" waypoint from Day 2. It's now 13 km off that route.
- [x] ~~Option for Day 8: a gravel finish~~ Not wanted, because the first and last days stay on tar. Was: a gravel finish from Clarens to Gauteng via Reitz, Frankfort and Villiers (about 350 km, roughly 90% gravel).
- [ ] Before the trip, confirm current conditions for Naudé's Nek, Pitseng, Carlisleshoek, Volunteershoek and Bastervoetpad, and fuel at Rhodes, Semonkong and Thaba-Tseka.

## How the routes were built

- **Routing:** `tools/route-builder/routekit.py` calls `https://graphhopper.gpx.studio/route` with the `motorbike` profile. A dirt bias lowers the priority of paved roads.
- **Points of interest:** fuel, inns, waterfalls and viewpoints came from Overpass at `https://overpass.gpx.studio/api/interpreter`. That mirror doesn't support `area[...]` queries, so use bounding boxes.
- **Research:** inns and pass difficulty came from web research (Tracks4Africa, Wild Dog, Dangerous Roads, Rhodes Info Centre, Walkerbouts).
- **Visual checks:** done in gpx.studio through Playwright. The Playwright MCP only uploads files from inside the working folder, so copy GPX files into `.playwright-mcp/` first and delete them afterwards.
