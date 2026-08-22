"""Shared GPX helpers for the Taiwan route scripts."""
import math
import xml.etree.ElementTree as ET

GPX_NS = {"g": "http://www.topografix.com/GPX/1/1"}


def haversine(lat1, lon1, lat2, lon2):
    """Great-circle distance in metres."""
    r = 6371008.8
    p1, p2 = math.radians(lat1), math.radians(lat2)
    a = (math.sin((p2 - p1) / 2) ** 2
         + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lon2 - lon1) / 2) ** 2)
    return 2 * r * math.asin(math.sqrt(a))


def read_track(path, with_ele=False):
    """[(lat, lon)] for the file's track points, or [(lat, lon, ele)] if with_ele."""
    root = ET.parse(path).getroot()
    nodes = root.findall(".//g:trkpt", GPX_NS) or root.findall(".//g:rtept", GPX_NS)
    out = []
    for p in nodes:
        lat, lon = float(p.get("lat")), float(p.get("lon"))
        if with_ele:
            e = p.find("g:ele", GPX_NS)
            out.append((lat, lon, float(e.text) if e is not None and e.text else None))
        else:
            out.append((lat, lon))
    return out


def cumulative(pts):
    """Running along-track distance in metres; len == len(pts)."""
    cum = [0.0]
    for a, b in zip(pts, pts[1:]):
        cum.append(cum[-1] + haversine(*a, *b))
    return cum


def resample(pts, step=50.0):
    """Points spaced ~step metres along the track, so density can't bias stats."""
    cum = cumulative(pts)
    out, target, j = [pts[0]], step, 0
    while target < cum[-1]:
        while j < len(cum) - 2 and cum[j + 1] < target:
            j += 1
        span = cum[j + 1] - cum[j]
        f = (target - cum[j]) / span if span else 0.0
        out.append((pts[j][0] + f * (pts[j + 1][0] - pts[j][0]),
                    pts[j][1] + f * (pts[j + 1][1] - pts[j][1])))
        target += step
    out.append(pts[-1])
    return out


class PointIndex:
    """Grid index over lat/lon points answering 'is anything within tol metres?'."""

    def __init__(self, tol=100.0):
        self.tol = tol
        self.cell = tol / 111_320.0  # degrees latitude per tol metres
        self.grid = {}

    def _key(self, lat, lon):
        return (int(lat / self.cell), int(lon / self.cell))

    def add(self, pts, label):
        for lat, lon in pts:
            self.grid.setdefault(self._key(lat, lon), []).append((lat, lon, label))

    def nearest_label(self, lat, lon):
        """Label of a point within tol, or None. Ties go to the closest point."""
        ka, kb = self._key(lat, lon)
        best, best_d = None, self.tol
        for da in (-1, 0, 1):
            for db in (-1, 0, 1):
                for plat, plon, label in self.grid.get((ka + da, kb + db), ()):
                    d = haversine(lat, lon, plat, plon)
                    if d < best_d:
                        best, best_d = label, d
        return best


def rdp(pts, epsilon=25.0):
    """Ramer-Douglas-Peucker simplification, epsilon in metres."""
    if len(pts) < 3:
        return list(pts)
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    # Local equirectangular projection to metres, good enough over one route.
    lat0 = math.radians(pts[0][0])
    mx, my = 111_320.0 * math.cos(lat0), 110_540.0
    xy = [(lon * mx, lat * my) for lat, lon in pts]

    stack = [(0, len(pts) - 1)]
    while stack:
        lo, hi = stack.pop()
        if hi <= lo + 1:
            continue
        (x1, y1), (x2, y2) = xy[lo], xy[hi]
        dx, dy = x2 - x1, y2 - y1
        norm = math.hypot(dx, dy)
        far, far_d = None, epsilon
        for i in range(lo + 1, hi):
            x, y = xy[i]
            if norm == 0:
                d = math.hypot(x - x1, y - y1)
            else:
                d = abs(dy * x - dx * y + x2 * y1 - y2 * x1) / norm
            if d > far_d:
                far, far_d = i, d
        if far is not None:
            keep[far] = True
            stack += [(lo, far), (far, hi)]
    return [p for p, k in zip(pts, keep) if k]
