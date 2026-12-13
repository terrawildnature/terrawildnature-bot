"""Strength tower: a fairground "test your strength" machine built for bite force. Every animal bites a steel jaw sensor
on the right; the jaws slam shut with sparks, and a glowing puck shoots up a tall graduated tower (log scale, newtons)
towards a brass bell at the top that only the strongest bite of all time can ring. Next to the tower a riveted readout
shows the force in newtons and its weight equivalent in kilograms, the current league, and a stamped "REKOR TABLOSU"
of the strongest bites so far. The background is a dark riveted workshop whose furnace glow and sparks grow hotter
with the force; every league has its own colour.

script.json:
  "mechanic": "strength_tower",
  "journey": {"meter": false, "scale": "log", "min": 300, "max": 200000, "unit": "N",
              "zones": [[300, 1000, "İNSAN LİGİ"], ...], "card": [40, 110, 1120, 630], "sub_cx": 960, ...}
  creature / landmark segments: "depth" = bite force in newtons (ascending), "range" = force label on the card.
  landmark segments without photos get a "KIYAS" plate; "kg" on any segment overrides the kilogram line.
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import doc_render as R

ZCOL = [(70, 205, 185), (250, 185, 60), (245, 105, 40), (215, 45, 95)]
TX = 1300                  # tower centre x
TY0, TY1 = 150, 835        # scale top (max) and bottom (min)
TW = 44                    # track width
PX, PY, PW = 1400, 112, 486   # right panel
JAW_Y, JAW_H = 372, 196    # jaw sensor box
LB_Y, ROW, ROWS = 592, 58, 4
BITE0, BITE1 = 0.35, 0.62  # jaws close between these seconds of a creature block
G = 9.80665


def u_of(d, j):
    return R.to_unit(max(d, j.get("min", 300)), j)


def kg_txt(n):
    return R.fmt_num(round(n / G)) + " KG"


def short(v):
    if v >= 1000:
        k = v / 1000
        return (R.fmt_num(k, 0) if k == int(k) else R.fmt_num(k, 1)) + " BİN"
    return R.fmt_num(v)


class Mechanic:
    def __init__(self, scene):
        self.s = scene
        self.j = scene.spec["journey"]
        self.zones = self.j["zones"]
        self.cr = [b for b in scene.blocks if b["kind"] == "creature"]
        self.thumbs = {}
        rng = np.random.default_rng(7)
        # brushed steel: horizontal streak noise + diagonal plates + rivets, computed once
        n = rng.normal(0, 1, (R.H, R.W // 8)).astype(np.float32)
        n = np.asarray(Image.fromarray(((n * 20) + 128).clip(0, 255).astype(np.uint8)).resize((R.W, R.H), Image.BILINEAR),
                       np.float32) / 255.0 - 0.5
        plate = Image.new("L", (R.W, R.H), 0)
        dr = ImageDraw.Draw(plate)
        for x in range(-R.H, R.W, 320):
            dr.line((x, R.H, x + R.H, 0), fill=60, width=3)
        for y in range(60, R.H, 240):
            for x in range(60, R.W, 240):
                dr.ellipse((x - 6, y - 6, x + 6, y + 6), fill=150)
        plate = np.asarray(plate.filter(ImageFilter.GaussianBlur(1.5)), np.float32) / 255.0
        self.tex = (n * 0.35 + plate * 0.5)[..., None]
        yy = np.linspace(0, 1, R.H, dtype=np.float32)[:, None]
        xx = np.linspace(0, 1, R.W, dtype=np.float32)[None, :]
        self.glow = (np.clip((yy - 0.35) / 0.65, 0, 1) ** 2 * np.exp(-((xx - 0.68) ** 2) / 0.18))[..., None]
        self.sparks = rng.uniform(0, 1, (90, 4))   # x, phase, speed, size

    # ------------------------------------------------------------------ helpers
    def zone_index(self, d):
        for k, (a, b, _) in enumerate(self.zones):
            if d < b:
                return k
        return len(self.zones) - 1

    def ty(self, u):
        return TY1 - (TY1 - TY0) * u

    def bite(self, b, lt):
        """0 open .. 1 closed jaws."""
        if b["kind"] != "creature":
            return 0.0
        if lt < BITE0:
            return 0.0
        if lt < BITE1:
            return R.ease((lt - BITE0) / (BITE1 - BITE0)) ** 2
        if lt > b["dur"] - 0.9:
            return 1 - R.ease((lt - (b["dur"] - 0.9)) / 0.7)
        return 1.0

    def shown_force(self, b, t, lt):
        """Force on the tower: during a creature block the puck shoots from the previous value when the jaws bite."""
        d = R.depth_at(b, t, self.j)
        if b["kind"] == "creature":
            prev = max([c["seg"]["depth"] for c in self.cr if c["i"] < b["i"]] or [self.j["min"]])
            u0, u1 = u_of(prev, self.j), u_of(d, self.j)
            x = (lt - BITE1) / 0.9
            if x <= 0:
                return u0
            over = 0.035 * math.sin(min(x, 3) * 5.5) * math.exp(-x * 2.2) if x > 0.6 else 0
            return min(u0 + (u1 - u0) * R.ease(min(x / 0.6, 1)) + over, 1.0)
        return u_of(d, self.j)

    # ------------------------------------------------------------------ background
    def background(self, d, t, b):
        u = u_of(d, self.j) if b["kind"] != "cold" else 0.0
        zk = self.zone_index(d)
        base = np.array([22, 24, 30], np.float32) * (1 - 0.3 * u) + np.array([34, 18, 16], np.float32) * (0.3 * u)
        v = self.s.vert[..., None]
        frame = base[None, None, :] * (1.15 - 0.5 * v) + self.tex * 46
        col = np.array(ZCOL[zk], np.float32)
        heat = 0.25 + 0.75 * u
        if b["kind"] == "creature":
            lt = t - b["t0"]
            if BITE1 <= lt < BITE1 + 0.5:   # impact flash
                heat += 0.9 * (1 - (lt - BITE1) / 0.5)
        frame = frame + self.glow * col * (0.55 * heat)
        return frame * self.s.vign

    def draw_sparks(self, img, t, u, burst):
        dr = ImageDraw.Draw(img)
        n = int(20 + 70 * u)
        for k in range(n):
            x0, ph, sp, sz = self.sparks[k]
            y = (1 - ((t * (0.05 + 0.1 * sp) + ph) % 1.0)) * R.H
            x = 1180 + x0 * 740 + math.sin(t * 2 + ph * 9) * 14
            a = int(110 * (1 - y / R.H) + 40)
            r = 1 + sz * 2
            dr.ellipse((x - r, y - r, x + r, y + r), fill=(255, 170 + int(60 * sz), 80, a))
        if burst > 0:   # sparks from the jaw sensor
            cx, cy = PX + PW / 2, JAW_Y + JAW_H / 2
            for k in range(26):
                ang = k * 2.4 + 0.3
                r0 = 30 + (1 - burst) * 190 * (0.5 + self.sparks[k][2])
                r1 = r0 + 26 * burst
                dr.line((cx + math.cos(ang) * r0, cy + math.sin(ang) * r0 * 0.6, cx + math.cos(ang) * r1, cy + math.sin(ang) * r1 * 0.6),
                        fill=(255, 220, 120, int(255 * burst)), width=3)

    # ------------------------------------------------------------------ tower
    def tower(self, zk):
        return self.s.text_img(("tower", zk), lambda: self._tower(zk))

    def _tower(self, zk):
        S = 2
        im = Image.new("RGBA", (R.W * S, R.H * S), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        x0, x1 = (TX - TW // 2) * S, (TX + TW // 2) * S
        # frame and base
        dr.rounded_rectangle(((TX - 110) * S, (TY0 - 60) * S, (TX + 40) * S, (TY1 + 30) * S), 22 * S, fill=(10, 11, 14, 200),
                             outline=(255, 255, 255, 40), width=2 * S)
        dr.rounded_rectangle((x0, (TY0 - 6) * S, x1, (TY1 + 6) * S), 20 * S, fill=(30, 32, 38, 255), outline=(150, 155, 165, 255), width=3 * S)
        # league bands on the left edge of the track
        for k, (a, b, _) in enumerate(self.zones):
            ya, yb = self.ty(u_of(a, self.j)), self.ty(u_of(b, self.j))
            col = ZCOL[k % len(ZCOL)]
            dr.rectangle((x0 - 14 * S, yb * S, x0 - 6 * S, ya * S), fill=col + (255 if k == zk else 120,))
        # ticks
        for v in (300, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000, 200000):
            y = self.ty(u_of(v, self.j)) * S
            major = str(v)[0] == "1" or v == 300
            dr.line((x0 + 4 * S, y, x1 - 4 * S, y), fill=(255, 255, 255, 150 if major else 70), width=(3 if major else 2) * S)
            dr.text((x0 - 24 * S, y), short(v), font=R.font(R.F_UI, (24 if major else 20) * S), fill=(225, 230, 238, 235 if major else 150),
                    anchor="rm")
        dr.text(((TX - 35) * S, (TY1 + 2) * S), "", font=R.font(R.F_UI, 10 * S))
        im = im.resize((R.W, R.H), Image.LANCZOS)
        return im

    def bell(self, ring, t):
        k = round(ring, 1)
        im = self.s.text_img(("bell", k), lambda: self._bell(k))
        if ring > 0.05:   # shake
            return im, int(math.sin(t * 40) * 6 * ring)
        return im, 0

    def _bell(self, ring):
        im = Image.new("RGBA", (220, 130), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        c = (110, 110, 110) if ring < 0.05 else (255, 205, 80)
        if ring > 0.05:
            for r in (64, 80, 96):
                dr.arc((110 - r, 62 - r * 0.7, 110 + r, 62 + r * 0.7), 200, 340, fill=(255, 220, 120, int(200 * ring)), width=4)
        dr.pieslice((60, 22, 160, 122), 180, 360, fill=c + (255,))
        dr.rectangle((60, 70, 160, 80), fill=c + (255,))
        dr.ellipse((101, 76, 119, 94), fill=(60, 60, 60, 255))
        dr.rectangle((104, 8, 116, 24), fill=(90, 90, 95, 255))
        return im

    def puck(self, img, u, zk, hot):
        y = self.ty(u)
        col = ZCOL[zk]
        glow = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(glow).ellipse((30, 30, 130, 130), fill=col + (int(120 + 100 * hot),))
        glow = glow.filter(ImageFilter.GaussianBlur(16))
        img.paste(glow, (TX - 80, int(y) - 80), glow)
        dr = ImageDraw.Draw(img)
        dr.rounded_rectangle((TX - 34, y - 15, TX + 34, y + 15), 12, fill=(250, 250, 250), outline=col, width=5)
        dr.line((TX - 18, y, TX + 18, y), fill=col, width=4)
        # tag with the value on the right of the tower
        return y

    # ------------------------------------------------------------------ readout
    def readout(self, d, zk, seg):
        txt = self.s.fmt_pos(d)
        kg = seg.get("kg") if seg else None
        return self.s.text_img(("ro", txt, zk, kg), lambda: self._readout(txt, d, zk, kg))

    def _readout(self, txt, d, zk, kg):
        im = Image.new("RGBA", (PW, 240), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        col = ZCOL[zk]
        dr.rounded_rectangle((0, 0, PW - 1, 239), 20, fill=(10, 11, 14, 215), outline=(255, 255, 255, 45), width=2)
        for x in (16, PW - 16):
            for y in (16, 223):
                dr.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(120, 125, 135, 255))
        dr.text((PW / 2, 36), "ISIRIK KUVVETİ", font=R.font(R.F_UI, 28), fill=(200, 205, 215), anchor="mm")
        f = R.font(R.F_ANTON, 92)
        while dr.textlength(txt, font=f) > PW - 50:
            f = R.font(R.F_ANTON, f.size - 4)
        dr.text((PW / 2, 108), txt, font=f, fill="white", anchor="mm")
        line = "≈ " + (kg or kg_txt(d)) + " AĞIRLIK"
        dr.text((PW / 2, 170), line, font=R.font(R.F_UI, 30), fill=col, anchor="mm")
        name = self.zones[zk][2]
        f2 = R.font(R.F_UI, 24)
        tw = dr.textlength(name, font=f2)
        dr.rounded_rectangle((PW / 2 - tw / 2 - 18, 196, PW / 2 + tw / 2 + 18, 230), 17, fill=col + (255,))
        dr.text((PW / 2, 213), name, font=f2, fill=(15, 15, 18), anchor="mm")
        return im

    # ------------------------------------------------------------------ jaw sensor
    def jaws(self, closed, label):
        k = round(closed, 2)
        return self.s.text_img(("jaws", k, label), lambda: self._jaws(k, label))

    def _jaws(self, closed, label):
        im = Image.new("RGBA", (PW, JAW_H), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, PW - 1, JAW_H - 1), 20, fill=(10, 11, 14, 200), outline=(255, 255, 255, 45), width=2)
        dr.text((22, 24), "ÇENE SENSÖRÜ", font=R.font(R.F_UI, 24), fill=(200, 205, 215), anchor="lm")
        dr.text((PW - 22, 24), label, font=R.font(R.F_UI, 24), fill=(255, 210, 90) if closed > 0.9 else (140, 145, 155), anchor="rm")
        cx, cy = PW / 2 + 30, 120
        gap = 26 * (1 - closed) + 10
        # sensor block
        dr.rounded_rectangle((cx - 120, cy - 12, cx + 120, cy + 12), 6, fill=(255, 200, 50, 255), outline=(40, 30, 0, 255), width=2)
        for x in range(int(cx - 110), int(cx + 110), 22):
            dr.line((x, cy - 12, x + 10, cy + 12), fill=(40, 30, 0, 200), width=3)
        dr.rectangle((cx - 200, cy - 4, cx - 120, cy + 4), fill=(90, 95, 105, 255))   # cable
        dr.ellipse((cx - 214, cy - 12, cx - 190, cy + 12), fill=(90, 95, 105, 255))
        # upper and lower jaw: steel bars with white fangs biting towards the sensor
        for sgn in (-1, 1):
            yb = cy + sgn * (gap + 24)
            dr.rounded_rectangle((cx - 150, yb - 12, cx + 150, yb + 12), 10, fill=(70, 74, 84, 255), outline=(160, 165, 175, 255), width=3)
            edge = yb - sgn * 12
            for k in range(7):
                x = cx - 138 + k * 40
                h = 18 if k in (0, 6) else 13
                dr.polygon([(x, edge), (x + 36, edge), (x + 18, edge - sgn * h)], fill=(245, 242, 230, 255))
        return im

    # ------------------------------------------------------------------ records
    def thumb(self, i, sz):
        if (i, sz) not in self.thumbs:
            key = self.s.photos[f"{i:02d}"][0]["file"][:-4]
            im = Image.open(self.s.doc / "photos" / f"{key}.jpg").convert("RGB")
            c = min(im.size)
            im = im.crop(((im.width - c) // 2, (im.height - c) // 2, (im.width + c) // 2, (im.height + c) // 2))
            im = im.resize((sz * 2, sz * 2), Image.LANCZOS)
            m = Image.new("L", (sz * 2, sz * 2), 0)
            ImageDraw.Draw(m).ellipse((0, 0, sz * 2 - 1, sz * 2 - 1), fill=255)
            im.putalpha(m)
            self.thumbs[(i, sz)] = im.resize((sz, sz), Image.LANCZOS)
        return self.thumbs[(i, sz)]

    def records(self, now, show):
        return self.s.text_img(("rec", now, show), lambda: self._records(now, show))

    def _records(self, now, show):
        h = 52 + ROWS * ROW + 12
        im = Image.new("RGBA", (PW, h), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, PW - 1, h - 1), 20, fill=(10, 11, 14, 205), outline=(255, 255, 255, 45), width=2)
        done = [b for b in self.cr if b["i"] < now or (b["i"] == now and show)]
        dr.text((22, 28), "REKOR TABLOSU", font=R.font(R.F_UI, 26), fill=(255, 210, 90), anchor="lm")
        dr.text((PW - 22, 28), f"{len(done)} / {len(self.cr)}", font=R.font(R.F_UI, 22), fill=(160, 165, 175), anchor="rm")
        rows = sorted(done, key=lambda b: -b["seg"]["depth"])[:ROWS]
        lead_before = max([b["seg"]["depth"] for b in self.cr if b["i"] < now] or [0])
        for k, b in enumerate(rows):
            y = 52 + k * ROW
            cur = b["i"] == now
            zk = self.zone_index(b["seg"]["depth"])
            col = ZCOL[zk]
            dr.rounded_rectangle((12, y + 3, PW - 13, y + ROW - 3), 12, fill=(255, 255, 255, 38 if cur else 16))
            dr.rectangle((12, y + 3, 20, y + ROW - 3), fill=col + (255,))
            dr.text((44, y + ROW / 2), str(k + 1), font=R.font(R.F_ANTON, 32), fill=(255, 210, 90) if k == 0 else (190, 195, 205), anchor="mm")
            th = self.thumb(b["i"], ROW - 12)
            im.alpha_composite(th, (66, y + 6))
            name = R.tr_upper(b["seg"]["name"])
            f = R.font(R.F_UI, 24)
            while dr.textlength(name, font=f) > 220 and f.size > 15:
                f = R.font(R.F_UI, f.size - 1)
            dr.text((126, y + ROW / 2), name, font=f, fill="white", anchor="lm")
            dr.text((PW - 24, y + ROW / 2), self.s.fmt_pos(b["seg"]["depth"]), font=R.font(R.F_ANTON, 30), fill=col, anchor="rm")
            if cur and k == 0 and b["seg"]["depth"] > lead_before and len(done) > 1:
                f2 = R.font(R.F_UI, 19)
                tw = dr.textlength("YENİ REKOR", font=f2)
                dr.rounded_rectangle((210, 14, 210 + tw + 22, 42), 10, fill=(230, 50, 40, 255))
                dr.text((221, 28), "YENİ REKOR", font=f2, fill="white", anchor="lm")
        return im

    # ------------------------------------------------------------------ card-area panels
    def zone_panel(self, seg):
        return self.s.text_img(("zp", seg["name"]), lambda: self._zone_panel(seg))

    def _zone_panel(self, seg):
        cw, ch = R.CARD[2], R.CARD[3]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        zk = self.zone_index(seg["depth"] + 1e-6)
        col = ZCOL[zk]
        dr.rounded_rectangle((60, 60, cw - 60, ch - 60), 28, fill=(10, 11, 14, 190), outline=col + (200,), width=4)
        dr.text((cw / 2, ch * 0.25), f"LİG {zk + 1} / {len(self.zones)}", font=R.font(R.F_UI, 40), fill=col, anchor="mm")
        f = R.font(R.F_ANTON, 150)
        while dr.textlength(seg["name"], font=f) > cw - 180:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((cw / 2 + 4, ch * 0.48 + 5), seg["name"], font=f, fill=(0, 0, 0, 160), anchor="mm")
        dr.text((cw / 2, ch * 0.48), seg["name"], font=f, fill="white", anchor="mm")
        # a row of fangs as divider
        for k in range(15):
            x = cw / 2 - 300 + k * 40
            dr.polygon([(x, ch * 0.66), (x + 32, ch * 0.66), (x + 16, ch * 0.66 + 26)], fill=col + (255,))
        dr.text((cw / 2, ch * 0.80), seg["range"], font=R.font(R.F_UI, 48), fill=(230, 232, 238), anchor="mm")
        return im

    def landmark_panel(self, seg):
        return self.s.text_img(("lp", seg["name"]), lambda: self._landmark_panel(seg))

    def _landmark_panel(self, seg):
        cw, ch = R.CARD[2], R.CARD[3]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        col = ZCOL[self.zone_index(seg["depth"])]
        dr.rounded_rectangle((60, 50, cw - 60, ch - 50), 28, fill=(238, 232, 214, 245))
        dr.rounded_rectangle((76, 66, cw - 76, ch - 66), 20, outline=(40, 36, 30, 255), width=3)
        dr.rectangle((76, 66, cw - 76, 140), fill=col + (255,))
        dr.text((cw / 2, 103), "KIYAS", font=R.font(R.F_ANTON, 52), fill=(20, 18, 16), anchor="mm")
        f = R.font(R.F_ANTON, 170)
        while dr.textlength(seg["value"], font=f) > cw - 220:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((cw / 2, ch * 0.47), seg["value"], font=f, fill=(25, 22, 20), anchor="mm")
        dr.text((cw / 2, ch * 0.66), "≈ " + (seg.get("kg") or kg_txt(seg["depth"])) + " AĞIRLIK", font=R.font(R.F_UI, 40),
                fill=(120, 60, 30), anchor="mm")
        name = R.tr_upper(seg["name"])
        f2 = R.font(R.F_UI, 50)
        while dr.textlength(name, font=f2) > cw - 220:
            f2 = R.font(R.F_UI, f2.size - 2)
        dr.text((cw / 2, ch * 0.82), name, font=f2, fill=(25, 22, 20), anchor="mm")
        return im

    # ------------------------------------------------------------------ frame
    def draw(self, img, t, b, lt, default):
        k = b["kind"]
        if k == "end":
            default()
            return
        d = R.depth_at(b, t, self.j)
        seg = b.get("seg")
        alpha = R.ease(lt / 0.6) * R.ease((b["dur"] - lt) / 0.6)
        if k in ("creature", "intro", "outro"):
            default()
        elif k == "landmark":
            if self.s.photos.get(f"{b['i']:02d}"):
                default()
            else:
                self.s.paste(img, self.landmark_panel(seg), (R.CARD[0], R.CARD[1]), alpha)
        elif k == "zone":
            self.s.paste(img, self.zone_panel(seg), (R.CARD[0], R.CARD[1]), alpha)
        u = self.shown_force(b, t, lt)
        zk = self.zone_index(R.from_unit(u, self.j))
        closed = self.bite(b, lt)
        burst = max(0.0, 1 - (lt - BITE1) / 0.6) if k == "creature" and lt >= BITE1 else 0.0
        self.draw_sparks(img, t, u, burst)
        tw = self.tower(zk)
        img.paste(tw, (0, 0), tw)
        ring = 0.0
        if u > 0.97:
            ring = min(1.0, (u - 0.97) / 0.02) * (0.6 + 0.4 * abs(math.sin(t * 3)))
        bl, dx = self.bell(ring, t)
        img.paste(bl, (TX - 110 + dx, TY0 - 140), bl)
        self.puck(img, u, zk, burst)
        ro = self.readout(R.from_unit(u, self.j) if k == "creature" else d, zk, seg if k in ("creature", "landmark") else None)
        img.paste(ro, (PX, PY), ro)
        label = "ISIRIYOR!" if closed > 0.9 else ("HAZIR" if k == "creature" else "BEKLİYOR")
        jw = self.jaws(closed, label)
        shake = int(math.sin(t * 50) * 4) if k == "creature" and BITE1 <= lt < BITE1 + 0.4 else 0
        img.paste(jw, (PX + shake, JAW_Y), jw)
        now = b.get("i", -1)
        show = k == "creature" and lt >= BITE1 + 0.6
        rec = self.records(now if k == "creature" else now + 0.5, show)
        img.paste(rec, (PX, LB_Y), rec)
