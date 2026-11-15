"""Convert Google Earth .kmz/.kml files to gpx.studio-style GPX.

Usage:
    python -I tools/route-builder/kmz2gpx.py <file-or-folder> [...] [--force]

- A folder converts every .kmz/.kml in it (not recursive).
- The GPX is written next to the source with the same name, e.g. TTT_path.kmz -> TTT_path.gpx.
- An existing GPX is skipped unless --force is given. The source file is never touched.
- Each LineString / gx:Track becomes a <trk> named after its Placemark; each Point becomes a <wpt>.
- Elevations are dropped when they're all 0 (Google Earth "clamp to ground" paths);
  gpx.studio fills elevation in itself.
"""
import os
import sys
import zipfile
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from routekit import GPX_HEADER, _esc, cum, wpt  # noqa: E402

KML = "{http://www.opengis.net/kml/2.2}"
GX = "{http://www.google.com/kml/ext/2.2}"


def read_kml(path):
    """The KML text of a .kml file, or of the main .kml inside a .kmz."""
    if path.lower().endswith(".kml"):
        with open(path, encoding="utf-8") as f:
            return f.read()
    with zipfile.ZipFile(path) as z:
        names = [n for n in z.namelist() if n.lower().endswith(".kml")]
        if not names:
            raise ValueError(f"{path}: no .kml inside the .kmz")
        main = "doc.kml" if "doc.kml" in names else names[0]
        return z.read(main).decode("utf-8")


def _coords(text):
    """KML 'lon,lat[,alt] ...' -> [(lat, lon, alt-or-None)]."""
    out = []
    for tok in text.split():
        parts = tok.split(",")
        if len(parts) < 2:
            continue
        lon, lat = float(parts[0]), float(parts[1])
        alt = float(parts[2]) if len(parts) > 2 and parts[2] else None
        out.append((lat, lon, alt))
    return out


def parse(kml_text):
    """(document name, [(track name, points)], [(lat, lon, name, desc)])."""
    root = ET.fromstring(kml_text)
    doc_name = root.findtext(f".//{KML}Document/{KML}name") or ""
    tracks, points = [], []
    for pm in root.iter(f"{KML}Placemark"):
        name = (pm.findtext(f"{KML}name") or "").strip()
        desc = (pm.findtext(f"{KML}description") or "").strip()
        for ls in pm.iter(f"{KML}LineString"):
            pts = _coords(ls.findtext(f"{KML}coordinates") or "")
            if len(pts) >= 2:
                tracks.append((name, pts))
        for tr in pm.iter(f"{GX}Track"):
            pts = []
            for c in tr.iter(f"{GX}coord"):
                p = [float(v) for v in c.text.split()]
                pts.append((p[1], p[0], p[2] if len(p) > 2 else None))
            if len(pts) >= 2:
                tracks.append((name, pts))
        for pt in pm.iter(f"{KML}Point"):
            for lat, lon, _ in _coords(pt.findtext(f"{KML}coordinates") or ""):
                points.append((lat, lon, name, desc))
    return doc_name, tracks, points


def to_gpx(name, tracks, points):
    all_alts = [a for _, pts in tracks for *_, a in pts]
    keep_ele = any(a not in (None, 0.0) for a in all_alts)
    out = [GPX_HEADER,
           f"<metadata>\n    <name>{_esc(name)}</name>\n    <author>\n      <name>gpx.studio</name>\n"
           '      <link href="https://gpx.studio"/>\n    </author>\n  </metadata>\n']
    out += [wpt(lat, lon, n or "Point", "Flag, Red", d) for lat, lon, n, d in points]
    for tname, pts in tracks:
        out.append(f"  <trk>\n    <name>{_esc(tname or name)}</name>\n    <trkseg>\n")
        for lat, lon, alt in pts:
            ele = f"\n        <ele>{alt:.1f}</ele>\n      " if keep_ele and alt is not None else ""
            out.append(f'      <trkpt lat="{lat:.6f}" lon="{lon:.6f}">{ele}</trkpt>\n')
        out.append("    </trkseg>\n  </trk>\n")
    out.append("</gpx>\n")
    return "".join(out)


def convert(src, force=False):
    dst = os.path.splitext(src)[0] + ".gpx"
    if os.path.exists(dst) and not force:
        print(f"skip (exists): {dst}")
        return None
    doc_name, tracks, points = parse(read_kml(src))
    if not tracks and not points:
        print(f"skip (no lines or points): {src}")
        return None
    name = os.path.splitext(doc_name)[0] if doc_name else os.path.splitext(os.path.basename(src))[0]
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write(to_gpx(name, tracks, points))
    km = sum(cum(pts)[-1] for _, pts in tracks) / 1000
    print(f"wrote {dst}: {len(tracks)} track(s), {sum(len(p) for _, p in tracks)} pts, "
          f"{km:.1f} km, {len(points)} waypoint(s)")
    return dst


def main(argv):
    force = "--force" in argv
    args = [a for a in argv if a != "--force"]
    if not args:
        print(__doc__)
        return 1
    for a in args:
        if os.path.isdir(a):
            files = sorted(os.path.join(a, f) for f in os.listdir(a)
                           if f.lower().endswith((".kmz", ".kml")))
        else:
            files = [a]
        for f in files:
            convert(f, force)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
