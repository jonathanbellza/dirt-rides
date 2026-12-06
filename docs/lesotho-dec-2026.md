# Lesotho Dec 2026 – trip plan handoff

Planned with Claude Code on 2026-11-15 and changed on 2026-11-27 to a **6-day / 5-night** trip. It still leaves Lesotho at Qacha's Nek, but then heads home through the KZN Midlands, Greytown and the Anglo-Zulu battlefields instead of going round Lesotho's western side via Rhodes and Zastron. On 2026-11-30 the last night moved to **Newcastle** (family there), and the ride home goes via Wakkerstroom on about 50% dirt. On 2026-12-06 it grew to **7 days / 6 nights**: night 4 is now **Flitwick Ranch** near Swartberg (just after Qacha's Nek), night 5 is in **Greytown**, and Isandlwana is back on the route. This file records the current state of the plan, the decisions behind it, and what is still open.

## The riders and the rules

- A group on **medium adventure bikes with off-road tyres**. 4x4-grade passes are fine.
- **Fuel range:** the shortest-range bike does **200–300 km**. Plan with fuel no more than about **200 km** apart, and everyone carries **5 L spare**.
- **Daily distance:** about **320 km** at most. Going over is acceptable when it buys a fuel stop or a key sight.
- **Surface:** as much dirt as possible. The riders are **heavily dirt-biased**: take dirt detours and village tracks off tar even when they're slower or a bit longer, and only back off for fuel, daily distance or safety. **Exception: Day 1 (out of JHB) stays mostly on tar. The last day (Day 7, Newcastle → JHB) aims for about 50% dirt with a good lunch stop (the user's request, 2026-11-30).** Technical passes were explicitly asked for, but only in dry weather.
- **Overnights:** characterful country inns and pubs.
- **Activity in gpx.studio:** use **Motorcycle**. The Bike profile won't route on the N3, which explains the earlier "marker lands next to the road" problem.

## Files

The route files are in `files\Lesotho Dec 2026\` in this repo. Superseded versions are in `_archive\` there; nothing has been deleted.

| Day | File | km | Dirt | Overnight |
|---|---|---|---|---|
| 1 | `Day 1 - JHB to Underberg via Harrismith.gpx` | 516 | ~82 | Underberg |
| 2 | `Day 2 - Sani Pass to Katse (Bernliz).gpx` (the user's own line to km ~195, then the Katse western-side ride) | 256 | ~110 (km 138 on is all dirt, ridden by the user in 2025) | Bernliz Guest House, Katse |
| 2 more dirt | `Day 2 - Sani Pass to Katse (Bernliz) - More Dirt.gpx` (the user's line; Sani top → B17 turn re-routed at bias 0.15, via Mokhotlong fuel; then Katse) | 251 | ~125 | Bernliz Guest House, Katse |
| 3 | `Day 3 - Bernliz to Semonkong.gpx` | 245 | ~143 | Semonkong Lodge |
| 3 alt | `Day 3 - Bernliz to Semonkong - Max Dirt.gpx` | 248 | ~161 | Semonkong Lodge |
| 3 extra | `Optional - Semonkong Lodge to Maletsunyane Falls (Phororo viewpoint).gpx` | 11 (loop) | ~10 | Semonkong Lodge |
| 4 | `Day 4 - Semonkong to Flitwick Ranch via Qacha's Nek.gpx` | 220 | ~103 | Flitwick Ranch, Swartberg |
| 4 optional | `Day 4 - Semonkong to Flitwick Ranch via Bloumans Pass (optional).gpx` | 241 | ~98 + the pass | Flitwick Ranch, Swartberg |
| 5 | `Day 5 - Flitwick Ranch to Greytown via Underberg and Howick.gpx` | 296 | ~153 (52%) | Greytown (not booked yet) |
| 6 | `Day 6 - Greytown to Newcastle via Rorke's Drift and Isandlwana.gpx` | 321 | ~211 (66%) | Newcastle (family) |
| 7 | `Day 7 - Newcastle to JHB via Wakkerstroom.gpx` | 356 | ~176 (49%) | Home |

### Route outlines

