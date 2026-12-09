"""Satellite crops (Esri World Imagery) along a GPX route, for checking road surfaces.

    python -I tools/route-builder/satcheck.py <gpx> <out_dir> [--step 14] [--zoom 17] [--km 16,129,208]

Without --km it samples every --step km where the track's <surface> tag is not paved
(tar sections aren't worth checking). Writes <out_dir>/<name>_N.jpg montages (6 crops of
~640 px each, route shown as red dots beside the road) plus <name>.txt listing every
sample: km, highway, surface, lat,lon. Tiles are cached in <out_dir>/tiles.
Zoom 17 is about 1.2 m/px at this latitude; 18 is sharper where the imagery allows.
"""
import argparse, io, math, os, re, sys, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from routekit import load_gpx, cum, PAVED, USER_AGENT
from PIL import Image, ImageDraw, ImageFont

TILE_URL = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}"
SIZE = 640

a = argparse.ArgumentParser()
a.add_argument("gpx"); a.add_argument("out")
a.add_argument("--step", type=float, default=14); a.add_argument("--zoom", type=int, default=17)
a.add_argument("--km", help="comma-separated km values to sample instead of stepping")
args = a.parse_args()
Z = args.zoom
os.makedirs(os.path.join(args.out, "tiles"), exist_ok=True)
tag = os.path.splitext(os.path.basename(args.gpx))[0][:40].replace(" ", "_")

s = open(args.gpx, encoding="utf-8").read()
blocks = re.findall(r"<trkpt .*?</trkpt>", s, re.S)
pts = load_gpx(args.gpx)
grab = lambda k: [(re.search(f"<{k}>([^<]*)", b).group(1) if f"<{k}>" in b else "?") for b in blocks]
sf, hw = grab("surface"), grab("highway")
c = [x / 1000 for x in cum(pts)]


def px(lat, lon):
    n = 2 ** Z * 256
    return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n


def tile(x, y):
    f = os.path.join(args.out, "tiles", f"{Z}_{x}_{y}.jpg")
    if not os.path.exists(f):
        req = urllib.request.Request(TILE_URL.format(z=Z, x=x, y=y), headers={"User-Agent": USER_AGENT})
        open(f, "wb").write(urllib.request.urlopen(req, timeout=60).read())
    return Image.open(f).convert("RGB")


def crop(i):
    cx, cy = px(*pts[i][:2]); x0, y0 = cx - SIZE / 2, cy - SIZE / 2
    img = Image.new("RGB", (SIZE, SIZE))
    for tx in range(int(x0 // 256), int((x0 + SIZE) // 256) + 1):
        for ty in range(int(y0 // 256), int((y0 + SIZE) // 256) + 1):
            img.paste(tile(tx, ty), (int(tx * 256 - x0), int(ty * 256 - y0)))
    d = ImageDraw.Draw(img, "RGBA")
    for j in range(max(0, i - 400), min(len(pts), i + 400), 3):   # sparse dots keep the road visible
        X, Y = px(*pts[j][:2]); X -= x0; Y -= y0
        if 0 <= X < SIZE and 0 <= Y < SIZE:
            d.ellipse([X - 1.5, Y - 1.5, X + 1.5, Y + 1.5], fill=(255, 40, 40, 150))
    d.rectangle([0, 0, SIZE, 26], fill=(0, 0, 0, 170))
    d.text((6, 6), f"km {c[i]:.0f}  {hw[i]}/{sf[i]}  {pts[i][0]:.4f},{pts[i][1]:.4f}", fill="white",
           font=ImageFont.load_default(16))
    return img


if args.km:
    idx = [min(range(len(pts)), key=lambda i: abs(c[i] - float(k))) for k in args.km.split(",")]
else:
    idx, nxt = [], 0
    for i in range(len(pts)):
        if c[i] >= nxt and sf[i] not in PAVED:
            idx.append(i); nxt = c[i] + args.step

lines = []
for n in range(0, len(idx), 6):
    m = Image.new("RGB", (SIZE * 3, SIZE * 2), "black")
    for k, i in enumerate(idx[n:n + 6]):
        m.paste(crop(i), ((k % 3) * SIZE, (k // 3) * SIZE))
        lines.append(f"{tag}_{n // 6}.jpg #{k}\tkm {c[i]:.1f}\t{hw[i]}\t{sf[i]}\t{pts[i][0]:.5f},{pts[i][1]:.5f}")
    m.save(os.path.join(args.out, f"{tag}_{n // 6}.jpg"), quality=82)
open(os.path.join(args.out, tag + ".txt"), "w", encoding="utf-8").write("\n".join(lines))
print("\n".join(lines))
