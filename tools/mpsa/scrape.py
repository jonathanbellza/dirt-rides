"""Scrape Mountain Passes South Africa (members' content) into .md + KMZ/GPX files.

Usage:
    python -I tools/mpsa/scrape.py                  # all passes from the sitemap (resumes)
    python -I tools/mpsa/scrape.py --limit 5        # first 5 not-yet-done pages (testing)
    python -I tools/mpsa/scrape.py --url <pass url> # one page, always re-fetched
    python -I tools/mpsa/scrape.py --all-surfaces   # also save tar passes
    python -I tools/mpsa/scrape.py --clean          # re-tidy article text of saved .md files

- Needs a logged-in session in tools/mpsa/.session/cookies.json ({name: value}).
  Get one by logging in with the Playwright browser and copying the site's cookies.
- Output goes to files/MPSA-passes/ (gitignored: paid, copyrighted content, public repo):
    <province>/<id>-<slug>.md     fact file as YAML front matter + article text
    <province>/<kmz name>.kmz/.gpx route file(s) from the page
    _index.json                    one record per page fetched (incl. skipped tar passes)
    passes.csv                     the kept passes, for quick lookups
- Only gravel / dirt / mixed-surface passes are saved unless --all-surfaces.
- Stdlib only. Polite: one request every DELAY seconds.
"""
import csv
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "files", "MPSA-passes")
COOKIES = os.path.join(ROOT, "tools", "mpsa", ".session", "cookies.json")
KMZ2GPX = os.path.join(ROOT, "tools", "route-builder", "kmz2gpx.py")
BASE = "https://www.mountainpassessouthafrica.co.za"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
DELAY = 1.5
PASS_RE = re.compile(r"/find-a-pass/([a-z-]+)/(\d+)-([^/]+)\.html$")
LOCKED = "The rest of this article is for members"

DIRT_RE = re.compile(r"gravel|dirt|sand|track|4x4|4 x 4|jeep|unpaved|unsurfaced|earth|rock|clay|concrete strip|mixed", re.I)
TAR_RE = re.compile(r"tar|paved|asphalt|bitumen|concrete", re.I)


class LoggedOut(Exception):
    pass


def _cookie_header():
    with open(COOKIES, encoding="utf-8") as f:
        return "; ".join(f"{k}={v}" for k, v in json.load(f).items())


