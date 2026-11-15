"""Helpers used to plan the Lesotho Dec 2026 dirt-ride routes.

Routing uses gpx.studio's public GraphHopper server (the same one the gpx.studio
web app calls), with the `motorbike` profile. Output GPX files mimic the format
gpx.studio exports (gpxtpx extensions with <highway> and <surface> per point), so
they open in gpx.studio with road class and surface intact.

Typical use:

    from routekit import route, summary, path_blocks, wpt, write_gpx
    p = route([(-29.84, 28.04), (-30.13, 28.69)], dirt_bias=0.3)
    print(summary(p))
    write_gpx("Day X.gpx", "Day X", [wpt(-29.84, 28.04, "Start", "Lodging")],
              [b for _, _, b in path_blocks(p)])

Coordinates are (lat, lon) everywhere in this module.
"""

import json
import math
import os
import re
import urllib.error
import urllib.request

GRAPHHOPPER_URL = "https://graphhopper.gpx.studio/route"
USER_AGENT = "route-planner/1.0"
PAVED = {"asphalt", "paved", "concrete", "paving_stones", "cobblestone"}

GPX_HEADER = (
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<gpx creator="https://gpx.studio" version="1.1" xmlns="http://www.topografix.com/GPX/1/1" '
    'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
    'xsi:schemaLocation="http://www.topografix.com/GPX/1/1 http://www.topografix.com/GPX/1/1/gpx.xsd '
    'http://www.garmin.com/xmlschemas/GpxExtensions/v3 http://www.garmin.com/xmlschemas/GpxExtensionsv3.xsd '
    'http://www.garmin.com/xmlschemas/TrackPointExtension/v1 http://www.garmin.com/xmlschemas/TrackPointExtensionv1.xsd '
    'http://www.garmin.com/xmlschemas/PowerExtension/v1 http://www.garmin.com/xmlschemas/PowerExtensionv1.xsd '
    'http://www.topografix.com/GPX/gpx_style/0/2 http://www.topografix.com/GPX/gpx_style/0/2/gpx_style.xsd" '
    'xmlns:gpxtpx="http://www.garmin.com/xmlschemas/TrackPointExtension/v1" '
    'xmlns:gpxx="http://www.garmin.com/xmlschemas/GpxExtensions/v3" '
    'xmlns:gpxpx="http://www.garmin.com/xmlschemas/PowerExtension/v1" '
    'xmlns:gpx_style="http://www.topografix.com/GPX/gpx_style/0/2">\n  '
)


# ---------------------------------------------------------------- geometry

def dist(a, b):
    """Great-circle distance in metres between two (lat, lon[, ...]) points."""
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dl = math.radians(b[1] - a[1])
    h = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371000 * math.asin(math.sqrt(h))


def cum(pts):
    """Cumulative distance in metres along a list of points."""
    c = [0.0]
    for i in range(1, len(pts)):
        c.append(c[-1] + dist(pts[i - 1], pts[i]))
    return c


def locate(pts, q):
    """(distance in m from q to the route, km along the route of the closest point)."""
    c = cum(pts)
    i = min(range(len(pts)), key=lambda i: dist(pts[i], q))
    return dist(pts[i], q), c[i] / 1000


def load_gpx(path):
    """Track points of a GPX file as (lat, lon, ele-or-None)."""
    s = open(path, encoding="utf-8").read()
    out = []
    for m in re.finditer(r'<trkpt lat="([^"]+)" lon="([^"]+)">(.*?)</trkpt>', s, re.S):
        e = re.search(r"<ele>([^<]*)", m.group(3))
        out.append((float(m.group(1)), float(m.group(2)), float(e.group(1)) if e else None))
    return out


# ---------------------------------------------------------------- routing