- **Day 1:** TotalEnergies Bonjour on the N3 → Harrismith Wimpy → N3 → leave at Mooi River → the old Day 2 dirt route through Kamberg, Lotheni, Nzinga and Bucklands passes and Himeville to Underberg.
- **Day 2:** Underberg → Sani Pass → Mokhotlong → B17 tar to the "Dirt or Tar" decision point (km 138). The user rode it in 2025, and everything after that is dirt. OpenStreetMap still tags the A8 (km ~185–195) as asphalt. The route follows the B17 route to the "Around Katse or to B&B" decision point (km ~180), heads west towards Motebong, and at km ~195 turns south onto the **western side of Katse**: western arm (km ~210) → Mohale tunnel outfall (km ~236) → Katse Botanical Garden → **Bernliz Guest House** (km ~251–256). The Katse section is the old Day 3 Max Dirt line.
- **Day 3:** Bernliz → **LHDA Visitor Centre & viewpoint** (km 6) and **Katse Dam wall** (km 12) → Katse village fuel (km 20) → Thaba-Tseka (km 81) → Mantšonyane (km 128) → C502 gravel → Semonkong (km ~245). Maletsunyane and Boala-Thapo Falls are near the lodge.
  - **Balanced:** dirt bias 0.3.
  - **Max Dirt:** dirt bias 0.1, about 15 km of village tracks.
- **Day 4:** Semonkong → A5 tar to Qacha's Nek (km 0–116, the user's own line from the old Day 4, mostly tar) → border → **east** on gravel (D631 back roads via Cedarville, the old Day 4 line to its km 186) → D355/R394 gravel → R617 → **TWK Swartberg** fuel (km 212, unconfirmed) → D630 → **Flitwick Ranch** (km 220).
  - **Optional: Bloumans Pass** (separate file). After the Qacha's Nek fuel (km 115), don't cross the border. Go north-east on gravel to the south end of **Bloumans Pass** (km 127), over the summit at 2364 m (km 129) to the B45 (km 133), then east on the B45 tar to **leave Lesotho at Ramatseliso's Gate** (km 160). Rejoin the normal Day 4 line on the SA side. It adds +21 km (241 km in all) plus about 1 h for the pass itself. It's dry weather only. Decide on the day at Qacha's Nek: the two versions only differ between there and the SA-side rejoin.
- **Day 5:** Flitwick Ranch → D630/R617 → rejoin the old Day 4 line (D609 back roads via Swartberg) → **Underberg** fuel (km 81) → Impendle back roads (P127/P130) → Dargle Valley (km 180; Everglades is now just a ride-through) → **Nelson Mandela Capture Site** (km 210) → **Howick Falls** (km 219) and Howick fuel (km 220) → back roads to Greytown (R103/P162/P142/P141, bias 0.3) → **Greytown** (km 296). It doesn't touch Day 1's Lotheni Road; Bucklands Pass is 5 km away. The Greytown end point is a town-centre placeholder (at the Engen): move it to the booked place.
- **Day 6:** Greytown fuel (km 0) → the Msinga back roads (P17, L-roads, P365; Tugela Ferry Shell top-up at km 74) → **Elandskraal Pass (P194)** (km 122) and the Lutheran church (km 130) → P190 → **Rorke's Drift Museum** (km 147) → **Isandlwana out-and-back** on gravel (P190/D30/P372, 37 km, all dirt; battlefield at km 165, back at Rorke's Drift ~km 184) → **Noustrop Pass (P53)**, the 1879 military road, climbing to Helpmekaar (top at km 200) → R33 → **Van Tonder's Pass (P193)**: ride down from the top (km 221) to the bottom (km 229) and back up the same road → R33/R68 → **Dundee** fuel (km 263) → R621/N11 → Newcastle (km 321). From the Noustrop top it takes the fastest route. The Newcastle end point is a town-centre placeholder: move it to the family's address.
- **Day 7:** Newcastle → R34 → **Schuinshoogte (P279)**, on the Ingogo battlefield (km 21) → **Mollshoogte (P215)** up the escarpment (km 57) → **Barrowfield Pass (P42)** (km 76) → R543 → **lunch at Thyme Out, Wakkerstroom** (km 99) → gravel P42/P290 → **Volksrust** fuel (km 135) → back roads (S466 etc.) → **Standerton** fuel (km 233) → R23 → N3 → TotalEnergies Bonjour (km 356). Bias 0.15 to Standerton, then the fastest route. ~176 km dirt (49%), ~9 h.

