"""Flyway globe: a migration documentary told with three travel instruments.

- Top right: a mechanical ODOMETER ("GÖÇ YOLU") whose digit wheels roll as the journey distance grows (log scale, 1 km to
  100.000 km), with a red tenths wheel like a real car odometer.
- Middle right: a slowly turning GLOBE (lit sphere, rotating meridians, glowing stopover dots) wrapped in orbit rings. Every
  40.075 km (the equator) fills one ring; a little bird flies at the head of the trail. Under it: how many times around
  the Earth and how many marathons the distance equals.
- Bottom right: an airport-style SPLIT-FLAP "GÖÇ PANOSU": every animal's route (FROM → TO) flips in letter by letter,
  the newest on top.
- Background: a dark ocean chart with drifting wind / current streamlines (like a wind map) that flow faster and shift
  from teal to gold as the migrations get longer.

script.json:
  "mechanic": "flyway_globe",
  "journey": {"meter": false, "scale": "log", "min": 1, "max": 100000, "unit": "km", "zones": [[1, 10, "KISA YOL"], ...],
              "card": [40, 100, 1180, 664], "sub_cx": 960, "range_label": "GÖÇ YOLU", ...}
  creature segments: "depth" = migration distance in km (ascending), "range" = label on the card, "route" = "ARKTİK → ANTARKTİKA".
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import doc_render as R

EQUATOR = 40075.0
MARATHON = 42.195
GX, GY, GR = 1568, 384, 102            # globe centre / radius
RING0, RING_STEP = GR + 24, 18         # orbit rings
LAPCOL = [(255, 196, 70), (255, 120, 80), (240, 80, 170)]
ZCOL = [(90, 220, 200), (110, 190, 255), (170, 150, 255), (255, 190, 80), (255, 110, 120)]
OD_X, OD_Y = 1250, 34                  # odometer panel
WHEEL_W, WHEEL_H, N_INT = 60, 76, 6
BD_X, BD_Y, BD_W, BD_ROW, BD_ROWS = 1250, 636, 640, 58, 3
FLAP = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"
BG0, BG1 = np.array([6, 34, 40], np.float32), np.array([20, 14, 44], np.float32)


def u_of(d, j):
    return R.to_unit(max(d, j.get("min", 1)), j)


class Mechanic:
    def __init__(self, scene):
        self.s = scene
        self.j = scene.spec["journey"]
        self.zones = self.j["zones"]
        self.cr = [b for b in scene.blocks if b["kind"] == "creature"]
        self.thumbs = {}
        self.globes = {}
        rng = np.random.default_rng(29)
        n = 900
        # streamline particles: each follows y = y0 + A sin(k x + ph) while drifting right (analytic in t: shard-safe)
        self.px0 = rng.uniform(0, R.W, n).astype(np.float32)
        self.py0 = rng.uniform(0, R.H, n).astype(np.float32)
        self.pk = rng.uniform(0.002, 0.006, n).astype(np.float32)
        self.pa = rng.uniform(20, 70, n).astype(np.float32)
        self.pph = rng.uniform(0, 6.28, n).astype(np.float32)
        self.pv = rng.uniform(0.6, 1.4, n).astype(np.float32)
        self.pb = rng.uniform(0.35, 1.0, n).astype(np.float32)
        # faint chart contours (isobaths) drawn once
        ct = Image.new("L", (R.W, R.H), 0)
        dr = ImageDraw.Draw(ct)
        for k in range(9):
            pts = []
            base = 80 + k * 120
            for x in range(-20, R.W + 40, 40):
                pts.append((x, base + 40 * math.sin(x / 260 + k * 1.7) + 22 * math.sin(x / 97 + k)))
            dr.line(pts, fill=26, width=2)
        for x in range(0, R.W, 160):                       # chart grid
            dr.line((x, 0, x, R.H), fill=12, width=1)
        for y in range(0, R.H, 160):
            dr.line((0, y, R.W, y), fill=12, width=1)
        self.chart = (np.asarray(ct.filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255.0)[..., None]
        # odometer digit strip (0..9,0) cached once
        f = R.font(R.F_ANTON, 64)
        strip = Image.new("RGBA", (WHEEL_W, WHEEL_H * 11), (0, 0, 0, 0))
        d2 = ImageDraw.Draw(strip)
        for k in range(11):
            d2.text((WHEEL_W / 2, WHEEL_H * k + WHEEL_H / 2), str(k % 10), font=f, fill=(245, 245, 240), anchor="mm")
        self.strip = strip
        rstrip = Image.new("RGBA", (WHEEL_W, WHEEL_H * 11), (0, 0, 0, 0))
        d3 = ImageDraw.Draw(rstrip)
        for k in range(11):
            d3.text((WHEEL_W / 2, WHEEL_H * k + WHEEL_H / 2), str(k % 10), font=f, fill=(255, 235, 225), anchor="mm")
        self.rstrip = rstrip

    # ------------------------------------------------------------------ helpers
    def zone_index(self, d):
        for k, (a, b, _) in enumerate(self.zones):
            if d < b:
                return k
        return len(self.zones) - 1

    def u(self, d):
        return u_of(d, self.j)

    # ------------------------------------------------------------------ background: ocean chart + wind streamlines
    def background(self, d, t, b):
        u = 0.0 if b["kind"] == "cold" else self.u(d)
        c = BG0 + (BG1 - BG0) * u
        top, bot = c * 1.45, c * 0.6
        v = self.s.vert[..., None]
        frame = top[None, None, :] * (1 - v) + bot[None, None, :] * v
        frame = frame + self.chart * (np.array([120, 200, 210], np.float32) * (1 - u) + np.array([170, 150, 230], np.float32) * u)
        frame = np.array(np.broadcast_to(frame, (R.H, R.W, 3)), dtype=np.float32)
        speed = 40 + 160 * u
        col = np.array([110, 230, 220], np.float32) * (1 - u) + np.array([255, 205, 110], np.float32) * u
        for k in range(6):                                  # short trail behind every particle
            tt = t - k * 0.07
            x = (self.px0 + tt * speed * self.pv) % R.W
            y = self.py0 + self.pa * np.sin(self.pk * x + self.pph + tt * 0.15)
            y = np.mod(y, R.H)
            xi, yi = x.astype(np.int32), y.astype(np.int32)
            ok = (xi >= 0) & (xi < R.W - 1) & (yi >= 0) & (yi < R.H - 1)
            amp = (self.pb[ok] * (1 - k / 6.0) * 0.85)[:, None] * col[None, :]
            np.add.at(frame, (yi[ok], xi[ok]), amp)
            np.add.at(frame, (yi[ok], xi[ok] + 1), amp * 0.6)
        return frame * self.s.vign

    # ------------------------------------------------------------------ odometer
    def odo_panel(self):
        return self.s.text_img("odo_panel", self._odo_panel)

    def _odo_panel(self):
        w = N_INT * (WHEEL_W + 6) + 20 + WHEEL_W + 120
        im = Image.new("RGBA", (w + 40, WHEEL_H + 66), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, im.width - 1, im.height - 1), 20, fill=(4, 10, 16, 200), outline=(255, 196, 70, 120), width=2)
        dr.text((22, 26), "GÖÇ YOLU", font=R.font(R.F_UI, 28), fill=(255, 196, 70), anchor="lm")
        dr.text((im.width - 22, 26), "KİLOMETRE SAYACI", font=R.font(R.F_UI, 20), fill=(150, 175, 185), anchor="rm")
        x = 20
        for k in range(N_INT + 1):
            if k == N_INT:
                x += 20
            fill = (120, 24, 24, 255) if k == N_INT else (24, 28, 32, 255)
            dr.rounded_rectangle((x, 50, x + WHEEL_W, 50 + WHEEL_H), 8, fill=fill, outline=(90, 100, 110, 255), width=2)
            x += WHEEL_W + 6
        dr.text((x + 14, 50 + WHEEL_H / 2), "KM", font=R.font(R.F_ANTON, 48), fill=(230, 235, 240), anchor="lm")
        dr.ellipse((20 + N_INT * (WHEEL_W + 6) + 4, 50 + WHEEL_H - 16, 20 + N_INT * (WHEEL_W + 6) + 12, 50 + WHEEL_H - 8),
                   fill=(230, 235, 240))
        return im

    def odometer(self, img, d):
        panel = self.odo_panel()
        img.paste(panel, (OD_X, OD_Y), panel)
        v = d * 10.0                                         # tenths
        lead = len(str(int(d))) if d >= 1 else 1
        x = OD_X + 20
        for k in range(N_INT + 1):
            if k == N_INT:
                x += 20
            p = N_INT - k                                    # place in tenths: 10^p
            q = v / (10 ** p)
            digit = math.floor(q) % 10
            if p == 0:
                roll = q - math.floor(q)
            else:
                low = (v % (10 ** p)) / (10 ** p) * 10      # 0..10 inside the lower wheel's cycle
                roll = min(max(low - 9.0, 0.0), 1.0)
            off = int((digit + roll) * WHEEL_H)
            st = self.rstrip if p == 0 else self.strip
            cell = st.crop((0, off, WHEEL_W, off + WHEEL_H))
            if p >= 1 and (N_INT - k) > lead:                # leading zeros are dim
                cell = cell.copy()
                cell.putalpha(cell.getchannel("A").point(lambda a: a // 4))
            img.paste(cell, (x, OD_Y + 50), cell)
            x += WHEEL_W + 6
        # wheel glass shading
        sh = self.s.text_img("odo_glass", self._odo_glass)
        img.paste(sh, (OD_X + 20, OD_Y + 50), sh)

    def _odo_glass(self):
        w = N_INT * (WHEEL_W + 6) + 20 + WHEEL_W
        a = np.zeros((WHEEL_H, w, 4), np.uint8)
        y = np.linspace(-1, 1, WHEEL_H)
        a[..., 3] = (np.abs(y) ** 2.2 * 190)[:, None].astype(np.uint8)
        return Image.fromarray(a, "RGBA")

    # ------------------------------------------------------------------ globe
    def globe(self, ang):
        q = int(ang) % 360 // 2
        if q not in self.globes:
            self.globes[q] = self._globe(q * 2)
        return self.globes[q]

    def _globe(self, ang):
        S = 2
        size = (GR + 8) * 2 * S
        c = size / 2
        r = GR * S
        yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
        nx, ny = (xx - c) / r, (yy - c) / r
        rr = nx ** 2 + ny ** 2
        inside = rr <= 1
        nz = np.sqrt(np.clip(1 - rr, 0, 1))
        light = np.clip(-0.45 * nx - 0.55 * ny + 0.7 * nz, 0, 1)
        base = np.array([18, 70, 92], np.float32)
        hi = np.array([70, 170, 185], np.float32)
        rgb = base[None, None, :] + (hi - base)[None, None, :] * light[..., None]
        rgb = rgb * (0.55 + 0.45 * nz[..., None])
        alpha = np.where(inside, 255, 0).astype(np.uint8)
        im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), alpha]), "RGBA")
        dr = ImageDraw.Draw(im)
        # parallels
        for lat in (-60, -30, 0, 30, 60):
            ry = math.sin(math.radians(lat)) * r
            rx = math.cos(math.radians(lat)) * r
            col = (255, 196, 70, 150) if lat == 0 else (190, 235, 240, 70)
            dr.ellipse((c - rx, c - ry - 0.18 * rx, c + rx, c - ry + 0.18 * rx), outline=col, width=2 * S)
        # meridians (only the near half is drawn bright)
        for m in range(0, 180, 30):
            a = math.radians(m + ang)
            rx = abs(math.sin(a)) * r
            dr.ellipse((c - rx, c - r, c + rx, c + r), outline=(190, 235, 240, 60), width=2 * S)
        # stopover dots on the front face
        rng = np.random.default_rng(5)
        for _ in range(16):
            lon, lat = rng.uniform(0, 360), rng.uniform(-65, 70)
            a = math.radians(lon + ang)
            z = math.cos(math.radians(lat)) * math.cos(a)
            if z <= 0.05:
                continue
            x = c + math.cos(math.radians(lat)) * math.sin(a) * r
            y = c - math.sin(math.radians(lat)) * r
            rad = (3 + 3 * z) * S
            dr.ellipse((x - rad * 2, y - rad * 2, x + rad * 2, y + rad * 2), fill=(255, 200, 110, int(45 * z)))
            dr.ellipse((x - rad, y - rad, x + rad, y + rad), fill=(255, 225, 150, int(230 * z)))
        # rim glow
        rim = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(rim).ellipse((c - r - 3 * S, c - r - 3 * S, c + r + 3 * S, c + r + 3 * S), outline=(120, 230, 240, 120), width=5 * S)
        rim = rim.filter(ImageFilter.GaussianBlur(4 * S))
        rim.alpha_composite(im)
        return rim.resize((size // S, size // S), Image.LANCZOS)

    def rings(self, img, d, t):
        dr = ImageDraw.Draw(img, "RGBA")
        laps = d / EQUATOR
        for k in range(3):
            rad = RING0 + k * RING_STEP
            box = (GX - rad, GY - rad, GX + rad, GY + rad)
            dr.arc(box, 0, 360, fill=(255, 255, 255, 34), width=6)
            f = min(max(laps - k, 0.0), 1.0)
            if f > 0:
                dr.arc(box, -90, -90 + 360 * f, fill=LAPCOL[k] + (255,), width=8)
        # bird at the head of the trail
        k = min(int(laps), 2)
        f = min(laps - k, 1.0)
        rad = RING0 + k * RING_STEP
        a = math.radians(-90 + 360 * f)
        hx, hy = GX + rad * math.cos(a), GY + rad * math.sin(a)
        tx, ty = -math.sin(a), math.cos(a)                    # tangent (clockwise)
        nx, ny = math.cos(a), math.sin(a)
        flap = 0.55 + 0.45 * math.sin(t * 9.0)
        s = 22
        pts = [(hx + tx * s * 0.9, hy + ty * s * 0.9),
               (hx - tx * s * 0.5 + nx * s * flap, hy - ty * s * 0.5 + ny * s * flap),
               (hx - tx * s * 0.1, hy - ty * s * 0.1),
               (hx - tx * s * 0.5 - nx * s * flap, hy - ty * s * 0.5 - ny * s * flap)]
        dr.ellipse((hx - 24, hy - 24, hx + 24, hy + 24), fill=(255, 220, 140, 70))
        dr.ellipse((hx - 14, hy - 14, hx + 14, hy + 14), fill=(255, 230, 170, 90))
        dr.polygon(pts, fill=(255, 250, 235, 255))

    def globe_stats(self, d):
        laps = d / EQUATOR
        if laps < 0.01:
            lt = "%" + R.fmt_num(laps * 100, 3 if laps < 0.0001 else 2)
        elif laps < 1:
            lt = "%" + R.fmt_num(laps * 100, 1)
        else:
            lt = R.fmt_num(laps, 2) + " TUR"
        m = d / MARATHON
        mt = R.fmt_num(m, 1 if m < 10 else 0)
        return self.s.text_img(("gs", lt, mt), lambda: self._globe_stats(lt, mt))

    def _globe_stats(self, lt, mt):
        im = Image.new("RGBA", (640, 74), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        for k, (lab, val) in enumerate((("DÜNYA ÇEVRESİ", lt), ("KAÇ MARATON?", mt))):
            x0 = k * 326
            dr.rounded_rectangle((x0, 0, x0 + 314, 73), 16, fill=(4, 10, 16, 185), outline=(255, 255, 255, 40), width=2)
            dr.text((x0 + 157, 19), lab, font=R.font(R.F_UI, 22), fill=(150, 190, 200), anchor="mm")
            dr.text((x0 + 157, 50), val, font=R.font(R.F_ANTON, 38), fill=(255, 210, 120) if k == 0 else "white", anchor="mm")
        return im

    # ------------------------------------------------------------------ split-flap board
    def thumb(self, i):
        if i not in self.thumbs:
            key = self.s.photos[f"{i:02d}"][0]["file"][:-4]
            im = Image.open(self.s.doc / "photos" / f"{key}.jpg").convert("RGB")
            c = min(im.size)
            im = im.crop(((im.width - c) // 2, (im.height - c) // 2, (im.width + c) // 2, (im.height + c) // 2))
            sz = BD_ROW - 10
            im = im.resize((sz * 2, sz * 2), Image.LANCZOS)
            m = Image.new("L", (sz * 2, sz * 2), 0)
            ImageDraw.Draw(m).rounded_rectangle((0, 0, sz * 2 - 1, sz * 2 - 1), 14, fill=255)
            im.putalpha(m)
            self.thumbs[i] = im.resize((sz, sz), Image.LANCZOS)
        return self.thumbs[i]

    def board(self, img, now, lt, show_now):
        rows = [b for b in self.cr if b["i"] < now or (b["i"] == now and show_now)][::-1][:BD_ROWS]
        settle = 0.5 + 0.05 * 26 + 0.3
        flipping = show_now and rows and rows[0]["i"] == now and lt < settle
        q = int(lt * 15) if flipping else -1
        key = ("bd", tuple(b["i"] for b in rows), q)
        im = self.s.text_img(key, lambda: self._board(rows, now, lt if flipping else 99.0))
        img.paste(im, (BD_X, BD_Y), im)

    def _board(self, rows, now, lt):
        im = Image.new("RGBA", (BD_W, 40 + BD_ROWS * BD_ROW + 10), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, BD_W - 1, im.height - 1), 16, fill=(10, 12, 14, 215), outline=(255, 196, 70, 90), width=2)
        dr.text((18, 21), "GÖÇ PANOSU", font=R.font(R.F_UI, 24), fill=(255, 196, 70), anchor="lm")
        done = sum(1 for b in self.cr if b["i"] <= now)
        dr.text((BD_W - 18, 21), f"ROTA {done} / {len(self.cr)}", font=R.font(R.F_UI, 20), fill=(150, 175, 185), anchor="rm")
        fc = R.font(R.F_UI, 21)
        fn = R.font(R.F_UI, 17)
        cw, chh = 17, 26
        for k, b in enumerate(rows):
            y = 40 + k * BD_ROW
            cur = b["i"] == now
            th = self.thumb(b["i"])
            im.alpha_composite(th, (12, y + 5))
            dr.text((74, y + 13), R.tr_upper(b["seg"]["name"])[:30], font=fn, fill=(255, 210, 120) if cur else (160, 170, 175), anchor="lm")
            route = R.tr_upper(b["seg"].get("route", ""))[:22]
            x0 = 74
            for c_i, ch in enumerate(route):
                cx = x0 + c_i * (cw + 2)
                dr.rectangle((cx, y + 26, cx + cw, y + 26 + chh), fill=(30, 32, 36))
                dr.line((cx, y + 26 + chh // 2, cx + cw, y + 26 + chh // 2), fill=(8, 8, 10), width=1)
                shown = ch
                if cur and ch != " " and lt < 0.5 + 0.05 * c_i:
                    h = (int(lt * 15) * 31 + c_i * 17) % len(FLAP)
                    shown = FLAP[h]
                dr.text((cx + cw / 2, y + 26 + chh / 2), shown, font=fc, fill=(245, 240, 225), anchor="mm")
            km = self.s.fmt_pos(b["seg"]["depth"])
            dr.text((BD_W - 16, y + 39), km, font=R.font(R.F_ANTON, 26), fill=(255, 210, 120) if cur else "white", anchor="rm")
        return im

    # ------------------------------------------------------------------ card-area panels
    def zone_panel(self, seg):
        return self.s.text_img(("zp", seg["name"]), lambda: self._zone_panel(seg))

    def _zone_panel(self, seg):
        cw, ch = R.CARD[2], R.CARD[3]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        zk = self.zone_index(seg["depth"] * 1.0001)
        col = ZCOL[zk % len(ZCOL)]
        dr.rounded_rectangle((30, 40, cw - 30, ch - 40), 30, fill=(4, 10, 16, 150), outline=col + (150,), width=3)
        dr.text((cw / 2, ch * 0.25), f"GÖÇ KUŞAĞI {zk + 1} / {len(self.zones)}", font=R.font(R.F_UI, 38), fill=col, anchor="mm")
        f = R.font(R.F_ANTON, 150)
        while dr.textlength(seg["name"], font=f) > cw - 120:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((cw / 2 + 4, ch * 0.5 + 5), seg["name"], font=f, fill=(0, 0, 0, 150), anchor="mm")
        dr.text((cw / 2, ch * 0.5), seg["name"], font=f, fill="white", anchor="mm")
        # dashed flight path with arrow
        y = ch * 0.69
        for x in range(160, cw - 190, 34):
            dr.line((x, y, x + 18, y), fill=col + (255,), width=6)
        dr.polygon([(cw - 190, y - 16), (cw - 150, y), (cw - 190, y + 16)], fill=col + (255,))
        dr.text((cw / 2, ch * 0.82), seg["range"], font=R.font(R.F_UI, 46), fill=(225, 232, 240), anchor="mm")
        return im

    def landmark_panel(self, seg):
        return self.s.text_img(("lp", seg["name"]), lambda: self._landmark_panel(seg))

    def _landmark_panel(self, seg):
        cw, ch = R.CARD[2], R.CARD[3]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((40, 60, cw - 40, ch - 60), 30, fill=(4, 10, 16, 175), outline=(255, 196, 70, 150), width=3)
        # ticket notch look
        for yy in (60, ch - 60):
            dr.ellipse((cw * 0.7 - 22, yy - 22, cw * 0.7 + 22, yy + 22), fill=(0, 0, 0, 0))
        for y in range(90, ch - 90, 26):
            dr.line((cw * 0.7, y, cw * 0.7, y + 12), fill=(255, 196, 70, 120), width=3)
        dr.text((cw * 0.35, 140), "MESAFE KIYASI", font=R.font(R.F_UI, 34), fill=(255, 196, 70), anchor="mm")
        f = R.font(R.F_ANTON, 150)
        while dr.textlength(seg["value"], font=f) > cw * 0.62:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((cw * 0.35, ch / 2 + 10), seg["value"], font=f, fill="white", anchor="mm")
        f2 = R.font(R.F_UI, 44)
        name = R.tr_upper(seg["name"])
        while dr.textlength(name, font=f2) > cw * 0.62:
            f2 = R.font(R.F_UI, f2.size - 2)
        dr.text((cw * 0.35, ch - 140), name, font=f2, fill=(220, 230, 240), anchor="mm")
        # right stub: how many equator laps
        laps = seg["depth"] / EQUATOR
        dr.text((cw * 0.85, ch / 2 - 60), "DÜNYA", font=R.font(R.F_UI, 30), fill=(150, 190, 200), anchor="mm")
        dr.text((cw * 0.85, ch / 2 - 24), "ÇEVRESİNİN", font=R.font(R.F_UI, 30), fill=(150, 190, 200), anchor="mm")
        pct = laps * 100
        val = "%" + R.fmt_num(pct, 0 if pct >= 10 else (1 if pct >= 1 else 2))
        dr.text((cw * 0.85, ch / 2 + 40), val, font=R.font(R.F_ANTON, 64), fill=(255, 210, 120), anchor="mm")
        return im

    def travel_tag(self, d):
        txt = self.s.fmt_pos(d)
        return self.s.text_img(("tt", txt), lambda: self._travel_tag(txt))

    def _travel_tag(self, txt):
        cw, ch = R.CARD[2], R.CARD[3]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        f = R.font(R.F_ANTON, 150)
        dr.text((cw / 2 + 5, ch / 2 + 6), txt, font=f, fill=(0, 0, 0, 140), anchor="mm")
        dr.text((cw / 2, ch / 2), txt, font=f, fill=(255, 225, 160), anchor="mm")
        dr.text((cw / 2, ch / 2 + 120), "YOLA DEVAM", font=R.font(R.F_UI, 40), fill=(180, 220, 225), anchor="mm")
        return im

    # ------------------------------------------------------------------ frame
    def draw(self, img, t, b, lt, default):
        k = b["kind"]
        if k == "end":
            default()
            return
        d = R.depth_at(b, t, self.j)
        alpha = R.ease(lt / 0.6) * R.ease((b["dur"] - lt) / 0.6)
        if k in ("creature", "intro", "outro"):
            default()
        elif k == "landmark":
            if self.s.photos.get(f"{b['i']:02d}"):
                default()
            else:
                self.s.paste(img, self.landmark_panel(b["seg"]), (R.CARD[0], R.CARD[1]), alpha)
        elif k == "zone":
            self.s.paste(img, self.zone_panel(b["seg"]), (R.CARD[0], R.CARD[1]), alpha)
        elif k == "travel" and b["dur"] >= 3.0:
            a = math.sin(math.pi * min(1.0, lt / b["dur"])) * 0.85
            self.s.paste(img, self.travel_tag(d), (R.CARD[0], R.CARD[1]), a)
        # instruments
        self.odometer(img, d)
        g = self.globe(t * 8.0)
        img.paste(g, (GX - g.width // 2, GY - g.height // 2), g)
        self.rings(img, d, t)
        gs = self.globe_stats(d)
        img.paste(gs, (BD_X, GY + RING0 + 2 * RING_STEP + 12), gs)
        now = b.get("i", -1)
        show = k == "creature"
        self.board(img, now if show else now - 0.5, lt, show)
