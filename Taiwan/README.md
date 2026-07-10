# 環島 Huandao 2026 — RATC Second Edition Cycle Tour

Planning workspace for a **circumnavigation of Taiwan (環島 "Huandao")** by bicycle, based on the **Ride Around Taiwan Cycle (RATC) Second Edition** routes. Trip window: **mid-October to mid-November 2026** (~20 riding days).

**🗺️ [Interactive map — Huandao: Roads Above the Clouds](https://www.google.com/maps/d/edit?mid=1JSPVBOiAm0qC_MSIRZneaWfv_1RBOpk)** (all 8 blocks as toggle-able layers)

---

## The route at a glance

The island is split into **8 riding blocks**. The opening has **two alternative variants** — a high-mountain line over Hehuanshan (the 3,275 m Wuling pass) or a lower **Western Hills** line through the Hakka foothills — that **converge at Dapu**, after which the route is common all the way around.

| Block | Days | Route | Dist | Climb | High point |
|-------|:----:|-------|-----:|------:|-----------|
| **01-04 Spine: High Mountains** ⛰️ | 1–4 | Sanxia → Baling → Nanshan → Lishan → Renai | 235 km | 7,070 m | **3,257 m** (Wuling) |
| **01-05 Spine: Western Hills** 🌾 *(alt)* | 1–5 | Sanxia → Nanzhuang → Dongshi → Sun Moon Lake → Meishan → Dapu | 357 km | 5,110 m | 915 m |
| **05-07 Nantou** | 5–7 | Renai → Sun Moon Lake → Heshe → Tatajia | 151 km | 4,050 m | **2,607 m** (Tataka) |
| **08-10 South West** | 8–10 | Tatajia → Dapu → Maolin → Fangliao | 263 km | 2,290 m | 2,614 m |
| **11-12 Taiwan Tail** | 11–12 | Fangliao → Kenting → Dawu | 150 km | 1,330 m | 461 m |
| **13-14 South East** | 13–14 | Dawu → Dulan → Shitiping | 168 km | 1,130 m | 138 m |
| **15-17 Hualien & Taroko** | 15–17 | Shitiping → Hualien → Taroko → Dongshan | 214 km | 3,156 m | 458 m |
| **18-20 North East** 🏁 | 18–20 | Dongshan → Jiufen → Jinshan → Dadaocheng | 183 km | 1,655 m | 526 m |

*Distances/elevations are GPS-derived from the RATC GPX tracks and are approximate. Block sums use the Day 2A / Day 15A / Day 19-split variants where alternates exist. The 01-04 high point reads 3,257 m by GPS; the Wuling pass (武嶺) is officially **3,275 m** — the highest paved road in East Asia.*

### Full-tour totals (two ways around)

| Variant | Riding days | Distance | Climbing |
|---------|:-----------:|---------:|---------:|
| **Via High Mountains** (01-04 → 05-07 → 08-10 → …) | 20 | ~1,363 km | ~20,680 m |
| **Via Western Hills** (01-05 → 08-10 Days 9–10 → …) | 17 | ~1,239 km | ~13,570 m |

The Western Hills variant reaches Dapu in 5 days (vs. 8 via the High Mountains), skipping Day 8 (Tatajia → Dapu); both share Days 9–20.

---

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
└── scripts/
    └── gpx_blocks_to_kml.py         ← regenerates the block KMLs from the GPX
```

Each block ships three artifacts:
- **`<block>.kml`** — the day-routes as colored lines; import as one toggle-able Google MyMaps layer.
- **`<block>_poi.md`** — full guide: route table, per-day highlights, route notes, regional/cultural context, and a ceramics note.
- **`<block>_attractions.csv`** — `Name, Location, Day, Category, Description` for direct MyMaps import (108 POIs total across the tour).

---

## Using the maps (Google MyMaps)

Google MyMaps collapses any single imported KML into **one layer**, so the tour is built as **one KML per block → one layer per block** (8 layers, under MyMaps' 10-layer cap):

1. Create/open the map, add a layer, **Import** a block's `.kml`. Repeat per block, one layer each.
2. Set each layer's line **color** in the MyMaps UI (KML styles are often ignored on import).
3. To drop attraction pins, add another layer and **Import** the block's `_attractions.csv`; set **Position = Location**, **Title = Name**. The `Day`/`Category` columns are available for styling markers.

Regenerate the KMLs anytime after editing the GPX:
```bash
python3 scripts/gpx_blocks_to_kml.py
```

---

## Highlights & themes

- **Roads above the clouds:** Wuling/Hehuanshan (3,275 m, Day 4) and Tataka (2,610 m, Day 7) — two of Asia's great paved climbs, back to back on the High Mountains line.
- **Coast & cliffs:** the Pacific east coast (Days 13–14), Taroko Gorge and the Qingshui Cliffs (Days 16–17), and the sculpted northeast shore (Days 18–20).
- **Indigenous Taiwan:** Atayal, Seediq, Thao, Bunun, Tsou, Rukai, Paiwan, and Amis lands along the way.
- **🏺 Ceramics thread** (for the potters among us): **Yingge** (ceramics capital, by the Day-1 start), **Shuili Snake Kiln** (historic dragon kiln near Sun Moon Lake), and **Sandimen** Paiwan pottery in the south — with the finish near Taipei looping back to Yingge. Hualien's craft is stone/jade rather than clay; the Taiwan Tail has none.

---

## Appendix — per-day detail

| Day | Route | Dist | Climb | Elev range |
|:---:|-------|-----:|------:|-----------|
| **01-04 High Mountains** | | | | |
| 1 | Sanxia → Baling | 51.6 | +1,373 | 31–695 |
| 2 | Baling → Nanshan | 68.2 | +2,183 | 329–1,237 |
| 3 | Nanshan → Lishan | 44.9 | +1,588 | 1,172–1,971 |
| 4 | Lishan → Renai | 69.8 | +1,924 | 1,145–**3,257** |
| **01-05 Western Hills** | | | | |
| 1 | Sanxia → Nanzhuang | 77.0 | +931 | 32–324 |
| 2A | Nanzhuang → Dongshi | 64.6 | +1,201 | 235–887 |
| 2B | Nanzhuang → Dongshi *(alt)* | 70.9 | +1,168 | 198–756 |
| 3 | Dongshi → Sun Moon Lake | 68.3 | +1,186 | 255–861 |
| 4 | Sun Moon Lake → Meishan | 78.6 | +478 | 53–804 |
| 5 | Meishan → Dapu | 68.6 | +1,314 | 88–915 |
| **05-07 Nantou** | | | | |
| 5 | Renai → Sun Moon Lake | 54.9 | +1,199 | 463–1,146 |
| 6 | Sun Moon Lake → Heshe | 53.6 | +720 | 273–779 |
| 7 | Heshe → Tatajia | 42.0 | +2,131 | 780–**2,607** |
| **08-10 South West** | | | | |
| 8 | Tatajia → Dapu | 96.5 | +1,103 | 247–2,614 |
| 9 | Dapu → Maolin | 96.9 | +960 | 42–391 |
| 10 | Maolin → Fangliao | 69.7 | +227 | 4–165 |
| **11-12 Taiwan Tail** | | | | |
| 11 | Fangliao → Kenting | 74.8 | +366 | 4–116 |
| 12 | Kenting → Dawu | 74.7 | +964 | 1–461 |
| **13-14 South East** | | | | |
| 13 | Dawu → Dulan | 77.7 | +499 | 1–112 |
| 14 | Dulan → Shitiping | 90.5 | +630 | 1–138 |
| **15-17 Hualien & Taroko** | | | | |
| 15A | Shitiping → Hualien | 66.5 | +587 | 4–218 |
| 15B | Shitiping → Hualien *(alt)* | 79.5 | +864 | -1–297 |
| 16 | Hualien → Taroko | 58.8 | +1,044 | 13–458 |
| 17 | Taroko → Dongshan | 88.6 | +1,525 | 6–381 |
| **18-20 North East** | | | | |
| 18 | Dongshan → Jiufen | 80.7 | +979 | -1–526 |
| 19 | Jiufen → Jinshan | 43.0 | +319 | 1–306 |
| 19+20 | Jiufen → Dadaocheng *(alt combined)* | 101.3 | +667 | 0–306 |
| 20 | Jinshan → Dadaocheng | 59.5 | +357 | 0–60 |

*Distances in km, climb in m, elevations in m (GPS-derived, approximate).*