def route(points, dirt_bias=None, profile="motorbike"):
    """Route through `points` with GraphHopper.

    dirt_bias: None for the normal fastest route. A number < 1 multiplies the
    priority of paved roads (0.3 = prefer dirt but stay on proper roads; 0.1 or
    lower starts pulling in farm/village tracks). With a bias, tracks and paths
    are also de-prioritised (x0.3) so the route doesn't dive into footpaths.
    Private roads are always excluded, as in gpx.studio.
    """
    prio = [{"if": "road_access == PRIVATE", "multiply_by": "0.0"}]
    if dirt_bias is not None:
        prio.append({"if": "surface == ASPHALT || surface == PAVED || surface == CONCRETE",
                     "multiply_by": str(dirt_bias)})
        prio.append({"if": "road_class == TRACK || road_class == PATH", "multiply_by": "0.3"})
    body = {
        "points": [[p[1], p[0]] for p in points],
        "profile": profile,
        "elevation": True,
        "points_encoded": False,
        "details": ["road_class", "surface", "street_ref", "street_name", "track_type"],
        "custom_model": {"priority": prio},
    }
    if dirt_bias is not None:
        body["ch.disable"] = True
    req = urllib.request.Request(GRAPHHOPPER_URL, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "User-Agent": USER_AGENT})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=180))
    except urllib.error.HTTPError as e:
        raise RuntimeError(e.read().decode()[:500])
    p = r["paths"][0]
    p["coordinates"] = p["points"]["coordinates"]  # [lon, lat, ele]
    return p


def summary(p):
    """km, riding hours (GraphHopper estimate), paved/unpaved/unknown km, track km, road refs."""
    c = [(x[1], x[0]) for x in p["coordinates"]]
    cr = cum(c)
    km = lambda a, b: (cr[b] - cr[a]) / 1000
    by = {}
    for a, b, v in p["details"]["surface"]:
        by[v] = by.get(v, 0) + km(a, b)
    paved = sum(v for k, v in by.items() if k in PAVED)
    unknown = by.get("missing", 0) + by.get("other", 0)
    total = cr[-1] / 1000
    return dict(
        km=round(total), h=round(p["time"] / 3.6e6, 1), paved=round(paved),
        unpaved=round(total - paved - unknown), unknown=round(unknown),
        track=round(sum(km(a, b) for a, b, v in p["details"]["road_class"] if v in ("track", "path"))),
        refs=[v for _, _, v in p["details"]["street_ref"] if v][:30],
    )


# ---------------------------------------------------------------- GPX output

def _esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


def wpt(lat, lon, name, sym, desc=""):
    """A <wpt> block. sym examples: Lodging, Gas Station, Scenic Area, Summit, Restaurant, 'Flag, Red'."""
    d = f"    <desc>{_esc(desc)}</desc>\n" if desc else ""
    return (f'  <wpt lat="{lat:.6f}" lon="{lon:.6f}">\n    <name>{_esc(name)}</name>\n'
            f"{d}    <sym>{sym}</sym>\n  </wpt>\n")


def trkpt(lat, lon, ele, highway, surface):
    x = f'      <trkpt lat="{lat:.6f}" lon="{lon:.6f}">\n'
    if ele is not None:
        x += f"        <ele>{ele:.1f}</ele>\n"
    ext = ""
    if highway and highway not in ("other", "missing"):
        ext += f"              <highway>{highway}</highway>\n"
    if surface and surface not in ("other", "missing"):
        ext += f"              <surface>{surface}</surface>\n"
    if ext:
        x += ("        <extensions>\n          <gpxtpx:TrackPointExtension>\n            <gpxtpx:Extensions>\n"
              + ext + "            </gpxtpx:Extensions>\n          </gpxtpx:TrackPointExtension>\n        </extensions>\n")
    return x + "      </trkpt>\n"


