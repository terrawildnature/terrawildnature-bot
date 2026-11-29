"""Expedition map: a road trip across Turkey from west to east, region by region, drawn as an old explorer's map.

The whole screen is a hand-drawn expedition map of Turkey made in code: parchment-coloured land with relief
shading and little mountain glyphs on the great ranges, teal seas with ripple lines along the coasts, lakes, the
Marmara Sea and the straits, a faint graticule with degree labels, city dots and spaced-out sea and neighbour names.
The camera flies over the map and follows a red explorer's marker; the route already travelled is drawn behind it
as a red dashed line, while the planned route waits ahead as a faint dotted line. Every animal we meet is pinned to
the map where it lives as a round portrait, so the country fills up with its wild inhabitants from Thrace to the
Caucasus. On the right a dark leather "travel log" shows the distance travelled as the crow flies, the current
region in its own colour, the stop number and the coordinates; at the bottom right a mini map of the whole country
shows the full route, the progress and the camera window. Each of the seven geographic regions opens with a
"BÖLGE n / 7" card in the region's colour, landmarks are passport-stamp "DURAK" cards, and between stops a
"SIRADAKİ DURAK" banner names the next place and the distance to it.

script.json:
  "mechanic": "expedition_map",
  "journey": {"meter": false, "unit": "km", "max": <total km>, "card": [40, 168, 1040, 585], "sub_cx": 560,
              "zones": [[km0, km1, "MARMARA"], ...],          # the regions, in route order
              "zone_colors": [[R, G, B], ...]}                 # one colour per region
  every segment: "depth" = km travelled (as the crow flies) when we reach it, "lat", "lon", "place" (place name);
  creatures may add "short" (name on the map), "pcx"/"pcy"/"pz" (portrait crop).
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import doc_render as R

LON0, LON1, LAT0, LAT1 = 21.2, 46.2, 34.4, 43.4
MINI = (25.4, 45.3, 35.4, 42.6)         # lon0, lon1, lat0, lat1 of the mini map
S = 300.0                                   # px per degree of longitude on the big map
KY = S / math.cos(math.radians(39.0))       # px per degree of latitude
BW, BH = int((LON1 - LON0) * S), int((LAT1 - LAT0) * KY)
AX, AY = 1500, 540                          # where the camera keeps the explorer on screen

GOLD = (226, 184, 96)
INK = (64, 44, 26)
REDC = (196, 46, 34)
SEA = (126, 170, 172)
LAND = (234, 220, 186)
OTHER = (206, 194, 166)


def P(lon, lat):
    return ((lon - LON0) * S, (LAT1 - lat) * KY)


# ---------------------------------------------------------------- geography (approximate, hand-traced)
TURKEY = [
    (26.33, 41.72), (26.60, 41.95), (27.05, 42.08), (27.55, 41.96), (28.02, 41.98), (28.02, 41.86), (28.30, 41.55),
    (28.65, 41.36), (29.06, 41.24), (29.25, 41.23), (29.90, 41.15), (30.40, 41.20), (31.00, 41.10), (31.40, 41.30),
    (32.00, 41.55), (32.40, 41.75), (33.00, 41.95), (33.50, 42.00), (34.20, 41.97), (34.95, 42.09), (35.18, 42.03),
    (35.10, 41.86), (35.50, 41.72), (35.97, 41.73), (36.35, 41.27), (36.70, 41.36), (37.00, 41.15), (37.50, 41.05),
    (37.90, 40.98), (38.40, 40.92), (39.00, 41.03), (39.70, 41.00), (40.30, 41.03), (40.60, 41.05), (41.20, 41.30),
    (41.55, 41.52), (42.00, 41.50), (42.50, 41.44), (42.82, 41.58), (43.20, 41.30), (43.45, 41.10), (43.60, 40.85),
    (43.75, 40.60), (43.65, 40.20), (44.00, 40.03), (44.40, 39.85), (44.78, 39.70), (44.81, 39.62), (44.50, 39.40),
    (44.30, 39.00), (44.30, 38.40), (44.48, 38.00), (44.60, 37.73), (44.79, 37.15), (44.30, 37.20), (43.60, 37.24),
    (43.00, 37.35), (42.60, 37.20), (42.36, 37.11), (41.50, 37.08), (41.20, 37.07), (40.50, 36.90), (40.00, 36.83),
    (39.00, 36.70), (38.40, 36.85), (38.00, 36.83), (37.50, 36.70), (37.10, 36.65), (36.68, 36.82), (36.60, 36.50),
    (36.70, 36.25), (36.40, 36.20), (36.15, 35.95), (35.92, 35.92), (35.95, 36.10), (35.88, 36.40), (36.17, 36.59),
    (36.20, 36.85), (35.79, 36.77), (35.37, 36.56), (34.90, 36.75), (34.63, 36.80), (34.20, 36.56), (33.88, 36.32),
    (33.40, 36.15), (32.80, 36.02), (32.30, 36.30), (32.00, 36.53), (31.40, 36.78), (30.90, 36.85), (30.70, 36.88),
    (30.55, 36.55), (30.40, 36.20), (30.00, 36.30), (29.64, 36.18), (29.30, 36.26), (29.10, 36.60), (28.80, 36.65),
    (28.40, 36.75), (28.10, 36.80), (27.70, 36.70), (27.38, 36.68), (27.90, 36.90), (28.20, 37.03), (27.60, 37.05),
    (27.43, 37.03), (27.22, 37.15), (27.25, 37.35), (27.05, 37.66), (27.26, 37.86), (26.90, 38.10), (26.70, 38.20),
    (26.30, 38.30), (26.40, 38.50), (26.75, 38.40), (27.10, 38.45), (26.80, 38.60), (26.75, 38.70), (26.95, 39.00),
    (26.88, 39.07), (26.68, 39.32), (26.95, 39.56), (26.50, 39.52), (26.07, 39.48), (26.15, 39.90), (26.20, 40.00),
    (26.40, 40.15), (26.70, 40.40), (26.60, 40.20), (26.20, 40.05), (26.25, 40.32), (26.55, 40.60), (26.80, 40.65),
    (26.40, 40.62), (26.05, 40.73), (26.38, 40.95), (26.32, 41.25), (26.60, 41.40), (26.33, 41.72)]
MARMARA = [(26.68, 40.42), (27.00, 40.60), (27.50, 40.97), (28.00, 41.00), (28.60, 40.97), (28.98, 41.00),
           (29.08, 40.90), (29.30, 40.82), (29.90, 40.76), (29.40, 40.68), (29.10, 40.42), (28.88, 40.38),
           (28.30, 40.40), (27.95, 40.36), (27.75, 40.52), (27.40, 40.38), (26.90, 40.36)]
STRAITS = [[(29.06, 41.24), (29.05, 41.10), (29.00, 41.02)], [(26.20, 40.03), (26.40, 40.18), (26.68, 40.42)]]
LAKES = [
    [(42.28, 38.50), (42.60, 38.72), (42.90, 38.80), (43.33, 39.02), (43.42, 38.75), (43.30, 38.50), (43.00, 38.38),
     (42.65, 38.30), (42.40, 38.38)],                                                    # Van
    [(33.20, 39.10), (33.50, 39.05), (33.62, 38.70), (33.45, 38.58), (33.25, 38.75)],    # Tuz
    [(31.40, 37.85), (31.60, 37.80), (31.62, 37.60), (31.45, 37.62)],                    # Beyşehir
    [(30.80, 38.05), (30.90, 38.10), (30.93, 37.85), (30.84, 37.80)],                    # Eğirdir
]
BLACK_SEA = [(28.02, 41.98), (27.90, 42.50), (27.55, 42.50), (27.95, 43.10), (28.60, 43.60), (41.0, 43.60),
             (41.00, 43.00), (41.60, 42.40), (41.67, 42.15), (41.55, 41.52), (41.55, 40.60), (28.02, 40.60)]
WEST_SEA = [(26.05, 40.73), (25.50, 40.85), (24.90, 40.95), (24.40, 40.93), (23.90, 40.75), (23.95, 40.35),
            (23.70, 40.00), (23.35, 40.25), (23.30, 39.95), (22.95, 40.25), (22.90, 40.60), (22.60, 40.45),
            (22.60, 40.00), (22.90, 39.60), (23.20, 39.20), (22.95, 38.90), (23.50, 38.60), (24.10, 38.15),
            (24.05, 37.70), (23.10, 37.40), (22.70, 36.80), (22.40, 36.40), (21.0, 36.40), (21.0, 34.0),
            (35.70, 34.0), (35.85, 34.90), (35.78, 35.52), (35.92, 35.92)]
ISLANDS = [  # (polygon, Turkish?)
    ([(25.65, 40.16), (25.95, 40.22), (25.98, 40.12), (25.70, 40.10)], True),             # Gökçeada
    ([(26.05, 39.85), (26.10, 39.85), (26.10, 39.80), (26.02, 39.82)], True),             # Bozcaada
    ([(25.83, 39.10), (26.15, 39.38), (26.60, 39.30), (26.45, 38.97), (26.10, 39.07)], False),   # Lesbos
    ([(25.85, 38.55), (26.15, 38.60), (26.15, 38.25), (25.95, 38.20)], False),            # Chios
    ([(26.55, 37.78), (26.95, 37.80), (27.05, 37.70), (26.62, 37.68)], False),            # Samos
    ([(27.70, 36.45), (28.25, 36.45), (28.10, 35.88), (27.75, 36.10)], False),            # Rhodes
    ([(23.5, 35.55), (25.30, 35.45), (26.30, 35.30), (26.10, 35.00), (23.5, 35.20)], False),     # Crete
    ([(25.05, 40.00), (25.40, 39.98), (25.35, 39.80), (25.10, 39.82)], False),           # Lemnos
    ([(24.55, 40.75), (24.80, 40.78), (24.78, 40.58), (24.58, 40.60)], False),           # Thasos
    ([(25.45, 40.50), (25.65, 40.48), (25.60, 40.42), (25.45, 40.43)], False),           # Samothrace
    ([(22.85, 38.95), (23.40, 38.95), (24.20, 38.65), (24.60, 38.20), (24.40, 38.05), (23.70, 38.40),
      (23.10, 38.80)], False),                                                            # Euboea
    ([(32.30, 35.08), (32.90, 35.40), (34.08, 35.47), (34.60, 35.70), (33.90, 35.05), (33.60, 34.80),
      (32.90, 34.60), (32.40, 34.75)], False),                                            # Cyprus
]
RANGES = [  # mountain glyph chains (lon, lat) for relief
    [(29.0, 40.07), (29.3, 40.0)],                                                         # Uludağ
    [(29.5, 36.6), (30.2, 36.9), (30.6, 37.3), (31.4, 37.2), (32.2, 36.9), (33.0, 36.9), (33.8, 37.2), (34.6, 37.4),
     (35.3, 37.6), (36.0, 37.9), (36.8, 38.0), (37.8, 38.2), (38.8, 38.3), (40.0, 38.5), (41.5, 38.4), (42.6, 37.9),
     (43.6, 37.5)],                                                                        # Toros
    [(31.0, 40.7), (32.5, 41.1), (34.0, 41.2), (35.5, 40.9), (37.0, 40.6), (38.5, 40.6), (39.8, 40.6), (40.9, 40.8),
     (41.8, 41.0), (42.5, 40.9)],                                                          # Kuzey Anadolu
    [(41.0, 39.8), (42.0, 39.5), (43.2, 39.4), (44.3, 39.7)],                              # Doğu
    [(35.45, 38.53)],                                                                      # Erciyes
]
CITIES = [("İstanbul", 28.98, 41.01), ("Ankara", 32.86, 39.93), ("İzmir", 27.14, 38.42), ("Antalya", 30.71, 36.90),
          ("Konya", 32.48, 37.87), ("Bursa", 29.06, 40.19), ("Edirne", 26.56, 41.68), ("Mersin", 34.63, 36.81),
          ("Kayseri", 35.48, 38.73), ("Şanlıurfa", 38.79, 37.16), ("Diyarbakır", 40.23, 37.91), ("Van", 43.38, 38.50),
          ("Erzurum", 41.27, 39.90), ("Kars", 43.10, 40.60), ("Trabzon", 39.72, 41.00), ("Samsun", 36.33, 41.29),
          ("Artvin", 41.82, 41.18), ("Muğla", 28.36, 37.22), ("Sivas", 37.02, 39.75), ("Gaziantep", 37.38, 37.07)]
SEA_NAMES = [("KARADENİZ", 34.5, 42.75, 76), ("AKDENİZ", 31.6, 35.55, 76), ("EGE", 25.4, 38.4, 60),
             ("MARMARA", 28.1, 40.72, 30)]
NEIGHBOURS = [("BULGARİSTAN", 26.7, 42.55), ("YUNANİSTAN", 25.3, 41.25), ("GÜRCİSTAN", 43.4, 41.9),
              ("ERMENİSTAN", 44.9, 40.5), ("İRAN", 45.4, 38.5), ("IRAK", 43.6, 36.6), ("SURİYE", 39.0, 35.9),
              ("KIBRIS", 33.3, 35.15)]


def haversine(a, b):
    (lo1, la1), (lo2, la2) = a, b
    p1, p2 = math.radians(la1), math.radians(la2)
    dp, dl = p2 - p1, math.radians(lo2 - lo1)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(h))


def build_map(route_px):
    """The big parchment map (BW x BH), drawn once per worker."""
    img = Image.new("RGB", (BW, BH), OTHER)
    dr = ImageDraw.Draw(img)
    poly = lambda pts: [P(*p) for p in pts]
    # neighbours' relief hatch
    rng = np.random.default_rng(11)
    for _ in range(2600):
        x, y = rng.uniform(0, BW), rng.uniform(0, BH)
        dr.line((x, y, x + 14, y - 8), fill=(192, 178, 148), width=2)
    # seas with coastal ripples
    for sea in (BLACK_SEA, WEST_SEA):
        dr.polygon(poly(sea), fill=SEA)
    tk = poly(TURKEY)
    for w, c in ((64, (150, 190, 188)), (40, (138, 181, 181)), (18, (166, 200, 196))):
        dr.line(tk + [tk[0]], fill=c, width=w, joint="curve")
    for pts, own in ISLANDS:
        pp = poly(pts)
        dr.line(pp + [pp[0]], fill=(150, 190, 188), width=26, joint="curve")
    # land of Turkey
    mask = Image.new("L", (BW, BH), 0)
    ImageDraw.Draw(mask).polygon(tk, fill=255)
    for pts, own in ISLANDS:
        ImageDraw.Draw(mask if own else Image.new("L", (1, 1))).polygon(poly(pts), fill=255)
        if not own:
            dr.polygon(poly(pts), fill=OTHER, outline=INK)
    land = Image.new("RGB", (BW, BH), LAND)
    # relief: low-frequency noise darkens the land like hill shading
    n = Image.fromarray((rng.uniform(0, 1, (BH // 24 + 2, BW // 24 + 2)) * 255).astype(np.uint8))
    n = np.asarray(n.filter(ImageFilter.GaussianBlur(3)).resize((BW, BH), Image.BICUBIC), np.float32) / 255.0
    n = (n - n.mean()) / (n.std() + 1e-6)
    shade = (1.0 - 0.035 * n)[..., None]
    land = Image.fromarray(np.clip(np.asarray(land, np.float32) * shade, 0, 255).astype(np.uint8))
    img.paste(land, (0, 0), mask)
    dr = ImageDraw.Draw(img)
    dr.line(tk + [tk[0]], fill=INK, width=4, joint="curve")
    # inner seas, straits, lakes
    for w in (STRAITS[0], STRAITS[1]):
        dr.line(poly(w), fill=SEA, width=16, joint="curve")
    dr.polygon(poly(MARMARA), fill=SEA, outline=INK)
    pm = poly(MARMARA)
    dr.line(pm + [pm[0]], fill=INK, width=3, joint="curve")
    for lk in LAKES:
        pl = poly(lk)
        dr.polygon(pl, fill=SEA)
        dr.line(pl + [pl[0]], fill=INK, width=3, joint="curve")
    # mountain glyphs along the ranges
    for chain in RANGES:
        pts = [P(*p) for p in chain]
        if len(pts) == 1:
            pts = pts * 2
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            L = max(math.hypot(x1 - x0, y1 - y0), 1)
            for k in range(max(1, int(L / 46))):
                f = k / max(1, int(L / 46))
                x = x0 + (x1 - x0) * f + rng.uniform(-14, 14)
                y = y0 + (y1 - y0) * f + rng.uniform(-18, 18)
                s = rng.uniform(16, 26)
                dr.polygon([(x - s, y + s * 0.6), (x, y - s * 0.9), (x + s, y + s * 0.6)], fill=(214, 196, 158))
                dr.line([(x - s, y + s * 0.6), (x, y - s * 0.9), (x + s, y + s * 0.6)], fill=(120, 92, 60), width=3)
                dr.line([(x, y - s * 0.9), (x + s * 0.35, y + s * 0.6)], fill=(170, 140, 100), width=2)
    # graticule
    gf = R.font(R.F_UI, 22)
    for lon in range(25, 47):
        x = (lon - LON0) * S
        for y in range(0, BH, 24):
            dr.line((x, y, x, y + 10), fill=(120, 100, 70), width=1)
        for lat in (35.5, 38.5, 41.5):
            dr.text((x + 6, P(lon, lat)[1]), f"{lon}°D", font=gf, fill=(110, 88, 60))
    for lat in range(35, 44):
        y = (LAT1 - lat) * KY
        for x in range(0, BW, 24):
            dr.line((x, y, x + 10, y), fill=(120, 100, 70), width=1)
        for lon in (26.5, 31.5, 36.5, 41.5):
            dr.text((P(lon, lat)[0] + 6, y + 4), f"{lat}°K", font=gf, fill=(110, 88, 60))
    # planned route: faint dotted line
    for (x0, y0), (x1, y1) in zip(route_px, route_px[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        for k in range(int(L / 18)):
            f = k * 18 / max(L, 1)
            x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
            dr.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(150, 110, 80))
    # labels
    for name, lon, lat, size in SEA_NAMES:
        f = R.font(R.F_IT, size)
        txt = " ".join(name)
        dr.text(P(lon, lat), txt, font=f, fill=(70, 110, 116), anchor="mm")
    for name, lon, lat in NEIGHBOURS:
        dr.text(P(lon, lat), " ".join(name), font=R.font(R.F_UI, 34), fill=(150, 130, 100), anchor="mm")
    cf = R.font(R.F_UI, 30)
    for name, lon, lat in CITIES:
        x, y = P(lon, lat)
        dr.ellipse((x - 8, y - 8, x + 8, y + 8), fill=(255, 250, 235), outline=INK, width=3)
        dr.text((x + 14, y - 2), name, font=cf, fill=INK, anchor="lm", stroke_width=3, stroke_fill=(240, 228, 196))
    # paper grain
    g = rng.normal(0, 1, (BH // 3, BW // 3)).astype(np.float32)
    g = np.asarray(Image.fromarray(np.clip(128 + g * 22, 0, 255).astype(np.uint8)).resize((BW, BH), Image.BILINEAR),
                   np.float32)
    arr = np.asarray(img, np.float32) * (1 + (g[..., None] - 128) / 128 * 0.05)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


class Mechanic:
    subtitles = False

    def __init__(self, scene):
        self.s = scene
        self.j = scene.spec["journey"]
        segs = scene.spec["segments"]
        self.km = np.array([s["depth"] for s in segs], np.float64)
        self.lon = np.array([s["lon"] for s in segs], np.float64)
        self.lat = np.array([s["lat"] for s in segs], np.float64)
        route = []
        for s in segs:
            p = P(s["lon"], s["lat"])
            if not route or route[-1] != p:
                route.append(p)
        self.route = route
        self.big = build_map(route)
        self.cr = [b for b in scene.blocks if b["kind"] == "creature"]
        self.pin_xy = self._pin_layout()
        self.ports = {}
        mx0, my0 = P(MINI[0], MINI[3])
        mx1, my1 = P(MINI[1], MINI[2])
        self.mo = (mx0, my0)
        ms = 540 / (mx1 - mx0)
        self.ms = ms
        self.mini = self.big.crop((int(mx0), int(my0), int(mx1), int(my1))).resize((540, int((my1 - my0) * ms)),
                                                                                  Image.LANCZOS)
        self.cols = [tuple(c) for c in self.j.get("zone_colors", [])] or [GOLD] * len(self.j["zones"])
        xx = np.linspace(-1, 1, R.W, dtype=np.float32)[None, :]
        yy = np.linspace(-1, 1, R.H, dtype=np.float32)[:, None]
        self.vign = np.clip(1.08 - 0.22 * (xx ** 2 + yy ** 2), 0.7, 1.0)[..., None]
        self.n_stops = sum(1 for s in segs if s["type"] in ("creature", "landmark"))

    # ------------------------------------------------------------ geometry
    def pos(self, d):
        """km travelled -> (lon, lat) along the stops."""
        k = int(np.searchsorted(self.km, d, side="right")) - 1
        k = min(max(k, 0), len(self.km) - 1)
        nxt = next((n for n in range(k + 1, len(self.km)) if self.km[n] > self.km[k]), None)
        if nxt is None or d <= self.km[k]:
            return self.lon[k], self.lat[k]
        f = (d - self.km[k]) / (self.km[nxt] - self.km[k])
        f = min(max(f, 0.0), 1.0)
        return self.lon[k] + (self.lon[nxt] - self.lon[k]) * f, self.lat[k] + (self.lat[nxt] - self.lat[k]) * f

    def cam(self, d):
        x, y = P(*self.pos(d))
        cx = min(max(x - AX, 0), BW - R.W)
        cy = min(max(y - AY, 0), BH - R.H)
        return cx, cy

    def region(self, d):
        zones = self.j["zones"]
        for k, (a, b, name) in enumerate(zones):
            if a <= d < b or k == len(zones) - 1:
                return k, name
        return 0, zones[0][2]

    def _pin_layout(self):
        """Pins sit at their place; neighbours that would overlap are pushed around in a ring."""
        out, placed = {}, []
        for b in self.cr:
            s = b["seg"]
            x, y = P(s["lon"], s["lat"])
            x += s.get("pin_dx", 0)
            y += s.get("pin_dy", 0)
            k = 0
            while any(math.hypot(x - px, y - py) < 84 for px, py in placed) and k < 24:
                a = k * 2.4
                x = P(s["lon"], s["lat"])[0] + math.cos(a) * (70 + 10 * k)
                y = P(s["lon"], s["lat"])[1] + math.sin(a) * (70 + 10 * k)
                k += 1
            placed.append((x, y))
            out[b["i"]] = (x, y)
        return out

    # ------------------------------------------------------------ background: the moving map
    def background(self, d, t, b):
        if b["kind"] == "end":
            d = self.km[-1]
        cx, cy = self.cam(d)
        ix, iy = int(round(cx)), int(round(cy))
        crop = self.big.crop((ix, iy, ix + R.W, iy + R.H))
        arr = np.asarray(crop, np.float32) * self.vign
        if b["kind"] == "end":
            arr *= 0.45
        return arr

    # ------------------------------------------------------------ overlays on the map
    def portrait(self, i, size):
        k = (i, size)
        if k not in self.ports:
            m = self.s.photos.get(f"{i:02d}")[0]
            seg = self.s.spec["segments"][i]
            im = Image.open(self.s.doc / "photos" / m["file"]).convert("RGB")
            cx, cy = seg.get("pcx", 0.5), seg.get("pcy", 0.5)
            c = min(im.size) * seg.get("pz", 0.8)
            x0 = min(max(im.width * cx - c / 2, 0), im.width - c)
            y0 = min(max(im.height * cy - c / 2, 0), im.height - c)
            im = im.resize((size, size), Image.LANCZOS, box=(x0, y0, x0 + c, y0 + c)).convert("RGBA")
            mask = Image.new("L", (size, size), 0)
            ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
            im.putalpha(mask)
            self.ports[k] = im
        return self.ports[k]

    def trail(self, img, d, cx, cy):
        dr = ImageDraw.Draw(img)
        pts = []
        for k in range(len(self.km)):
            if self.km[k] <= d:
                p = P(self.lon[k], self.lat[k])
                if not pts or pts[-1] != p:
                    pts.append(p)
        cur = P(*self.pos(d))
        if not pts or pts[-1] != cur:
            pts.append(cur)
        pts = [(x - cx, y - cy) for x, y in pts]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if max(x0, x1) < -50 or min(x0, x1) > R.W + 50 or max(y0, y1) < -50 or min(y0, y1) > R.H + 50:
                continue
            L = math.hypot(x1 - x0, y1 - y0)
            if L < 1:
                continue
            ux, uy = (x1 - x0) / L, (y1 - y0) / L
            s = 0.0
            while s < L:
                e = min(s + 22, L)
                dr.line((x0 + ux * s, y0 + uy * s, x0 + ux * e, y0 + uy * e), fill=REDC, width=7)
                s += 34
        return cur[0] - cx, cur[1] - cy

    def pins(self, img, cur, upto, cx, cy, show_cur):
        for b in self.cr:
            i = b["i"]
            if i > upto or (i == cur and not show_cur):
                continue
            x, y = self.pin_xy[i]
            x, y = x - cx, y - cy
            on = i == cur
            r = 52 if on else 30
            if x < -r or x > R.W + r or y < -r or y > R.H + r:
                continue
            dr = ImageDraw.Draw(img)
            dr.polygon([(x - 10, y + r - 4), (x + 10, y + r - 4), (x, y + r + 16)], fill=GOLD if on else (250, 244, 228))
            dr.ellipse((x - r - 5, y - r - 5, x + r + 5, y + r + 5), fill=GOLD if on else (250, 244, 228),
                       outline=INK, width=2)
            img.paste(self.portrait(i, 2 * r), (int(x - r), int(y - r)), self.portrait(i, 2 * r))
            if on:
                name = R.tr_upper(b["seg"].get("short", b["seg"]["name"]))
                tag = self.s.text_img(("ptag", name), lambda: self._tag(name, GOLD, (30, 20, 10)))
                self.s.paste(img, tag, (int(x - tag.width / 2), int(y + r + 20)), 1.0)

    def _tag(self, txt, bg, fg, size=30):
        f = R.font(R.F_ANTON, size)
        w = int(ImageDraw.Draw(Image.new("L", (1, 1))).textlength(txt, font=f)) + 36
        im = Image.new("RGBA", (w, size + 22), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, w - 1, size + 21), 12, fill=bg + (245,), outline=INK + (255,), width=2)
        dr.text((w / 2, (size + 22) / 2), txt, font=f, fill=fg, anchor="mm")
        return im

    def explorer(self, img, x, y, t):
        dr = ImageDraw.Draw(img)
        for k in range(2):
            ph = (t * 0.8 + k * 0.5) % 1.0
            r = 14 + ph * 46
            a = int(200 * (1 - ph))
            ov = Image.new("RGBA", (int(2 * r + 8), int(2 * r + 8)), (0, 0, 0, 0))
            ImageDraw.Draw(ov).ellipse((4, 4, 4 + 2 * r, 4 + 2 * r), outline=REDC + (a,), width=4)
            img.paste(ov, (int(x - r - 4), int(y - r - 4)), ov)
        dr.ellipse((x - 15, y - 15, x + 15, y + 15), fill=REDC, outline=(255, 250, 235), width=4)
        dr.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 250, 235))

    # ------------------------------------------------------------ travel log (top right) and mini map
    def log_panel(self, d, stop):
        k, name = self.region(d)
        lon, lat = self.pos(d)
        key = ("log", int(round(d)), k, stop, round(lon, 2), round(lat, 2))
        return self.s.text_img(key, lambda: self._log(d, k, name, stop, lon, lat))

    def _log(self, d, k, name, stop, lon, lat):
        im = Image.new("RGBA", (760, 200), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, 759, 199), 20, fill=(40, 28, 18, 228), outline=GOLD + (220,), width=3)
        dr.rounded_rectangle((8, 8, 751, 191), 15, outline=GOLD + (90,), width=1)
        dr.text((28, 22), "KUŞ UÇUŞU YOL", font=R.font(R.F_UI, 24), fill=GOLD)
        dr.text((26, 46), R.fmt_num(round(d), 0) + " km", font=R.font(R.F_ANTON, 74), fill=(250, 240, 220))
        c = self.cols[k % len(self.cols)]
        dr.text((420, 22), "BÖLGE", font=R.font(R.F_UI, 24), fill=GOLD)
        f = R.font(R.F_ANTON, 50)
        txt = R.tr_upper(name)
        while dr.textlength(txt, font=f) > 310 and f.size > 28:
            f = R.font(R.F_ANTON, f.size - 2)
        dr.rounded_rectangle((414, 54, 424 + dr.textlength(txt, font=f) + 20, 118), 12, fill=c + (255,))
        dr.text((434, 86), txt, font=f, fill="white", anchor="lm")
        coord = f"{R.fmt_num(lat, 2)}° K   {R.fmt_num(lon, 2)}° D"
        dr.text((28, 170), coord, font=R.font(R.F_UI, 24), fill=(215, 200, 170), anchor="lm")
        dr.text((734, 170), f"DURAK {stop} / {self.n_stops}" if stop else "YOLA ÇIKIYORUZ",
                font=R.font(R.F_UI, 24), fill=(215, 200, 170), anchor="rm")
        return im

    def minimap(self, img, d, cx, cy, upto):
        key = ("mini", upto)
        base = self.s.text_img(key, lambda: self._mini(upto))
        ox, oy = 1350, 790
        self.s.paste(img, base, (ox - 14, oy - 46), 1.0)
        ms = self.ms
        dr = ImageDraw.Draw(img)
        x, y = P(*self.pos(d))
        bx0, by0, bx1, by1 = ox, oy, ox + self.mini.width, oy + self.mini.height
        ox, oy = ox - self.mo[0] * ms, oy - self.mo[1] * ms
        r = (max(ox + cx * ms, bx0), max(oy + cy * ms, by0), min(ox + (cx + R.W) * ms, bx1), min(oy + (cy + R.H) * ms, by1))
        if r[2] > r[0] and r[3] > r[1]:
            dr.rectangle(r, outline=(250, 240, 220), width=2)
        dr.ellipse((ox + x * ms - 7, oy + y * ms - 7, ox + x * ms + 7, oy + y * ms + 7), fill=REDC,
                   outline=(255, 250, 235), width=2)

    def _mini(self, upto):
        mw, mh = self.mini.size
        im = Image.new("RGBA", (mw + 28, mh + 60), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, mw + 27, mh + 59), 16, fill=(40, 28, 18, 228), outline=GOLD + (220,), width=3)
        dr.text((18, 23), "ROTA", font=R.font(R.F_ANTON, 28), fill=GOLD, anchor="lm")
        dr.text((mw + 10, 23), "BATIDAN DOĞUYA", font=R.font(R.F_UI, 20), fill=(215, 200, 170), anchor="rm")
        im.paste(self.mini, (14, 46))
        ms = self.ms
        mo = (14 - self.mo[0] * ms, 46 - self.mo[1] * ms)
        pts = [(mo[0] + x * ms, mo[1] + y * ms) for x, y in self.route]
        dr.line(pts, fill=(120, 90, 60), width=2)
        done = []
        for k in range(len(self.km)):
            if k <= upto:
                p = P(self.lon[k], self.lat[k])
                done.append((mo[0] + p[0] * ms, mo[1] + p[1] * ms))
        if len(done) > 1:
            dr.line(done, fill=REDC, width=4, joint="curve")
        for b in self.cr:
            if b["i"] <= upto:
                x, y = self.pin_xy[b["i"]]
                dr.ellipse((mo[0] + x * ms - 3, mo[1] + y * ms - 3, mo[0] + x * ms + 3, mo[1] + y * ms + 3), fill=GOLD)
        return im

    # ------------------------------------------------------------ panels in the card area
    def header(self, img, b, a):
        seg = b["seg"]
        place = seg.get("place")
        if not place:
            return
        k, name = self.region(seg["depth"])
        im = self.s.text_img(("hdr", place, k), lambda: self._header(place, k))
        self.s.paste(img, im, (R.CARD[0], R.CARD[1] - 100), a)

    def _header(self, place, k):
        im = Image.new("RGBA", (R.CARD[2], 84), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        f = R.font(R.F_ANTON, 48)
        txt = R.tr_upper(place)
        w = dr.textlength(txt, font=f)
        c = self.cols[k % len(self.cols)]
        dr.rounded_rectangle((0, 6, w + 92, 78), 16, fill=(40, 28, 18, 230), outline=c + (255,), width=3)
        # map pin icon
        dr.ellipse((18, 20, 50, 52), fill=c)
        dr.polygon([(21, 44), (47, 44), (34, 68)], fill=c)
        dr.ellipse((28, 30, 40, 42), fill=(40, 28, 18))
        dr.text((64, 42), txt, font=f, fill=(250, 240, 220), anchor="lm")
        return im

    def zone_panel(self, seg):
        return self.s.text_img(("zp", seg["name"]), lambda: self._zone_panel(seg))

    def _zone_panel(self, seg):
        cw, ch = R.CARD[2], R.CARD[3]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        zones = self.j["zones"]
        k = next((n for n, z in enumerate(zones) if z[2] == seg["name"]), 0)
        c = self.cols[k % len(self.cols)]
        dr.rounded_rectangle((20, 20, cw - 20, ch - 20), 30, fill=(40, 28, 18, 225), outline=c + (255,), width=5)
        dr.rounded_rectangle((34, 34, cw - 34, ch - 34), 24, outline=GOLD + (110,), width=2)
        dr.text((cw / 2, 100), f"BÖLGE {k + 1} / {len(zones)}", font=R.font(R.F_UI, 40), fill=c, anchor="mm")
        f = R.font(R.F_ANTON, 150)
        name = seg["name"]
        while dr.textlength(name, font=f) > cw - 120:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((cw / 2 + 5, 245 + 6), name, font=f, fill=(0, 0, 0, 160), anchor="mm")
        dr.text((cw / 2, 245), name, font=f, fill=(250, 240, 220), anchor="mm")
        dr.text((cw / 2, 370), seg["range"], font=R.font(R.F_UI, 46), fill=GOLD, anchor="mm")
        x0, y0, w = cw / 2 - 350, 440, 700
        n = len(zones)
        for q in range(n):
            cc = self.cols[q % len(self.cols)]
            dr.rounded_rectangle((x0 + q * w / n + 4, y0, x0 + (q + 1) * w / n - 4, y0 + 24), 8,
                                 fill=cc + (255 if q == k else 70,))
        dr.text((x0, y0 + 50), "BATI", font=R.font(R.F_UI, 24), fill=(215, 200, 170), anchor="lm")
        dr.text((x0 + w, y0 + 50), "DOĞU", font=R.font(R.F_UI, 24), fill=(215, 200, 170), anchor="rm")
        return im

    def landmark_panel(self, seg):
        return self.s.text_img(("lp", seg["name"]), lambda: self._landmark_panel(seg))

    def _landmark_panel(self, seg):
        cw, ch = R.CARD[2], R.CARD[3]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((50, 40, cw - 50, ch - 40), 24, fill=(246, 236, 210, 240), outline=INK + (255,), width=4)
        for x in range(70, cw - 70, 26):            # ticket perforation
            dr.ellipse((x, ch - 132, x + 8, ch - 124), fill=INK + (120,))
        dr.text((90, 92), seg.get("tag", "DURAK"), font=R.font(R.F_ANTON, 46), fill=REDC, anchor="lm")
        dr.text((cw - 90, 92), f"{R.fmt_num(seg['lat'], 2)}° K · {R.fmt_num(seg['lon'], 2)}° D",
                font=R.font(R.F_UI, 28), fill=INK, anchor="rm")
        f = R.font(R.F_ANTON, 170)
        while dr.textlength(seg["value"], font=f) > cw - 470:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text(((cw - 230) / 2, ch / 2 - 10), seg["value"], font=f, fill=INK, anchor="mm")
        f2 = R.font(R.F_UI, 50)
        name = R.tr_upper(seg["name"])
        while dr.textlength(name, font=f2) > cw - 200:
            f2 = R.font(R.F_UI, f2.size - 2)
        dr.text((cw / 2, ch - 82), name, font=f2, fill=INK, anchor="mm")
        # passport stamp
        st = Image.new("RGBA", (230, 230), (0, 0, 0, 0))
        sd = ImageDraw.Draw(st)
        sd.ellipse((8, 8, 222, 222), outline=REDC + (200,), width=6)
        sd.ellipse((26, 26, 204, 204), outline=REDC + (160,), width=2)
        sd.text((115, 92), "TÜRKİYE", font=R.font(R.F_ANTON, 34), fill=REDC + (200,), anchor="mm")
        sd.text((115, 140), "VAHŞİ ROTA", font=R.font(R.F_UI, 26), fill=REDC + (200,), anchor="mm")
        st = st.rotate(-14, resample=Image.BICUBIC)
        im.alpha_composite(st, (cw - 320, ch // 2 - 150))
        return im

    def travel_banner(self, nxt_seg, dist):
        key = ("tb", nxt_seg.get("place"), int(dist))
        return self.s.text_img(key, lambda: self._travel(nxt_seg, dist))

    def _travel(self, seg, dist):
        im = Image.new("RGBA", (900, 210), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, 899, 209), 26, fill=(40, 28, 18, 220), outline=GOLD + (220,), width=3)
        dr.text((450, 46), "SIRADAKİ DURAK", font=R.font(R.F_UI, 32), fill=GOLD, anchor="mm")
        f = R.font(R.F_ANTON, 76)
        txt = R.tr_upper(seg.get("place", ""))
        while dr.textlength(txt, font=f) > 840:
            f = R.font(R.F_ANTON, f.size - 4)
        dr.text((450, 116), txt, font=f, fill=(250, 240, 220), anchor="mm")
        dr.text((450, 178), f"+{R.fmt_num(round(dist), 0)} km", font=R.font(R.F_UI, 32), fill=(215, 200, 170),
                anchor="mm")
        return im

    # ------------------------------------------------------------ subtitles (centred under the card)
    def sub(self, text):
        return self.s.text_img(("esub", text), lambda: self._sub(text))

    def _sub(self, text):
        maxw = 1060
        tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
        for size in (40, 37, 34, 31):
            f = R.font(R.F_ROBOTO, size)
            lines, cur = [], ""
            for w in text.split():
                nxt = (cur + " " + w).strip()
                if tmp.textlength(nxt, font=f) > maxw and cur:
                    lines.append(cur)
                    cur = w
                else:
                    cur = nxt
            lines.append(cur)
            if len(lines) <= 2 or size == 31:
                break
        step = int(size * 1.3)
        im = Image.new("RGBA", (maxw + 60, step * len(lines) + 24), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, im.width - 1, im.height - 1), 18, fill=(30, 20, 12, 170))
        for k, l in enumerate(lines):
            dr.text((im.width / 2, 12 + step * k + step / 2), l, font=f, fill="white", anchor="mm",
                    stroke_width=3, stroke_fill=(0, 0, 0, 230))
        return im

    def subtitle(self, img, t, b):
        if "subs" not in b:
            return
        vt = t - b["voice"]
        for s0, s1, txt in b["subs"]:
            if s0 - 0.05 <= vt <= s1 + 0.25:
                im = self.sub(txt)
                cx = R.CARD[0] + R.CARD[2] // 2
                self.s.paste(img, im, (cx - im.width // 2, 905 - im.height // 2), 1.0)
                break

    # ------------------------------------------------------------ frame
    def draw(self, img, t, b, lt, default):
        k = b["kind"]
        if k == "end":
            default()
            return
        d = R.depth_at(b, t, self.j)
        cx, cy = self.cam(d)
        cx, cy = int(round(cx)), int(round(cy))
        i = b.get("i", -1)
        if k == "outro":
            i = 10 ** 6
        upto = i if k != "travel" else i - 1
        show_cur = k == "creature" and lt > 0.3
        px, py = self.trail(img, d, cx, cy)
        self.explorer(img, px, py, t)
        self.pins(img, i if k == "creature" else None, upto, cx, cy, show_cur)
        alpha = R.ease(lt / 0.6) * R.ease((b["dur"] - lt) / 0.6)
        if k in ("creature", "intro", "outro"):
            default()
            if k == "creature":
                self.header(img, b, alpha)
        elif k == "landmark":
            self.s.paste(img, self.landmark_panel(b["seg"]), (R.CARD[0], R.CARD[1]), alpha)
            self.header(img, b, alpha)
        elif k == "zone":
            self.s.paste(img, self.zone_panel(b["seg"]), (R.CARD[0], R.CARD[1]), alpha)
        elif k == "travel":
            seg = self.s.spec["segments"][b["i"]]
            if seg["type"] != "zone":
                ta = R.ease(lt / 0.5) * R.ease((b["dur"] - lt) / 0.5)
                tb = self.travel_banner(seg, b["d1"] - b["d0"])
                self.s.paste(img, tb, (R.CARD[0] + (R.CARD[2] - tb.width) // 2, R.CARD[1] + 180), ta)
        stop = sum(1 for bb in self.s.blocks if bb["kind"] in ("creature", "landmark") and bb.get("i", -1) <= upto)
        pa = 1.0 if t > R.COLD_OPEN + 1.2 else R.ease((t - R.COLD_OPEN) / 1.2)
        self.s.paste(img, self.log_panel(d, stop), (1132, 32), pa)
        self.minimap(img, d, cx, cy, upto if k != "outro" else len(self.km))
        self.subtitle(img, t, b)
