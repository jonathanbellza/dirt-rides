# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## State of the repo

This repo is new. Apart from a .NET `.gitignore`, it holds only the planning material and route files carried over from a route-planning session:

- `docs/lesotho-dec-2026.md`: the current Lesotho Dec 2026 trip plan, with decisions, fuel notes and open items. **Read this first** when the task is about that trip.
- `tools/mpsa/scrape.py`: scraper for the MPSA mountain-pass guides (see "Mountain passes" below).
- `tools/route-builder/satcheck.py`: satellite-imagery crops (Esri World Imagery) along a GPX route, for checking whether "dirt" is real road, a footpath or actually tar. `python -I tools/route-builder/satcheck.py <gpx> <out_dir> [--km 16,129] [--zoom 18]`, then view the montage JPGs. Needs Pillow; write output to a scratch folder, not the repo.
- `tools/route-builder/routekit.py`: Python helpers for routing with gpx.studio's GraphHopper (motorbike profile, optional dirt bias), summarising surface mix, and writing gpx.studio-style GPX files with waypoints.

There is no application code, build or test setup yet. Update this file when there is.

## Route files

- Route files live in this repo under `files\`, one folder per trip (e.g. `files\Lesotho Dec 2026\`, `files\MPSA\`).
- Superseded files go into `_archive\` in the trip folder, so the top level holds only final, correctly named files.
- Never overwrite or delete the user's own files there. Write new files, or move old ones into `_archive\`.
- The user sometimes edits files in gpx.studio and saves them back. Re-read a file before building on it; a newly synced file can appear mid-session.

## Using routekit

```python
import sys; sys.path.insert(0, r"tools/route-builder")
from routekit import route, summary, path_blocks, wpt, write_gpx, load_gpx, locate
p = route([(lat1, lon1), (lat2, lon2)], dirt_bias=0.3)   # None = fastest; 0.1 adds farm tracks
print(summary(p))   # km, riding hours estimate, paved/unpaved km, track km, road refs
```

- Coordinates are `(lat, lon)`. GraphHopper's own arrays are `[lon, lat, ele]`.
- Run Python with `-I`, and open files with `encoding='utf-8'` (Windows defaults to cp1252).

## Mountain passes (MPSA)

`files\MPSA-passes\` holds the gravel/dirt/mixed passes scraped from the user's mountainpassessouthafrica.co.za membership: one `<province>\<id>-<slug>.md` per pass (fact file as YAML front matter: start/summit/end GPS, gradients, elevation, surface, distance, nearest town; then the article), the pass's KMZ + converted GPX alongside, `passes.csv`, and `_index.json` (every page fetched, incl. skipped tar passes).

- **This folder is gitignored and must never be committed.** It's paid, copyrighted content and the GitHub repo is public. Same for `tools\mpsa\.session\` (login cookies).
- Take passes into account when planning routes:
  ```python
  from routekit import passes_near, passes_in_box
  for r, off_km, at_km in passes_near(p, km=10): print(at_km, off_km, r["title"], r["surface"], r["md"])
  ```
  `p` is a `route()` result or a list of `(lat, lon)` points (e.g. `load_gpx(...)`). Read the pass's `.md` for conditions (4x4 only, weather, closures) before routing over it.
- Refresh/resume: `python -I tools/mpsa/scrape.py` (skips pages already in `_index.json`; `--url <page>` re-fetches one; `--clean` re-tidies saved article text). If it reports the session expired, log in again with the Playwright browser and copy the site's cookies into `tools\mpsa\.session\cookies.json` as `{name: value}`.

## Converting Google Earth KMZ/KML

```
python -I tools/route-builder/kmz2gpx.py files/MPSA          # every .kmz/.kml in a folder
python -I tools/route-builder/kmz2gpx.py path/to/file.kmz    # one file; --force to redo
```

Writes `<name>.gpx` next to the source, never touches the `.kmz`, and skips GPX files that already exist. Each path becomes a track and each pin a waypoint. All-zero (clamped) elevations are dropped.
