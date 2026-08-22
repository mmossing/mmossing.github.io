#!/usr/bin/env python3
"""Measure how much each ACG day-ride retreads the planned RATC26 huandao route.

For every ACG route the track is resampled to even 50 m spacing and each sample
is asked whether any RATC26 track point sits within TOL metres. The share of
samples that hit is the overlap; the RATC26 days those hits land on are reported
so a duplicate can be traced to a specific riding day.
"""
import csv
import glob
import os
import re
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gpxlib import PointIndex, cumulative, read_track, resample  # noqa: E402

ACG = "/Users/mike/Repos/Taiwan/gpx_files_acg2taiwan"
RATC = "/Users/mike/Repos/Taiwan/gpx_files_RATC26"
OUT = "/Users/mike/Repos/Taiwan/gpx_files_acg2taiwan/acg_vs_ratc26_overlap.csv"

SKIP = {"East Rift Valley alt route", "Huandao 2026"}
TOL = 100.0     # metres: same road if within this of a planned track point
STEP = 50.0     # metres between resampled samples


def ratc_label(block, gpx_path):
    """'05-07_Nantou / Day 6' from the block folder and Komoot filename."""
    stem = os.path.basename(gpx_path)[:-4]
    m = re.search(r"Day\s*([0-9]+[A-Z]?(?:\+[0-9]+)?)", stem, flags=re.IGNORECASE)
    return f"{block} / Day {m.group(1)}" if m else f"{block} / {stem}"


def build_index():
    idx = PointIndex(TOL)
    n_files = 0
    for block in sorted(os.listdir(RATC)):
        if block in SKIP or not os.path.isdir(os.path.join(RATC, block)):
            continue
        for gpx in sorted(glob.glob(os.path.join(RATC, block, "*.gpx"))):
            pts = read_track(gpx)
            if not pts:
                continue
            # Resample so sparse and dense exports index at the same resolution.
            idx.add(resample(pts, TOL / 2), ratc_label(block, gpx))
            n_files += 1
    return idx, n_files


def main():
    global TOL, OUT
    if len(sys.argv) > 1:  # e.g. `acg_compare_to_ratc26.py 50` to test sensitivity
        TOL = float(sys.argv[1])
        OUT = OUT.replace(".csv", f"_tol{TOL:.0f}.csv")

    idx, n_files = build_index()
    print(f"Indexed {n_files} RATC26 day-routes at {TOL:.0f} m tolerance\n")

    rows = []
    for gpx in sorted(glob.glob(os.path.join(ACG, "*.gpx"))):
        stem = os.path.basename(gpx)[:-4]
        if stem.endswith(")"):  # duplicate download
            continue
        m = re.match(r"^([NWESX]\d+)(?:_(\d+))?_(.*)$", stem)
        rid = m.group(1) + (f"-{m.group(2)}" if m.group(2) else "")
        name = m.group(3).replace("_", " ").strip()

        pts = resample(read_track(gpx), STEP)
        hits = [idx.nearest_label(lat, lon) for lat, lon in pts]
        matched = [h for h in hits if h]
        pct = 100.0 * len(matched) / len(pts)

        tally = Counter(matched)
        # Only name days that account for a real stretch, not incidental crossings.
        top = [f"{day} ({100.0 * c / len(pts):.0f}%)"
               for day, c in tally.most_common() if c / len(pts) >= 0.03]

        rows.append({
            "Route ID": rid,
            "Name": name,
            "Region": rid[0],
            "Length_km": round(cumulative(pts)[-1] / 1000, 1),
            "Overlap_pct": round(pct, 1),
            "Overlap_km": round(pct / 100 * cumulative(pts)[-1] / 1000, 1),
            "Verdict": ("duplicate" if pct >= 60 else
                        "partial" if pct >= 20 else
                        "touches" if pct >= 5 else "new ground"),
            "Overlapping_RATC26_days": "; ".join(top[:4]),
        })

    rows.sort(key=lambda r: -r["Overlap_pct"])
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    for r in rows:
        print(f"{r['Route ID']:6}{r['Name'][:34]:36}{r['Overlap_pct']:5.0f}%  "
              f"{r['Verdict']:11}{r['Overlapping_RATC26_days'][:60]}")
    print(f"\n-> {OUT}")


if __name__ == "__main__":
    main()
