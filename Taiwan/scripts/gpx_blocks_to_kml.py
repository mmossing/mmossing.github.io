#!/usr/bin/env python3
"""Generate one KML per riding block from the GPX files in gpx_files_RATC26/.

Each block folder -> one <block>.kml with a colored LineString Placemark per
day-route, ready to import as a single toggle-able layer in Google MyMaps.
"""
import os
import re
import glob
import xml.etree.ElementTree as ET

BASE = "/Users/mike/Repos/Taiwan/gpx_files_RATC26"
OUT = "/Users/mike/Repos/Taiwan/kml_blocks_RATC26"
GPX_NS = {"g": "http://www.topografix.com/GPX/1/1"}

# Skip these folders (not normalized blocks).
SKIP = {"East Rift Valley alt route", "Huandao 2026"}

# One distinct line color per block. KML color is aabbggrr (alpha,B,G,R).
BLOCK_COLORS = {
    "01-04_Spine_High_Mountains": "ff1400ff",   # red
    "01-05_Spine_Western_Hills":  "ff00a5ff",   # orange
    "05-07_Nantou":               "ff00d7ff",   # amber/yellow
    "08-10_South_West":           "ff32cd32",   # green
    "11-12_Taiwan_Tail":          "ff7fff00",   # spring green/teal
    "13-14_South_East":           "ffff9314",   # blue
    "15-17_Hualien_and_Taroko":   "ffff0000",   # deep blue
    "18-20_North_East":           "ffdd00cc",   # purple/magenta
}
DEFAULT_COLOR = "ff787878"


def clean_route_name(raw: str) -> str:
    """'Day5 Second Edition Renai to Sun Moon Lake' -> 'Day 5: Renai to Sun Moon Lake'."""
    s = raw.strip()
    s = re.sub(r"\bWH\b", "", s)
    s = re.sub(r"\bSeconds?\s+Edition\b", "", s, flags=re.IGNORECASE)
    s = re.sub(r"\s+", " ", s).strip()
    # Insert space + colon after the Day token: Day5 / Day15A / Day19+20
    m = re.match(r"^Day\s*([0-9A-Z+]+)\s*(.*)$", s, flags=re.IGNORECASE)
    if m:
        s = f"Day {m.group(1)}: {m.group(2).strip()}"
    return s


def track_coords(gpx_path: str):
    """Return list of (lon, lat) tuples for the first trk/rte in the file."""
    tree = ET.parse(gpx_path)
    root = tree.getroot()
    pts = root.findall(".//g:trkpt", GPX_NS) or root.findall(".//g:rtept", GPX_NS)
    return [(p.get("lon"), p.get("lat")) for p in pts]


def sort_key(fname: str):
    """Order Day1, Day2A, Day2B, Day15A ... naturally."""
    m = re.search(r"Day\s*([0-9]+)([A-Z]?)", fname, flags=re.IGNORECASE)
    if m:
        return (int(m.group(1)), m.group(2))
    return (999, fname)


def esc(t: str) -> str:
    return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def build_block_kml(block: str) -> str:
    color = BLOCK_COLORS.get(block, DEFAULT_COLOR)
    folder = os.path.join(BASE, block)
    gpx_files = sorted(glob.glob(os.path.join(folder, "*.gpx")),
                       key=lambda p: sort_key(os.path.basename(p)))

    placemarks = []
    for gpx in gpx_files:
        raw = os.path.splitext(os.path.basename(gpx))[0]
        name = clean_route_name(raw)
        coords = track_coords(gpx)
        if not coords:
            print(f"  WARNING: no track points in {gpx}")
            continue
        coord_str = " ".join(f"{lon},{lat},0" for lon, lat in coords)
        placemarks.append(f"""    <Placemark>
      <name>{esc(name)}</name>
      <styleUrl>#line</styleUrl>
      <LineString>
        <tessellate>1</tessellate>
        <coordinates>{coord_str}</coordinates>
      </LineString>
    </Placemark>""")
        print(f"  {name}  ({len(coords)} pts)")

    doc = f"""<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2">
  <Document>
    <name>{esc(block)}</name>
    <Style id="line">
      <LineStyle>
        <color>{color}</color>
        <width>4</width>
      </LineStyle>
    </Style>
{chr(10).join(placemarks)}
  </Document>
</kml>
"""
    return doc


def main():
    os.makedirs(OUT, exist_ok=True)
    blocks = sorted(d for d in os.listdir(BASE)
                    if os.path.isdir(os.path.join(BASE, d)) and d not in SKIP)
    for block in blocks:
        print(f"\n== {block} ==")
        kml = build_block_kml(block)
        out_path = os.path.join(OUT, f"{block}.kml")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(kml)
        print(f"  -> {out_path}")


if __name__ == "__main__":
    main()
