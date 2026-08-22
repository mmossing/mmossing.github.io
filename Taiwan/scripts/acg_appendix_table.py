#!/usr/bin/env python3
"""Emit the README's 'Appendix - ACG day rides' markdown table from the CSVs.

Reads acg_routes.csv + acg_vs_ratc26_overlap.csv and prints the table to stdout.
Run after regenerating either CSV and paste the result over the table in
README.md, so the appendix can't drift from the data.
"""
import csv
import os

ACG = "/Users/mike/Repos/Taiwan/gpx_files_acg2taiwan"

# Badges mirror the line colors used in kml_acg2taiwan/.
BADGE = {"duplicate": "🔴", "partial": "🟠", "touches": "🟡", "new ground": "🟢"}
SHAPE = {"loop": "loop", "out-and-back": "o&b", "point-to-point": "p2p"}
BOLD_ABOVE = 2000  # metres: bold the high point, as the per-day table does


def load(name, key="Route ID"):
    with open(os.path.join(ACG, name), encoding="utf-8") as fh:
        return {r[key]: r for r in csv.DictReader(fh)}


def main():
    routes = load("acg_routes.csv")
    overlap = load("acg_vs_ratc26_overlap.csv")

    print("| Region | ID | Ride | Dist | Climb | Elev range | Shape | Overlap |")
    print("|:------:|:--:|------|-----:|------:|-----------|:-----:|:-------:|")
    for rid, r in routes.items():
        o = overlap.get(rid, {})
        dagger = "†" if "x the published" in r["Notes"] else ""
        lo, hi = int(r["Elev_min_m"]), int(r["Elev_max_m"])
        hi_s = f"**{hi:,}**" if hi >= BOLD_ABOVE else f"{hi:,}"
        region = "X" if r["Region"] == "Cross-island" else r["Region"][0]
        print(f"| {region} | {rid} | {r['Name']}{dagger} "
              f"| {float(r['Distance_km']):.1f} "
              f"| +{int(float(r['Elevation_gain_m'])):,} "
              f"| {lo:,}–{hi_s} "
              f"| {SHAPE[r['Shape']]} "
              f"| {BADGE[o['Verdict']]} {float(o['Overlap_pct']):.0f}% |")


if __name__ == "__main__":
    main()
