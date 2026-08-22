#!/usr/bin/env python3
"""Parse gpx_files_acg2taiwan/routes_name_dist_gain.txt into a proper CSV.

Each route (including alternates N1-1/N1-2 etc.) becomes one row. The published
distance/gain from the text file are kept as-is, and the same figures are
recomputed from the matching GPX track as a cross-check.
"""
import csv
import glob
import math
import os
import re
import xml.etree.ElementTree as ET

BASE = "/Users/mike/Repos/Taiwan/gpx_files_acg2taiwan"
TXT = os.path.join(BASE, "routes_name_dist_gain.txt")
OUT = os.path.join(BASE, "acg_routes.csv")
GPX_NS = {"g": "http://www.topografix.com/GPX/1/1"}

REGIONS = {"N": "North", "W": "West", "E": "East", "S": "South", "X": "Cross-island"}

# Elevation noise floor: ignore deltas under this (metres) when summing climb.
ELE_THRESHOLD = 3.0


def parse_txt(path):
    """Yield dicts of {id, name, dist_km, gain_m, note} from the blocky text file."""
    with open(path, encoding="utf-8") as fh:
        text = fh.read()

    # Footnotes live at the bottom, after the last route block.
    body, _, footnotes = text.partition("** S8")
    footnote_txt = ("S8 " + footnotes).strip() if footnotes else ""

    id_re = re.compile(r"^([NWESX])(\d+)(?:[-_](\d+))?\s*(\*+)?\s*(?:[-–]\s*(.*))?$")
    lines = [ln.strip() for ln in body.splitlines()]
    routes, i = [], 0
    while i < len(lines):
        ln = lines[i]
        m = id_re.match(ln)
        if not m:
            i += 1
            continue
        prefix, num, alt, stars, inline_name = m.groups()
        rid = f"{prefix}{num}" + (f"-{alt}" if alt else "")

        # Name is the next non-empty line, unless it was inline on the ID line
        # (X6's block is written as "X6 - Spring Cherry Blossoms").
        j = i + 1
        if inline_name:
            name = inline_name.strip()
        else:
            while j < len(lines) and not lines[j]:
                j += 1
            name = lines[j] if j < len(lines) else ""
            j += 1
        # Names in the X block repeat the ID: "X1 - Buddhas Hand".
        name = re.sub(r"^[NWESX]\d+(?:[-_]\d+)?\s*[-–]\s*", "", name).strip()

        dist = gain = None
        note = []
        if stars:
            note.append("see footnote")
        # Scan forward for the "NNkm" and "NNm" figures of this block.
        while j < len(lines) and not id_re.match(lines[j]):
            d = re.match(r"^([\d.]+)\s*km\s*(\?*)$", lines[j])
            e = re.match(r"^([\d.]+)\s*m\s*(\?*)$", lines[j])
            if d and dist is None:
                dist = float(d.group(1))
            elif e and gain is None:
                gain = float(e.group(1))
                if e.group(2):
                    note.append("published gain flagged '??' in source")
            j += 1

        routes.append({"id": rid, "name": name, "dist_km": dist, "gain_m": gain,
                       "note": "; ".join(note)})
        i = j
    return routes, footnote_txt


def gpx_index():
    """Map route id (N1-1, W4, X6...) -> gpx path, from the filename prefix."""
    idx = {}
    for p in glob.glob(os.path.join(BASE, "*.gpx")):
        stem = os.path.basename(p)[:-4]
        if stem.endswith(")"):  # duplicate download, e.g. "X5_... (1).gpx"
            continue
        m = re.match(r"^([NWESX]\d+)(?:_(\d+))?_", stem)
        if not m:
            print(f"  WARNING: unmatched gpx filename {stem}")
            continue
        rid = m.group(1) + (f"-{m.group(2)}" if m.group(2) else "")
        idx[rid] = p
    return idx


def haversine(lat1, lon1, lat2, lon2):
    r = 6371008.8
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = p2 - p1
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def track_shape(pts, cum):
    """'loop' | 'out-and-back' | 'point-to-point', from retrace fraction + closure.

    A point counts as retraced if another point >2 km away *along* the track sits
    within 25 m of it; out-and-backs retrace nearly everything.
    """
    grid = {}
    for i, (la, lo) in enumerate(pts):
        grid.setdefault((round(la * 3000), round(lo * 3000)), []).append(i)
    neigh = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    retraced = 0
    for i, (la, lo) in enumerate(pts):
        ka, kb = round(la * 3000), round(lo * 3000)
        if any(abs(cum[j] - cum[i]) > 2000 and haversine(la, lo, *pts[j]) < 25
               for da, db in neigh for j in grid.get((ka + da, kb + db), ())):
            retraced += 1
    frac = retraced / len(pts)
    closure = haversine(*pts[0], *pts[-1])
    if frac > 0.5:
        return "out-and-back"
    return "loop" if closure < 2000 else "point-to-point"


def track_stats(path):
    """(n_points, distance_km, climb_m, shape, ele_min, ele_max) for the track."""
    root = ET.parse(path).getroot()
    nodes = root.findall(".//g:trkpt", GPX_NS) or root.findall(".//g:rtept", GPX_NS)
    pts, eles = [], []
    for p in nodes:
        pts.append((float(p.get("lat")), float(p.get("lon"))))
        ele = p.find("g:ele", GPX_NS)
        if ele is not None and ele.text:
            eles.append(float(ele.text))

    cum = [0.0]
    for a, b in zip(pts, pts[1:]):
        cum.append(cum[-1] + haversine(*a, *b))

    climb, ref = 0.0, (eles[0] if eles else None)
    for e in eles:
        if e - ref >= ELE_THRESHOLD:
            climb += e - ref
            ref = e
        elif e < ref:
            ref = e
    return (len(pts), cum[-1] / 1000.0, climb, track_shape(pts, cum),
            min(eles) if eles else None, max(eles) if eles else None)


def main():
    routes, footnote = parse_txt(TXT)
    gpx = gpx_index()

    rows = []
    for r in routes:
        path = gpx.get(r["id"])
        n = d = c = shape = lo = hi = None
        if path:
            n, d, c, shape, lo, hi = track_stats(path)
        else:
            print(f"  WARNING: no gpx for {r['id']} {r['name']}")
        note = [r["note"]]
        if r["id"] == "S8" and footnote:
            note.append(footnote)
        if d and abs(d - r["dist_km"]) / r["dist_km"] > 0.10:
            note.append(f"GPX track is {d / r['dist_km']:.2f}x the published distance "
                        f"({shape}) - check which leg the published figure covers")
        rows.append({
            "Route ID": r["id"],
            "Name": r["name"],
            "Region": REGIONS[r["id"][0]],
            "Distance_km": r["dist_km"],
            "Elevation_gain_m": r["gain_m"],
            "Shape": shape or "",
            "GPX_file": os.path.basename(path) if path else "",
            "GPX_points": n,
            "GPX_distance_km": round(d, 1) if d else "",
            "GPX_gain_m": round(c) if c else "",
            "Elev_min_m": round(lo) if lo is not None else "",
            "Elev_max_m": round(hi) if hi is not None else "",
            "Notes": "; ".join(x for x in note if x),
        })

    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"\nWrote {len(rows)} routes -> {OUT}")

    unused = set(gpx) - {r["id"] for r in routes}
    if unused:
        print(f"  GPX with no text entry: {sorted(unused)}")


if __name__ == "__main__":
    main()