def path_blocks(p):
    """[(lat, lon, <trkpt> xml)] for a GraphHopper path, tagged with road class and surface."""
    def per_point(key):
        a = [None] * len(p["coordinates"])
        for s, e, v in p["details"][key]:
            for k in range(s, e):
                a[k] = v
        a[-1] = a[-2]
        return a
    hw, sf = per_point("road_class"), per_point("surface")
    return [(c[1], c[0], trkpt(c[1], c[0], c[2] if len(c) > 2 else None, hw[k], sf[k]))
            for k, c in enumerate(p["coordinates"])]


def write_gpx(path, name, wpts, blocks, overwrite=False):
    """Write a single-track GPX. Refuses to overwrite unless overwrite=True."""
    if os.path.exists(path) and not overwrite:
        raise SystemExit("exists: " + path)
    doc = (GPX_HEADER + f"<metadata>\n    <name>{_esc(name)}</name>\n    <author>\n      <name>gpx.studio</name>\n"
           '      <link href="https://gpx.studio"/>\n    </author>\n  </metadata>\n'
           + "".join(wpts) + f"  <trk>\n    <name>{_esc(name)}</name>\n    <trkseg>\n"
           + "".join(blocks) + "    </trkseg>\n  </trk>\n</gpx>\n")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(doc)


# ---------------------------------------------------------------- MPSA passes

MPSA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                        "files", "MPSA-passes")


def load_passes(include_tar=False):
    """MPSA passes from files/MPSA-passes/_index.json (see tools/mpsa/scrape.py).

    Each is a dict with title, surface, surface_class (dirt/mixed/tar/unknown),
    start/summit/end as (lat, lon), distance, elev_summit, max_gradient,
    nearest_town, md (path relative to MPSA_DIR), kmz_files, url.
    """
    with open(os.path.join(MPSA_DIR, "_index.json"), encoding="utf-8") as f:
        idx = json.load(f)
    out = [r for r in idx.values() if not r.get("error") and (include_tar or r.get("saved"))]
    for r in out:
        for k in ("start", "summit", "end"):
            r[k] = tuple(r[k]) if r.get(k) else None
    return out


def _route_pts(route_or_pts):
    if isinstance(route_or_pts, dict):  # a GraphHopper path from route()
        return [(x[1], x[0]) for x in route_or_pts["coordinates"]]
    return [(p[0], p[1]) for p in route_or_pts]


def passes_near(route_or_pts, km=10, include_tar=False):
    """Passes whose start, summit or end lies within `km` of the route.

    route_or_pts: a route() result or a list of (lat, lon[, ele]) points (e.g. load_gpx()).
    Returns [(pass, distance_km, km_along_route)] sorted by km along the route.
    The pass's own GPX (files/MPSA-passes/<province>/<kmz name>.gpx) gives its full line.
    """
    pts = _route_pts(route_or_pts)
    # thin long routes to ~200 m spacing to keep this quick
    c, thin, last = cum(pts), [], -1e9
    for p, d in zip(pts, c):
        if d - last >= 200:
            thin.append((p, d)); last = d
    lats = [p[0] for p, _ in thin]; lons = [p[1] for p, _ in thin]
    pad = km / 100 + 0.05
    box = (min(lats) - pad, max(lats) + pad, min(lons) - pad, max(lons) + pad)
    hits = []
    for r in load_passes(include_tar):
        cands = [q for q in (r["start"], r["summit"], r["end"]) if q
                 and box[0] <= q[0] <= box[1] and box[2] <= q[1] <= box[3]]
        if not cands:
            continue
        best = min(((dist(p, q), d) for q in cands for p, d in thin), key=lambda t: t[0])
        if best[0] <= km * 1000:
            hits.append((r, round(best[0] / 1000, 1), round(best[1] / 1000, 1)))
    return sorted(hits, key=lambda h: h[2])


def passes_in_box(south, north, west, east, include_tar=False):
    """Passes whose summit (or start) lies inside a lat/lon box, for area planning."""
    out = []
    for r in load_passes(include_tar):
        q = r["summit"] or r["start"]
        if q and south <= q[0] <= north and west <= q[1] <= east:
            out.append(r)
    return out