## Pass grades for medium ADV bikes (from the MPSA write-ups, 2026-11-15)

Grades: A = easy gravel, B = good ADV riding, C = technical but doable in the dry, X = too extreme for this group (big rocks or low-range crawling).

- **On the current route:** Sani (B), Qacha's Nek Pass (A), Schuinshoogte P279 (A; rutted, with bad corrugations on one corner), Mollshoogte P215 (A), Barrowfield P42 (A), Elandskraal P194 (A; "any vehicle", but watch the fast local traffic), Noustrop P53 (B; gravel in fairly good condition, but max 1:5 and sharp stones with a real puncture risk; avoid it in the wet). Van Tonder's Pass P193 (A; 7.1 km, max 1:10, "any vehicle" in the dry; ridden down and back up on Day 6).
- **X, avoid:** Volunteershoek (private, 4x4 only, lots of loose and embedded rock), Bastervoetpad (low range, about 4 h for 20 km), Ongeluksnek, Botsoela (C252), Old Mill Drift, Bezuidenhout's Pass (KZN).
- **Closed or private:** Ben MacDhui (Tiffindell land, resort closed since 2020), Dawid se Kop, Mike's Pass, Braamhoek.
- **C, technical but OK in the dry:** Bloumans (optional on Day 4; 6.4 km gravel / two-spoor, max 1:4, deep ruts. MPSA (filmed 2025) says a high-clearance 4x4 with low range, Grade 2–3, ~1 h, best done with more than one vehicle, so it's at the hard end of C. The route rides it north, which makes the 1:4 side a climb), Tsoelike River, the Tiffindell–Tenahead Traverse (TTT; check gates and access), Heuningneskloof (borderline X: large loose rocks and a farm gate), Mount Paul.
- **B:** Sani, Naudé's Nek, Pitseng, Lundean's Nek, Carlisleshoek (dry only), Ramatselitso's, Fetcani, Pot River, Elandshoogte, Luzi Poort, Otto du Plessis, Bottelnek, Jouberts.
- Almost none of these are rated OK in the wet.

## Fuel notes

- **Unreliable stations:** riders report that Semonkong's fuel is often dry and Thaba-Tseka's is sometimes patchy. Top up at Mantšonyane on Day 3.
- **Longest gap if Semonkong is dry: about 235 km**, from Mantšonyane (Day 3 km 128) to Qacha's Nek (Day 4 km 115). Fill to the brim at Mantšonyane and carry the 5 L spare.
- **Days 2–3:** Mokhotlong (Day 2 km 92) → Katse village (Day 3 km 20) is about 180 km.
- **Days 4–5:** Semonkong → Qacha's Nek garage (km 116) → TWK Swartberg (Day 4 km 212) → Underberg Shell (Day 5 km 81). Qacha's Nek → Underberg is ~185 km (~206 km with the Bloumans option), so it works even if the TWK depot doesn't sell to the public, but only just with Bloumans. Then Howick (Day 5 km 220, ~140 km on) → Greytown (Day 5 km 296).
- **Day 6, longest gap:** Greytown (km 0) → Dundee (km 263) is about **263 km** with the Isandlwana out-and-back, and there's no fuel on the route in between. **Top up at Tugela Ferry Shell**, 3.4 km off the route at km 74 (a ~7 km round trip). That leaves ~190 km to Dundee, within range but tight. Backup: **Nqutu (TotalEnergies)**, about 15 km past Isandlwana on tar (a ~30 km detour).
- **Day 7:** Newcastle → Volksrust (km 135) → Standerton (km 233) → home (123 km). OpenStreetMap shows no station in Wakkerstroom or Amersfoort, which is why the route goes back through Volksrust after lunch.

## Decisions and why

- **2026-12-06: the trip is now 7 days / 6 nights.** Night 4 is **Flitwick Ranch** (the user's booking.com pick; D630 off the R617, Swartberg, -30.2207, 29.4117), replacing Everglades in the Dargle. Night 5 is in the **Greytown area** (the user picked this from Greytown, Howick/Dargle, Rorke's Drift or leave open). That splits Flitwick → Newcastle into 296 + 321 km and leaves room for the **Isandlwana out-and-back** from Rorke's Drift, which had been dropped for length. Day 4 joins Flitwick from the old Day 4 line at km 186 (D355/R394 gravel, the most dirt of the cut points tried); Day 5 leaves on D630/R617 and rejoins the old line at its km 201. The old Day 4 (→ Dargle, both variants), Day 5 (Dargle → Newcastle) and Day 6 (Newcastle → JHB, now Day 7 unchanged) are in `_archive\`.
- **2026-11-27: the trip is now 6 days / 5 nights.** Days 1–3 are unchanged. After Qacha's Nek the route turns east into KZN, through Greytown to the battlefields and home, instead of the Rhodes / Zastron / Clarens loop. The old Days 4–8 (Semonkong → Rhodes, the Rhodes loops, Rhodes → Zastron, Zastron → Clarens/Fouriesburg, → JHB) are in `_archive\`.
- *(Superseded on 2026-12-06 by Flitwick Ranch.)* **Night 4 is in the Dargle / Impendle area (the user's choice)**, not back in Underberg. That makes Day 4 long (363 km); at the time it left Day 5 (to Rorke's Drift) at 292 km. The user preferred this to an Underberg night (Day 4 ≈ 262 km, Day 5 ≈ 326 km). Everglades Country Hotel was picked as the country inn there. Old Halliwell Country Inn (Curry's Post) would make Day 4 433 km.
- **2026-11-30: Night 5 moved to Newcastle** (now night 6), where the user has family, replacing Rorke's Drift. The old Day 5 (→ Rorke's Drift Hotel) and Day 6 (→ JHB via Isandlwana) are in `_archive\`.
- *(Superseded on 2026-12-06: the Greytown night splits this day and Isandlwana is back.)* **Day 5 to Newcastle (the user picked this from four options):** to keep the day near 365 km it drops the Khyber Pass and Curry's Post, but keeps Howick (falls and fuel), the Msinga roads, Elandskraal and the Rorke's Drift Museum. Noustrop Pass (+19 km, ~15 min) and Van Tonder's Pass were added afterwards at the user's request. Van Tonder's is ridden down and back up (+17 km, ~40 min), not through the valley via P192/P33 (+37 km), to keep the day near 400 km. **Isandlwana is no longer on the route.** Adding it via Nqutu would take Day 5 to ~430 km / ~11.5 h. Keeping the full old Day 5 and riding on to Newcastle would be ~410 km / ~12 h.
- **Day 7 (was Day 6), Newcastle → JHB, is ~50% dirt (the user's request)**, with lunch at **Thyme Out in Wakkerstroom** (km 99), the best-reviewed food in the area. Backups in town are Wakkerstroom Country Inn (serves lunch 7 days), De Oude Stasie, The Bistro and the Mucky Duck. The morning crosses three gravel passes over the Majuba/Wakkerstroom escarpment. After lunch it goes back via Volksrust for fuel, then on back roads to Standerton and tar home. A line via Amersfoort was 53% dirt, but it had a 222 km fuel gap (Newcastle → Standerton), so it was rejected.
- **Day 4 goes through Underberg, not Bulwer.** Both lines are about 361 km; Underberg has more fuel.
- **Day 5 avoids Day 1's roads.** Day 1 already rides Lotheni, Nzinga, Bucklands and Nottingham Road, so Day 5 reaches Greytown via Howick and the R103/P142 back roads. (The Khyber Pass was dropped on 2026-11-30 to make room for the ride on to Newcastle.)
- **2026-11-30: Night 2 moved from Motebong Lodge to Bernliz Guest House** (Bokong, at Katse; the user's choice), so the Katse western-side ride moved from Day 3 to the end of Day 2. Day 2 grows from ~207 to ~251–256 km and Day 3 drops from ~318–326 to ~245–248 km. The dam wall and LHDA viewpoint are left for the Day 3 morning, because they're on the way out to the Katse fuel. The Motebong versions of Days 2 and 3 are in `_archive\`.
- **Both Day 2 variants use the Max Dirt (bias 0.1) line round Katse.** The Day 3 variants differ only after Bernliz.
- **Day 3 variants:** both are kept. The user will choose later.

## Surface verification (Google Earth, 2026-11-15)

I checked 26 sample points across the original 8-day plan against Google Earth imagery dated 2023–2024. **Every tar or dirt label in the files matched.** Two sections are rougher than their map class suggests:

- **Day 3, the C502 about 15 km before Semonkong:** a faint, rough track through eroded ground.
- **Day 1, around km 433:** a narrow two-wheel track, in the dirt section copied from the old Day 2.

Days 4 (after Qacha's Nek) to 7 haven't been checked against imagery yet.

## Open items

- [ ] Choose a Day 3 variant, then archive the other. With the dirt bias, **Max Dirt** is the natural choice. It already takes the A3 village tracks at -29.5296, 28.3644.
- [ ] Book night 5 in Greytown and move the Day 5 end / Day 6 start waypoint to it. Candidates found so far (none checked for bike parking or group rooms): Lord Grey Guesthouse (Victorian homestead above the town centre), Cape Robin Guesthouse, The Rawstornes @ 268, Lady Leuchars. Old Halliwell Country Inn (Curry's Post, pub) is a ~54 km detour from Greytown.
- [ ] Flitwick Ranch: ask whether they serve dinner (listings mention an on-site restaurant) and confirm secure parking for the bikes.
- [ ] Confirm the TWK Swartberg fuel depot (Day 4 km 212) sells to the public, and its hours. Without it, Qacha's Nek → Underberg is ~185 km (~206 km via Bloumans).
- [ ] Night 6 is with family in Newcastle: move the Day 6 end / Day 7 start waypoint to their address.
- [ ] Day 4 is now short (220 km). If the group wants more, there's room for a dirt loop around Swartberg/Cedarville before Flitwick, or take the Bloumans option.
- [ ] Book lunch at Thyme Out, Wakkerstroom (063 945 5816, WhatsApp too; www.thyme-out.co.za). Listings say it may be closed on Mondays, so check against the Day 7 date.
- [ ] Day 6 is 321 km with 66% dirt. If time runs short, skip the Van Tonder's out-and-back (saves ~17 km, ~40 min). If it's also wet, skip Noustrop too and take P190/R33 from Rorke's Drift to Dundee (saves another ~19 km).
- [ ] Check the Rorke's Drift Museum and Isandlwana visitor centre opening hours. The group reaches them around midday on Day 6 (km 147 and 165).
- [ ] Day 6's Msinga section (Greytown → Elandskraal) runs on small local L-roads. Check it on Google Earth and ask locals about current conditions.
- [ ] Do a Google Earth surface check of Days 4–7 (incl. the new Flitwick and Isandlwana legs).
- [ ] If the Bloumans option is likely, confirm Ramatseliso's Gate opening hours. It's a small post and SARS doesn't publish its hours. Expect to reach it mid-afternoon after ~160 km and the pass.
- [ ] Book Bernliz Guest House (+266 5636 8872 / 6220 0678, bernlizreservations@gmail.com). Its exact position isn't published: the waypoint is a placeholder at Katse Village (-29.3352, 28.4797), about 16 minutes' walk from the Botanical Garden. Move it to the real spot and ask whether they serve dinner.
- [ ] Choose a Day 2 variant (the user's line or More Dirt), then archive the other.
- [ ] Before the trip, confirm current conditions for Sani, Elandskraal and the Day 7 passes (Schuinshoogte, Mollshoogte, Barrowfield), and fuel at Semonkong and Thaba-Tseka.

## How the routes were built

- **Routing:** `tools/route-builder/routekit.py` calls `https://graphhopper.gpx.studio/route` with the `motorbike` profile. A dirt bias lowers the priority of paved roads.
- **Points of interest:** fuel, inns, waterfalls and viewpoints came from Overpass at `https://overpass.gpx.studio/api/interpreter`. That mirror doesn't support `area[...]` queries, so use bounding boxes.
- **Research:** inns and pass difficulty came from web research (Tracks4Africa, Wild Dog, Dangerous Roads, Rhodes Info Centre, Walkerbouts) and the MPSA write-ups.
- **Visual checks:** done in gpx.studio through Playwright. The Playwright MCP only uploads files from inside the working folder, so copy GPX files into `.playwright-mcp/` first and delete them afterwards.
