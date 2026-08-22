# 環島 Huandao 2026 — RATC Second Edition Cycle Tour

Planning workspace for a **circumnavigation of Taiwan (環島 "Huandao")** by bicycle, based on the **Ride Around Taiwan Cycle (RATC) Second Edition** routes. Trip window: **mid-October to mid-November 2026** (~20 riding days).

**🗺️ [Interactive map — Huandao: Roads Above the Clouds](https://www.google.com/maps/d/edit?mid=1JSPVBOiAm0qC_MSIRZneaWfv_1RBOpk)** (all 8 blocks as toggle-able layers)
**🚴 [Companion map — ACG day rides](https://www.google.com/maps/d/edit?mid=1_0-qpTb0n75wfKk6DzTQh0GnwE4_Bso&usp=sharing)** (54 day rides by region, colored by overlap with the tour)

---

## The route at a glance

The island is split into **8 riding blocks**. The opening has **two alternative variants** — a high-mountain line over Hehuanshan (the 3,275 m Wuling pass) or a lower **Western Hills** line through the Hakka foothills — that **converge at Dapu**, after which the route is common all the way around.

| Block | Days | Route | Dist | Climb | High point |
|-------|:----:|-------|-----:|------:|-----------|
|**01-04 Hi ** ⛰️ | 1–4 | Sanxia>Baling>Nanshan>Lishan>Renai|235km|7070m| 3257m(Wuling)|
|**01-05 W(alt)***|1–5|Sanxia>Nanzhuang>Dongshi>SunMoonLake>Meishan>Dapu|357km|5110m|915m|
| **05-07 Nantou** |5–7|Renai→SunMoonLake→Heshe→Tatajia|151km|4050m|2607m(Tataka) |
| **08-10 S.West** | 8–10 |Tatajia>Dapu → Maolin → Fangliao | 263 km | 2,290 m | 2,614 m |
| **11-12 Taiwan Tail** | 11–12 | Fangliao → Kenting → Dawu | 150 km | 1,330 m | 461 m |
| **13-14 South East** | 13–14 | Dawu → Dulan → Shitiping | 168 km | 1,130 m | 138 m |
| **15-17 Hualien & Taroko** |15–17|Shitiping→Hualien→Taroko→Dongshan|214km|3156m|458m|
| **18-20 North East** |18–20|Dongshan→Jiufen→Jinshan→Dadaocheng|183km|1655 m | 526 m |

*Distances/elevations are GPS-derived from the RATC GPX tracks and are approximate. Block sums use the Day 2A / Day 15A / Day 19-split variants where alternates exist. The 01-04 high point reads 3,257 m by GPS; the Wuling pass (武嶺) is officially **3,275 m** — the highest paved road in East Asia.*

### Full-tour totals (two ways around)

| Variant | Riding days | Distance | Climbing |
|---------|:-----------:|---------:|---------:|
| **Via High Mountains** (01-04 → 05-07 → 08-10 → …) | 20 | ~1,363 km | ~20,680 m |
| **Via Western Hills** (01-05 → 08-10 Days 9–10 → …) | 17 | ~1,239 km | ~13,570 m |

The Western Hills variant reaches Dapu in 5 days (vs. 8 via the High Mountains), skipping Day 8 (Tatajia → Dapu); both share Days 9–20.

## What's in this repo

```
Taiwan/
├── README.md                        ← this file
├── CLAUDE.md                        ← working notes / conventions for AI assistance
├── how-to-generate-poi-guides_v2.md ← the POI-guide workflow this project follows
├── gpx_files_RATC26/                ← source GPX tracks, one folder per block
│   ├── 01-04_Spine_High_Mountains/  ← Day1..Day4 .gpx
│   ├── 01-05_Spine_Western_Hills/
│   ├── 05-07_Nantou/  …  18-20_North_East/
│   ├── East Rift Valley alt route/  ← (skipped — alt routing, not a block)
│   └── Huandao 2026/                ← (skipped — full-island single tracks)
├── kml_blocks_RATC26/               ← one .kml per block (a MyMaps layer each)
├── poi_guides_RATC26/               ← per-block POI guide (.md) + attractions (.csv)
├── gpx_files_acg2taiwan/            ← 54 ACG day rides (separate from the tour)
│   ├── routes_name_dist_gain.txt    ← source stats, as published
│   ├── acg_routes.csv               ← the route inventory
│   └── acg_vs_ratc26_overlap.csv    ← how much each retreads the huandao
├── kml_acg2taiwan/                  ← ACG day rides as MyMaps layers, by region
└── scripts/
    ├── gpxlib.py                    ← shared GPX helpers
    ├── gpx_blocks_to_kml.py         ← regenerates the block KMLs from the GPX
    ├── acg_routes_to_csv.py         ← text file + GPX → acg_routes.csv
    ├── acg_compare_to_ratc26.py     ← overlap of ACG rides vs. the tour
    ├── acg_routes_to_kml.py         ← ACG KML layers, colored by overlap
    └── acg_appendix_table.py        ← the README's ACG appendix table
```

Each block ships three artifacts:
- **`<block>.kml`** — the day-routes as colored lines; import as one toggle-able Google MyMaps layer.
- **`<block>_poi.md`** — full guide: route table, per-day highlights, route notes, regional/cultural context, and a ceramics note.
- **`<block>_attractions.csv`** — `Name, Location, Day, Category, Description` for direct MyMaps import (108 POIs total across the tour).

## Using the maps (Google MyMaps)

Google MyMaps collapses any single imported KML into **one layer**, so the tour is built as **one KML per block → one layer per block** (8 layers, under MyMaps' 10-layer cap):

1. Create/open the map, add a layer, **Import** a block's `.kml`. Repeat per block, one layer each.
2. Set each layer's line **color** in the MyMaps UI (KML styles are often ignored on import).
3. To drop attraction pins, add another layer and **Import** the block's `_attractions.csv`; set **Position = Location**, **Title = Name**. The `Day`/`Category` columns are available for styling markers.

Regenerate the KMLs anytime after editing the GPX:
```bash
python3 scripts/gpx_blocks_to_kml.py
```

## The ACG day rides — and what's actually new

`gpx_files_acg2taiwan/` holds a second, independent collection: **54 ACG day rides** across five regions (**N**orth, **W**est, **E**ast, **S**outh, **X** cross-island). Since the huandao already laps the island, the useful question is *which of these ride roads the tour doesn't already cover.*

That's measured rather than eyeballed. Each ride is resampled to even 50 m spacing, and every sample is tested against a grid index of all RATC26 track points at **100 m** tolerance; the hit rate is the overlap, attributed back to specific riding days. The verdicts hold steady between 50 m and 100 m tolerance.

| Verdict | Overlap | Count |
|---|--:|--:|
| **duplicate** — already on the tour | ≥60% | 5 |
| **partial** — shares a stretch | 20–60% | 21 |
| **touches** — brushes it | 5–20% | 6 |
| **new ground** | <5% | **22** |

The genuinely new riding clusters in the **north** — N1-1 Wufenshan, N2 Fengguizui, N3 Pinglin tea route, N5 Maokong, N6 Thousand Island Lake, N8 Datunshan, N9 Wulai, N11 all score 0%, being Taipei-area day rides the huandao never reaches — plus the **islands** (S2 Orchid Island, S6 Green Island, S9 Penghu), E8 Taipingshan, S7 Wutai, S8 Dongshan Coffee Road, W2 Guanwu and X7/X8.

At the other end, **W7 Tataka is a 99.7% duplicate**: it is simply Day 6 (Sun Moon Lake → Heshe) plus Day 7 (Heshe → Tatajia) ridden out and back.

```bash
python3 scripts/acg_routes_to_csv.py       # build the route inventory
python3 scripts/acg_compare_to_ratc26.py   # measure overlap vs. the tour
python3 scripts/acg_routes_to_kml.py       # write the map layers
```

`acg_routes.csv` carries the published distance and climb alongside the same figures recomputed from each GPX. Two caveats that surfaced from the comparison: `X5_North_to_South (1).gpx` is a byte-identical duplicate download (skipped everywhere), and **11 routes have GPX tracks 11–36% longer than their published distance — all of them out-and-backs**, where the published number matches neither the one-way nor the round-trip leg. Those rows are flagged in `Notes`; check them against ACG before relying on the figures.

### Mapping the day rides

**🚴 [ACG day rides map](https://www.google.com/maps/d/edit?mid=1_0-qpTb0n75wfKk6DzTQh0GnwE4_Bso&usp=sharing)** — live.

This is a **second MyMaps** because the tour map already holds 8 layers and this set adds 6, over the 10-layer cap. It takes the five region KMLs from `kml_acg2taiwan/`, plus `00_RATC26_backdrop.kml`, which draws the whole huandao in gray underneath for reference. Lines are colored **by overlap verdict** rather than by region, so duplicates read at a glance; clicking any line shows its distance, climb, shape, overlap percentage and the tour days it shares. Tracks are simplified to ~12% of their points, which is ample for a planning map and keeps every layer near 100 KB.

## Highlights & themes

- **Roads above the clouds:** Wuling/Hehuanshan (3,275 m, Day 4) and Tataka (2,610 m, Day 7) — two of Asia's great paved climbs, back to back on the High Mountains line.
- **Coast & cliffs:** the Pacific east coast (Days 13–14), Taroko Gorge and the Qingshui Cliffs (Days 16–17), and the sculpted northeast shore (Days 18–20).
- **Indigenous Taiwan:** Atayal, Seediq, Thao, Bunun, Tsou, Rukai, Paiwan, and Amis lands along the way.
- **🏺 Ceramics thread** (for the potters among us): **Yingge** (ceramics capital, by the Day-1 start), **Shuili Snake Kiln** (historic dragon kiln near Sun Moon Lake), and **Sandimen** Paiwan pottery in the south — with the finish near Taipei looping back to Yingge. Hualien's craft is stone/jade rather than clay; the Taiwan Tail has none.

## Appendix — per-day detail

| Block | Day | Route | Dist | Climb | Elev range |
|:-----:|:---:|-------|-----:|------:|-----------|
| 01-04H | 1 | Sanxia → Baling | 51.6 | +1,373 | 31–695 |
| 01-04H | 2 | Baling → Nanshan | 68.2 | +2,183 | 329–1,237 |
| 01-04H | 3 | Nanshan → Lishan | 44.9 | +1,588 | 1,172–1,971 |
| 01-04H | 4 | Lishan → Renai | 69.8 | +1,924 | 1,145–**3,257** |
| 01-05W | 1 | Sanxia → Nanzhuang | 77.0 | +931 | 32–324 |
| 01-05W | 2A | Nanzhuang → Dongshi | 64.6 | +1,201 | 235–887 |
| 01-05W | 2B | Nanzhuang → Dongshi *(alt)* | 70.9 | +1,168 | 198–756 |
| 01-05W | 3 | Dongshi → Sun Moon Lake | 68.3 | +1,186 | 255–861 |
| 01-05W | 4 | Sun Moon Lake → Meishan | 78.6 | +478 | 53–804 |
| 01-05W | 5 | Meishan → Dapu | 68.6 | +1,314 | 88–915 |
| 05-07  | 5 | Renai → Sun Moon Lake | 54.9 | +1,199 | 463–1,146 |
| 05-07  | 6 | Sun Moon Lake → Heshe | 53.6 | +720 | 273–779 |
| 05-07  | 7 | Heshe → Tatajia | 42.0 | +2,131 | 780–**2,607** |
| 08-10  | 8 | Tatajia → Dapu | 96.5 | +1,103 | 247–2,614 |
| 08-10  | 9 | Dapu → Maolin | 96.9 | +960 | 42–391 |
| 08-10 | 10 | Maolin → Fangliao | 69.7 | +227 | 4–165 |
| 11-12 | 11 | Fangliao → Kenting | 74.8 | +366 | 4–116 |
| 11-12 | 12 | Kenting → Dawu | 74.7 | +964 | 1–461 |
| 13-14 | 13 | Dawu → Dulan | 77.7 | +499 | 1–112 |
| 13-14 | 14 | Dulan → Shitiping | 90.5 | +630 | 1–138 |
| 15-17 | 15A | Shitiping → Hualien | 66.5 | +587 | 4–218 |
| 15-17 | 15B | Shitiping → Hualien *(alt)* | 79.5 | +864 | -1–297 |
| 15-17 | 16 | Hualien → Taroko | 58.8 | +1,044 | 13–458 |
| 15-17 | 17 | Taroko → Dongshan | 88.6 | +1,525 | 6–381 |
| 18-20 | 18 | Dongshan → Jiufen | 80.7 | +979 | -1–526 |
| 18-20 | 19 | Jiufen → Jinshan | 43.0 | +319 | 1–306 |
| 18-20 | 19+20 | Jiufen → Dadaocheng *(alt combined)* | 101.3 | +667 | 0–306 |
| 18-20 | 20 | Jinshan → Dadaocheng | 59.5 | +357 | 0–60 |

*Block codes: **H** = High Mountains, **W** = Western Hills (the two alt openings). Distances in km, climb in m, elevations in m (GPS-derived, approximate).*

## Appendix — ACG day rides

The same shape of table for the 54 ACG day rides, with an **Overlap** column carrying the colors used on the map: 🔴 duplicate (≥60%) · 🟠 partial (20–60%) · 🟡 touches (5–20%) · 🟢 new ground (<5%).

| Region | ID | Ride | Dist | Climb | Elev range | Shape | Overlap |
|:------:|:--:|------|-----:|------:|-----------|:-----:|:-------:|
| N | N1-1 | Wufenshan | 61.8 | +1,090 | 10–731 | p2p | 🟢 0% |
| N | N1-2 | Wufenshan Buyanting loop | 54.2 | +1,326 | 35–730 | loop | 🟠 35% |
| N | N2 | Fengguizui loop | 50.1 | +740 | 0–627 | loop | 🟢 0% |
| N | N3 | Pinglin tea route | 57.5 | +1,476 | 95–631 | loop | 🟢 0% |
| N | N4 | Dongyanshan and Cihu statues | 109.1 | +1,252 | 0–887 | loop | 🟡 18% |
| N | N5-1 | Maokong 1- alternative route | 47.2 | +702 | 6–349 | loop | 🟢 0% |
| N | N5-2 | Maokong 2- classic loop | 50.1 | +715 | 0–350 | loop | 🟢 0% |
| N | N6 | Thousand Island Lake | 71.8 | +1,065 | 1–571 | loop | 🟢 0% |
| N | N7-1 | Lalashan† | 120.8 | +2,320 | 42–1,575 | o&b | 🟠 59% |
| N | N7-2 | Lalashan 2 daytrip - Baling to Yilan | 79.5 | +1,134 | 8–1,252 | p2p | 🟠 49% |
| N | N8 | Datunshan | 49.1 | +1,461 | 7–1,085 | p2p | 🟢 0% |
| N | N9 | Wulai and Fushan† | 75.9 | +1,071 | 0–442 | o&b | 🟢 0% |
| N | N10 | Buyanting | 56.0 | +933 | 2–528 | p2p | 🟠 41% |
| N | N11 | The pigeon | 26.2 | +439 | 6–397 | loop | 🟢 0% |
| W | W1 | Yulao lookout† | 91.3 | +3,347 | 29–1,512 | o&b | 🟡 6% |
| W | W2 | Guanwu forest recreation area† | 81.6 | +2,206 | 121–**2,108** | o&b | 🟢 1% |
| W | W3 | Fairy valley waterfall | 81.8 | +1,709 | 7–773 | p2p | 🟠 27% |
| W | W4 | Daxueshan† | 94.6 | +5,320 | 209–**2,306** | o&b | 🟡 8% |
| W | W5 | Sun Moon Lake | 30.2 | +608 | 641–862 | loop | 🟠 30% |
| W | W6 | Puli-Wuling† | 94.8 | +2,931 | 445–**3,285** | o&b | 🟠 59% |
| W | W7 | Tataka† | 109.5 | +2,534 | 270–**2,617** | o&b | 🔴 100% |
| W | W8 | Meishan 36 bends | 110.2 | +2,324 | 31–1,128 | loop | 🟡 15% |
| W | W9 | Alishan | 78.7 | +2,576 | 32–**2,213** | p2p | 🟠 54% |
| W | W10 | Dapu lake | 121.0 | +2,077 | 68–923 | loop | 🟠 33% |
| E | E1 | Rift Valley | 183.6 | +1,800 | 2–455 | p2p | 🟢 4% |
| E | E2 | Yuanshan Valley† | 48.9 | +827 | 2–586 | o&b | 🟢 0% |
| E | E3 | Ruishui-Changbin loop | 101.3 | +1,406 | 6–445 | loop | 🟠 29% |
| E | E4 | Hualien-Guanfu loop | 132.6 | +1,362 | 4–309 | loop | 🟠 52% |
| E | E5 | Yilan-Ahuoa | 88.6 | +1,204 | 0–387 | p2p | 🟠 57% |
| E | E6 | Yilan-Lishan | 111.2 | +2,873 | 8–**2,006** | p2p | 🔴 67% |
| E | E7 | Taroko-Wuling | 125.0 | +5,399 | 29–**3,267** | p2p | 🟠 54% |
| E | E8 | Taipingshan† | 119.2 | +2,703 | 9–**2,126** | o&b | 🟢 3% |
| E | E9 | Old Caoling Tunnel | 93.0 | +462 | -1–224 | loop | 🟠 59% |
| E | E10 | Yilan Valley | 124.6 | +1,812 | 3–1,233 | loop | 🟠 33% |
| S | S1-1 | Southern Crossroad West | 113.1 | +1,345 | 22–904 | o&b | 🟡 11% |
| S | S1-2 | Southern Crossroad East† | 89.8 | +2,288 | 270–**2,309** | o&b | 🟢 0% |
| S | S2 | Orchid Island loop | 34.9 | +281 | 6–70 | loop | 🟢 0% |
| S | S3 | Pingtung County Road 185 | 83.8 | +735 | 6–291 | p2p | 🔴 66% |
| S | S4 | kenting loop | 108.7 | +1,062 | 6–298 | loop | 🔴 73% |
| S | S5 | Road 23 Fuli to Dulan | 59.0 | +786 | 15–642 | p2p | 🟠 24% |
| S | S6 | Green Island | 18.6 | +229 | 5–126 | loop | 🟢 0% |
| S | S7 | Wutai Mountain Village† | 75.0 | +1,400 | 19–1,054 | o&b | 🟢 2% |
| S | S8 | Dongshan Coffee Road | 63.6 | +865 | 20–686 | p2p | 🟢 0% |
| S | S9 | Penghu loop | 113.6 | +681 | -4–61 | loop | 🟢 0% |
| S | S10 | Pingtung to Taitung Road 9 | 158.6 | +927 | 6–461 | p2p | 🟠 55% |
| X | X1 | Buddhas Hand | 133.5 | +3,140 | 0–851 | loop | 🟡 7% |
| X | X2 | Coast to Coast | 169.3 | +2,325 | 0–1,234 | p2p | 🟠 47% |
| X | X3 | Little Taiwan | 251.9 | +2,430 | 0–769 | loop | 🟠 25% |
| X | X4 | East Coast Highlights | 148.9 | +1,224 | 4–231 | p2p | 🔴 91% |
| X | X5 | North to South | 696.0 | +9,612 | 0–**2,593** | p2p | 🟠 59% |
| X | X6 | Spring Cherry Blossoms | 70.3 | +1,112 | 2–839 | loop | 🟢 3% |
| X | X7 | Summer falls | 75.1 | +676 | 10–300 | o&b | 🟢 0% |
| X | X8 | Fall persommon | 32.6 | +431 | 27–301 | loop | 🟢 0% |
| X | X9 | winter Aowanda forest | 83.9 | +1,910 | 441–1,249 | loop | 🟠 46% |

*Dist/Climb are **as published by ACG**; Elev range and Shape are GPS-derived from the GPX (`loop` / `o&b` out-and-back / `p2p` point-to-point). High points ≥2,000 m are bolded. **†** marks the 11 rides whose GPX track runs 11–36% longer than the published distance — all out-and-backs, where the published figure matches neither the one-way nor the round-trip leg; see the `Notes` column of `acg_routes.csv`.*

Regenerate the numbers, then this table, with:
```bash
python3 scripts/acg_routes_to_csv.py && python3 scripts/acg_compare_to_ratc26.py
python3 scripts/acg_appendix_table.py     # prints the table above; paste it back
```