def fetch(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Cookie": _cookie_header()})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            return data if binary else data.decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001 - retry any network error
            if attempt == 2:
                raise
            print(f"  retry {url}: {e}", flush=True)
            time.sleep(5 * (attempt + 1))


def pass_urls():
    xml = fetch(BASE + "/sitemap.xml")
    urls = [html.unescape(u) for u in re.findall(r"<loc>([^<]+)</loc>", xml)]
    return sorted({u for u in urls if PASS_RE.search(u)})


# ---------- parsing ----------

def text_of(fragment):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", fragment, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"\s+", " ", t.replace("\xa0", " ")).strip()


def parse_coord(s):
    """'S30.763855 E28.056647' or 'S 30°45.831 E 28°03.399' -> (lat, lon) or None."""
    if not s:
        return None
    s = s.replace(",", ".")
    parts = re.findall(r"([NSEW])\s*(\d+(?:\.\d+)?)(?:\s*[°º]\s*(\d+(?:\.\d+)?)\s*'?(?:\s*(\d+(?:\.\d+)?)\s*\"?)?)?", s, re.I)
    vals = {}
    for hemi, d, m, sec in parts:
        v = float(d) + (float(m) / 60 if m else 0) + (float(sec) / 3600 if sec else 0)
        hemi = hemi.upper()
        if hemi in "SW":
            v = -v
        vals["lat" if hemi in "NS" else "lon"] = round(v, 6)
    if "lat" in vals and "lon" in vals:
        return vals["lat"], vals["lon"]
    return None


def parse_fact_file(body):
    i = body.find("Fact File")
    if i < 0:
        return {}
    j = body.find("</table>", i)
    table = body[i:j if j > 0 else i + 20000]
    cells = [text_of(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", table, flags=re.S)]
    facts = {}
    for k in range(0, len(cells) - 1, 2):
        label, value = cells[k].strip(" :").upper(), cells[k + 1]
        if label:
            facts[label] = value
    return facts


def body_markdown(body):
    """Article HTML (up to the fact file) -> rough markdown."""
    i = body.find("<h3>Fact File")
    b = body[:i] if i > 0 else body
    b = re.sub(r"<script.*?</script>|<style.*?</style>|<noscript.*?</noscript>", "", b, flags=re.S)
    b = re.sub(r"<iframe[^>]*src=\"([^\"]+)\"[^>]*>.*?</iframe>", r"\n\n[Video](\1)\n\n", b, flags=re.S)
    b = re.sub(r"<img[^>]*alt=\"([^\"]*)\"[^>]*>", lambda m: f"\n_[Photo: {m.group(1)}]_\n" if m.group(1).strip() else "", b)
    b = re.sub(r"<h(\d)[^>]*>(.*?)</h\1>", lambda m: "\n\n" + "#" * (int(m.group(1)) + 1) + " " + text_of(m.group(2)) + "\n\n", b, flags=re.S)
    b = re.sub(r"<(strong|b)>(.*?)</\1>", lambda m: f"**{text_of(m.group(2))}**" if text_of(m.group(2)) else "", b, flags=re.S)
    b = re.sub(r"<li[^>]*>", "\n- ", b)
    b = re.sub(r"<br\s*/?>", "\n", b)
    b = re.sub(r"</(p|div|li|ul|ol|tr|table)>", "\n\n", b)
    b = html.unescape(re.sub(r"<[^>]+>", "", b)).replace("\xa0", " ")
    b = re.sub(r"[ \t]+", " ", b)
    b = re.sub(r" *\n *", "\n", b)
    return clean_md(b)


BOILERPLATE = [
    r'^itemprop="articleBody"[^\n]*\n',
    r"^\**FULL-SCREEN MODE:[^\n]*\n",
    r"^\**Scroll down to view the map[^\n]*\n",
    r"^\**It is recommended to watch this video in HD[^\n]*\n",
    r"^Note: Google Earth software reads the actual topography[^\n]*\n",
    r"^\[Video cover photo[^\n]*\]\n",
    r"^_\[Photo: Video cover[^\n]*\]_\n",
    r"^\*\*\*\*\n",
]


def clean_md(text):
    """Drop the site's repeated video/map boilerplate and collapse blank lines."""
    t = text + "\n"
    for pat in BOILERPLATE:
        t = re.sub(pat, "", t, flags=re.M | re.I)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def clean_existing():
    """Apply clean_md to the Article section of every saved .md (after older runs)."""
    n = 0
    for prov in os.listdir(OUT):
        folder = os.path.join(OUT, prov)
        if not os.path.isdir(folder):
            continue
        for name in os.listdir(folder):
            if not name.endswith(".md"):
                continue
            path = os.path.join(folder, name)
            s = open(path, encoding="utf-8").read()
            head, sep, rest = s.partition("## Article\n\n")
            if not sep:
                continue
            art, sep2, tail = rest.rpartition("\n\n_Source: ")
            new = head + sep + clean_md(art) + sep2 + tail if sep2 else head + sep + clean_md(rest) + "\n"
            if new != s:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(new)
                n += 1
    print(f"cleaned {n} files")


def surface_class(surface):
    if not surface:
        return "unknown"
    dirt, tar = bool(DIRT_RE.search(surface)), bool(TAR_RE.search(surface))
    if dirt and tar:
        return "mixed"
    if dirt:
        return "dirt"
    if tar:
        return "tar"
    return "unknown"


def parse_page(url, page):
    if LOCKED in page:
        raise LoggedOut(url)
    m = PASS_RE.search(url)
    province, art_id, slug = m.group(1), m.group(2), m.group(3)
    h1 = re.search(r'<h1 itemprop="headline">(.*?)</h1>', page, re.S)
    title = text_of(h1.group(1)) if h1 else slug
    i = page.find('itemprop="articleBody"')
    j = page.find("Previous article", i)
    body = page[i:j if j > 0 else len(page)] if i > 0 else ""
    facts = parse_fact_file(body)
    get = lambda *keys: next((facts[k] for k in keys if facts.get(k)), "")  # noqa: E731
    kmz = sorted({html.unescape(u) for u in re.findall(r'href="([^"]+\.km[lz])"', body, re.I)})
    kmz = [urllib.parse.urljoin(BASE, u) for u in kmz]
    rec = {
        "id": int(art_id), "title": title, "province": province, "slug": slug, "url": url,
        "surface": get("SURFACE"), "start": parse_coord(get("GPS START")),
        "summit": parse_coord(get("GPS SUMMIT")), "end": parse_coord(get("GPS END")),
        "distance": get("DISTANCE"), "ave_gradient": get("AVE GRADIENT", "AVERAGE GRADIENT"),
        "max_gradient": get("MAX GRADIENT", "MAXIMUM GRADIENT"),
        "elev_start": get("ELEVATION START"), "elev_summit": get("ELEVATION SUMMIT"),
        "elev_end": get("ELEVATION END"), "height_gain": get("HEIGHT GAIN/LOSS", "HEIGHT GAIN", "ALTITUDE GAIN"),
        "direction": get("DIRECTION - TRAVEL", "DIRECTION"), "time_required": get("TIME REQUIRED"),
        "speed_limit": get("SPEED LIMIT"), "date_filmed": get("DATE FILMED"),
        "nearest_town": get("NEAREST TOWN"), "kmz": kmz, "facts": facts,
        "videos": re.findall(r'<iframe[^>]*src="([^"]+)"', body),
    }
    rec["surface_class"] = surface_class(rec["surface"])
    return rec, body_markdown(body)


# ---------- output ----------

def _yaml(v):
    if v is None or v == "":
        return '""'
    if isinstance(v, (list, tuple)):
        return "[" + ", ".join(_yaml(x) for x in v) + "]"
    if isinstance(v, (int, float)):
        return str(v)
    return json.dumps(str(v), ensure_ascii=False)


def write_md(rec, md):
    folder = os.path.join(OUT, rec["province"])
    os.makedirs(folder, exist_ok=True)
    keys = ["title", "id", "province", "url", "surface", "surface_class", "start", "summit", "end",
            "distance", "ave_gradient", "max_gradient", "elev_start", "elev_summit", "elev_end",
            "height_gain", "direction", "time_required", "speed_limit", "nearest_town", "date_filmed", "kmz_files"]
    lines = ["---"] + [f"{k}: {_yaml(rec.get(k))}" for k in keys] + ["---", "", f"# {rec['title']}", ""]
    if rec["facts"]:
        lines += ["## Fact file", "", "| | |", "|---|---|"]
        lines += [f"| {k.title()} | {v} |" for k, v in rec["facts"].items()] + [""]
    lines += ["## Article", "", md, "", f"_Source: [{rec['url']}]({rec['url']}). Members-only content, © Mountain Passes South Africa / Trygve Roberts. Personal use only._", ""]
    path = os.path.join(folder, f"{rec['id']}-{rec['slug']}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path


def download_kmz(rec):
    folder = os.path.join(OUT, rec["province"])
    os.makedirs(folder, exist_ok=True)
    names = []
    for u in rec["kmz"]:
        name = urllib.parse.unquote(u.rsplit("/", 1)[-1])
        name = re.sub(r'[<>:"/\\|?*]', "_", name)
        path = os.path.join(folder, name)
        if not os.path.exists(path):
            try:
                data = fetch(u, binary=True)
            except Exception as e:  # noqa: BLE001
                print(f"  kmz failed {u}: {e}", flush=True)
                continue
            with open(path, "wb") as f:
                f.write(data)
            time.sleep(DELAY)
        names.append(name)
    return names


def write_csv(index):
    cols = ["id", "title", "province", "surface_class", "surface", "start_lat", "start_lon", "summit_lat",
            "summit_lon", "end_lat", "end_lon", "distance", "elev_summit", "max_gradient", "nearest_town", "md", "kmz_files", "url"]
    rows = sorted((r for r in index.values() if r.get("saved")), key=lambda r: (r["province"], r["title"]))
    with open(os.path.join(OUT, "passes.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in rows:
            pt = lambda k: list(r[k]) if r.get(k) else ["", ""]  # noqa: E731
            w.writerow([r["id"], r["title"], r["province"], r["surface_class"], r["surface"], *pt("start"), *pt("summit"),
                        *pt("end"), r["distance"], r["elev_summit"], r["max_gradient"], r["nearest_town"], r["md"],
                        ";".join(r.get("kmz_files", [])), r["url"]])
    return len(rows)


def main(argv):
    if "--clean" in argv:
        return clean_existing()
    all_surfaces = "--all-surfaces" in argv
    limit = int(argv[argv.index("--limit") + 1]) if "--limit" in argv else None
    os.makedirs(OUT, exist_ok=True)
    idx_path = os.path.join(OUT, "_index.json")
    index = json.load(open(idx_path, encoding="utf-8")) if os.path.exists(idx_path) else {}

    if "--url" in argv:
        todo = [argv[argv.index("--url") + 1]]
    else:
        todo = [u for u in pass_urls() if u not in index or index[u].get("error")]
        if limit:
            todo = todo[:limit]
    print(f"{len(todo)} pages to fetch ({len(index)} already in index)", flush=True)

    for n, url in enumerate(todo, 1):
        try:
            rec, md = parse_page(url, fetch(url))
        except LoggedOut:
            print("!! Session expired (got the members-only teaser). Log in again and re-run.", flush=True)
            break
        except Exception as e:  # noqa: BLE001
            print(f"[{n}/{len(todo)}] ERROR {url}: {e}", flush=True)
            index[url] = {"url": url, "error": str(e)}
            continue
        keep = all_surfaces or rec["surface_class"] != "tar"
        if keep:
            rec["kmz_files"] = download_kmz(rec)
            rec["md"] = os.path.relpath(write_md(rec, md), OUT).replace("\\", "/")
        rec["saved"] = keep
        index[url] = rec
        print(f"[{n}/{len(todo)}] {'SAVE' if keep else 'skip'} {rec['surface_class']:7} {rec['title']} | {rec['surface']} | kmz={len(rec['kmz'])}", flush=True)
        if n % 10 == 0:
            json.dump(index, open(idx_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        time.sleep(DELAY)

    json.dump(index, open(idx_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"passes.csv: {write_csv(index)} passes", flush=True)
    for prov in sorted(os.listdir(OUT)):
        if os.path.isdir(os.path.join(OUT, prov)):
            subprocess.run([sys.executable, "-I", KMZ2GPX, os.path.join(OUT, prov)], check=False,
                           stdout=subprocess.DEVNULL)
    print("GPX conversion done", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
