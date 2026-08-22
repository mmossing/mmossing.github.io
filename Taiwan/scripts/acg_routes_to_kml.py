#!/usr/bin/env python3
"""Write downsampled KML layers for the ACG day-rides, for a Google MyMaps import.

One KML per region (= one MyMaps layer) plus a gray backdrop layer holding the
whole planned RATC26 huandao route, so the new rides can be eyeballed against
the tour. Lines are colored by how much they retread the tour, using the verdicts
from acg_compare_to_ratc26.py.

Tracks are simplified with Ramer-Douglas-Peucker (~25 m) - plenty of fidelity for
a planning map, and it keeps the files well inside MyMaps' 5 MB per-layer limit.
"""
import csv
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gpxlib import rdp, read_track  # noqa: E402

ACG = "/Users/mike/Repos/Taiwan/gpx_files_acg2taiwan"
RATC = "/Users/mike/Repos/Taiwan/gpx_files_RATC26"
OUT = "/Users/mike/Repos/Taiwan/kml_acg2taiwan"

SKIP = {"East Rift Valley alt route", "Huandao 2026"}
EPSILON = 25.0  # metres of RDP simplification

REGIONS = {"N": "North", "W": "West", "E": "East", "S": "South", "X": "Cross-island"}

# KML colors are aabbggrr. Verdict drives the color so duplicates jump out.
VERDICT_STYLE = {
    "duplicate":  ("ff2020e0", "already on the huandao route"),
    "partial":    ("ff00a5ff", "shares a stretch with the huandao route"),
    "touches":    ("ff20d7ff", "brushes the huandao route"),
    "new ground": ("ff32cd32", "all new roads"),
}
BACKDROP_COLOR = "ff909090"


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def linestring(coords):
    return " ".join(f"{lon:.5f},{lat:.5f},0" for lat, lon in coords)


def document(name, styles, placemarks):
    style_xml = "\n".join(
        f"""    <Style id="{sid}">
      <LineStyle><color>{color}</color><width>{width}</width></LineStyle>
    </Style>""" for sid, color, width in styles)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2">
  <Document>
    <name>{esc(name)}</name>
{style_xml}
{chr(10).join(placemarks)}
  </Document>
</kml>
"""


def placemark(name, description, style_id, coords):
    return f"""    <Placemark>
      <name>{esc(name)}</name>
      <description>{esc(description)}</description>
      <styleUrl>#{style_id}</styleUrl>
      <LineString>
        <tessellate>1</tessellate>
        <coordinates>{linestring(coords)}</coordinates>
      </LineString>
    </Placemark>"""


def load_csv(path, key):
    if not os.path.exists(path):
        print(f"  WARNING: {os.path.basename(path)} missing - run its script first")
        return {}
    with open(path, encoding="utf-8") as fh:
        return {r[key]: r for r in csv.DictReader(fh)}


def build_backdrop():
    """All RATC26 day-routes merged into one gray reference layer."""
    placemarks = []
    for block in sorted(os.listdir(RATC)):
        if block in SKIP or not os.path.isdir(os.path.join(RATC, block)):
            continue
        for gpx in sorted(glob.glob(os.path.join(RATC, block, "*.gpx"))):
            pts = read_track(gpx)
            if not pts:
                continue
            stem = os.path.basename(gpx)[:-4]
            m = re.search(r"Day\s*([0-9]+[A-Z]?(?:\+[0-9]+)?)", stem, flags=re.IGNORECASE)
            label = f"Day {m.group(1)}" if m else stem
            placemarks.append(placemark(f"{label} - {block}", block, "backdrop",
                                        rdp(pts, EPSILON)))
    return document("RATC26 huandao (backdrop)",
                    [("backdrop", BACKDROP_COLOR, 3)], placemarks)


def main():
    os.makedirs(OUT, exist_ok=True)
    routes = load_csv(os.path.join(ACG, "acg_routes.csv"), "Route ID")
    overlap = load_csv(os.path.join(ACG, "acg_vs_ratc26_overlap.csv"), "Route ID")

    by_region = {k: [] for k in REGIONS}
    kept = total = 0
    for gpx in sorted(glob.glob(os.path.join(ACG, "*.gpx"))):
        stem = os.path.basename(gpx)[:-4]
        if stem.endswith(")"):  # duplicate download
            continue
        m = re.match(r"^([NWESX]\d+)(?:_(\d+))?_", stem)
        rid = m.group(1) + (f"-{m.group(2)}" if m.group(2) else "")

        r = routes.get(rid, {})
        o = overlap.get(rid, {})
        verdict = o.get("Verdict", "new ground")

        pts = read_track(gpx)
        simple = rdp(pts, EPSILON)
        total += len(pts)
        kept += len(simple)

        name = f"{rid} {r.get('Name', stem)}"
        desc = (f"{r.get('Distance_km', '?')} km / {r.get('Elevation_gain_m', '?')} m gain"
                f" ({r.get('Shape', '?')})\n"
                f"Overlap with huandao route: {o.get('Overlap_pct', '?')}%"
                f" - {verdict}")
        if o.get("Overlapping_RATC26_days"):
            desc += f"\nShares: {o['Overlapping_RATC26_days']}"
        if r.get("Notes"):
            desc += f"\nNote: {r['Notes']}"

        by_region[rid[0]].append(placemark(name, desc, verdict.replace(" ", "-"), simple))

    styles = [(v.replace(" ", "-"), c, 4) for v, (c, _) in VERDICT_STYLE.items()]
    for prefix, region in REGIONS.items():
        path = os.path.join(OUT, f"{prefix}_{region.replace('-', '_')}.kml")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(document(f"ACG {region}", styles, by_region[prefix]))
        print(f"  {len(by_region[prefix]):2d} routes -> {path}"
              f"  ({os.path.getsize(path) / 1024:.0f} KB)")

    path = os.path.join(OUT, "00_RATC26_backdrop.kml")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(build_backdrop())
    print(f"     backdrop -> {path}  ({os.path.getsize(path) / 1024:.0f} KB)")
    print(f"\nSimplified {total} -> {kept} points ({100 * kept / total:.0f}% kept)")


if __name__ == "__main__":
    main()
