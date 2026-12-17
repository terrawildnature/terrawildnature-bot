"""Aquarium hall: "the strangest animals of Turkey's seas" shown as a visit to a public aquarium.

The whole film is a walk through a dark aquarium with three halls (zone segments):
- Background: the inside of a big tank: water that is tinted by the hall (murky teal, turquoise, indigo), moving
  caustic light ripples from the surface, soft light shafts, a sandy floor and columns of rising bubbles.
- The photo card is an aquarium TANK: thick dark frame with rivets, a glowing lamp strip on top, glass glare, bubbles
  rising inside the glass and a small "TANK 05" plate.
- Left: the cream acrylic AQUARIUM LABEL found next to every real tank: hall band, "TANK 05 / 11", name, latin,
  class and habitat, and three facts that slide in one by one (the verified numbers of the segment's "facts").
- Under it the TANK WALL: one mini tank per animal (6 + 5). Unvisited tanks are dark water with a "?" fish; every
  animal we meet moves into its mini tank as a portrait, the open one glows.
- Halls (zone) open with a navy direction sign "SALON n / 3 ➜" in the tank; landmarks are cream "KIYAS" info boards.

script.json:
  "mechanic": "aquarium_hall",
  "journey": {"meter": false, "card": [764, 104, 1116, 628], "sub_cx": 960, ...}; every segment "depth": 0
  creature: "facts": [[label, value] x3], "cls", optional "portrait": [cx, cy]
  zone: "range" = hall subtitle; landmark: "value", optional "tag".
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import doc_render as R

WATER = [np.array([10, 50, 54], np.float32), np.array([6, 54, 88], np.float32), np.array([26, 26, 78], np.float32)]
ACC = [(255, 196, 84), (96, 232, 255), (255, 128, 158)]
CREAM, INK = (242, 238, 226), (16, 30, 44)
LX, LY, LW, LH = 40, 66, 684, 524          # aquarium label
WX, WY = 40, 604                            # tank wall
TW, TH, TG = 104, 108, 12                   # mini tank size and gap
FRAME = 16


class Mechanic:
    def __init__(self, scene):
        self.s = scene
        segs = scene.spec["segments"]
        self.segs = segs
        ch, self.hall = -1, []
        for s in segs:
            if s["type"] == "zone":
                ch += 1
            self.hall.append(max(ch, 0))
        self.nhalls = max(1, sum(s["type"] == "zone" for s in segs))
        self.hall_names = [s["name"] for s in segs if s["type"] == "zone"]
        self.cr = [i for i, s in enumerate(segs) if s["type"] == "creature"]
        self.no = {i: k + 1 for k, i in enumerate(self.cr)}
        yy = np.linspace(0, 1, R.H, dtype=np.float32)[:, None, None]
        self.yy = yy
        self.depthshade = (1.25 - 0.75 * yy)                        # brighter towards the surface
        sand = np.clip((yy - 0.86) / 0.14, 0, 1) ** 1.3             # sandy floor at the bottom
        self.sand = sand
        xs = np.arange(R.W, dtype=np.float32)[None, :, None]
        self.ripple = (0.5 + 0.5 * np.sin(xs / 37.0 + yy * 90)) * sand   # sand ripples
        # low-res grid for the caustics
        cy, cx = np.mgrid[0:180, 0:320].astype(np.float32)
        self.cx, self.cy = cx / 320 * 12, cy / 180 * 7
        rng = np.random.default_rng(23)
        self.bub = rng.uniform(0, 1, (70, 4))                       # x-column, phase, size, speed
        self.cols = [80, 230, 690, 742, 1900]
        self.thumbs = {}
        self.blk = {b["i"]: b for b in scene.blocks if "seg" in b}

    # ------------------------------------------------------------------ helpers
    def idx(self, b):
        return min(b.get("i", len(self.segs) - 1), len(self.segs) - 1)

    def acc(self, i):
        return ACC[self.hall[i] % 3]

    # ------------------------------------------------------------------ background: inside a tank
    def caustics(self, t):
        a = (np.sin(self.cx * 1.3 + t * 0.9 + np.sin(self.cy * 1.7 + t * 0.6) * 1.6)
             + np.sin(self.cy * 2.1 - t * 0.7 + np.sin(self.cx * 0.9 - t * 0.5) * 1.4)
             + np.sin((self.cx + self.cy) * 0.8 + t * 0.4))
        a = np.clip(1 - np.abs(a) * 0.9, 0, 1) ** 3                 # thin bright web
        im = Image.fromarray((a * 255).astype(np.uint8)).resize((R.W, int(R.H * 0.7)), Image.BILINEAR)
        out = np.zeros((R.H, R.W), np.float32)
        out[:im.height] = np.asarray(im, np.float32) / 255 * np.linspace(1, 0, im.height, dtype=np.float32)[:, None] ** 1.5
        return out[..., None]

    def background(self, d, t, b):
        i = self.idx(b)
        h = self.hall[i]
        water = WATER[h % 3]
        if b["kind"] in ("zone", "travel") and h > 0:
            f = R.ease((t - b["t0"]) / 2.2) if b["kind"] == "zone" else 0.0
            water = WATER[(h - 1) % 3] * (1 - f) + water * f
        frame = np.broadcast_to(water[None, None, :] * self.depthshade, (R.H, R.W, 3)).copy()
        frame += self.caustics(t) * (water * 0.9 + 40)[None, None, :]
        off = int(t * 14) % R.W
        rays = self.s.rays[:, off:off + R.W, None]
        frame += rays * 0.35 * (water + 60)[None, None, :]
        sandc = np.array([150, 136, 104], np.float32) * (0.55 + 0.15 * self.ripple)
        frame = frame * (1 - self.sand * 0.8) + sandc * self.sand * 0.8
        frame *= self.s.vign
        for x, ph, sz, sp in self.bub:
            col = self.cols[int(x * len(self.cols)) % len(self.cols)]
            py = R.H - ((t * (50 + 70 * sp) + ph * R.H * 2) % (R.H + 60))
            px = col + math.sin(t * 2 + ph * 20) * 10 + (x * 60 - 30)
            self.s.add(frame, px, py, 2 if sz < 0.6 else 3, 120, (0.75, 0.95, 1.0))
        return frame

    # ------------------------------------------------------------------ the tank around the card
    def tank(self, img, i, alpha, t):
        col = self.acc(i)
        im = self.s.text_img(("tank", col), lambda: self._tank(col))
        self.s.paste(img, im, (R.CARD[0] - FRAME - 6, R.CARD[1] - FRAME - 22), alpha)
        if alpha > 0.5:                                    # bubbles rising inside the glass
            dr = ImageDraw.Draw(img)
            x0, y0, w, h = R.CARD
            for k in range(9):
                ph = (k * 0.37) % 1
                y = y0 + h - ((t * (60 + 9 * k) + ph * h) % h)
                x = x0 + w - 60 - (k % 3) * 22 + math.sin(t * 3 + k) * 6
                r = 3 + k % 4
                dr.ellipse((x - r, y - r, x + r, y + r), outline=(220, 245, 255), width=2)
        if i in self.no:
            pl = self.s.text_img(("plate", i, col), lambda: self._plate(i, col))
            self.s.paste(img, pl, (R.CARD[0] + 24, R.CARD[1] - FRAME - 20), alpha)

    def _tank(self, col):
        w, h = R.CARD[2] + 2 * FRAME + 12, R.CARD[3] + 2 * FRAME + 28
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        x0, y0 = 6, 22
        dr.rounded_rectangle((x0, y0, w - 7, h - 7), 30, outline=(14, 20, 26, 255), width=FRAME)
        dr.rounded_rectangle((x0 + 2, y0 + 2, w - 9, h - 9), 28, outline=(70, 86, 96, 255), width=2)
        dr.rounded_rectangle((x0 + FRAME - 2, y0 + FRAME - 2, w - 7 - FRAME + 2, h - 7 - FRAME + 2), 26,
                             outline=(110, 130, 140, 180), width=2)
        for x in range(x0 + 60, w - 60, 140):              # rivets
            for y in (y0 + FRAME // 2, h - 7 - FRAME // 2):
                dr.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(120, 136, 146, 255))
        # lamp strip on top
        lamp = Image.new("RGBA", (w, 60), (0, 0, 0, 0))
        ImageDraw.Draw(lamp).rounded_rectangle((120, 22, w - 120, 34), 6, fill=col + (255,))
        glow = lamp.filter(ImageFilter.GaussianBlur(10))
        im.alpha_composite(glow, (0, 0))
        im.alpha_composite(lamp, (0, 0))
        # glass glare: two soft diagonal streaks
        gl = Image.new("L", (w, h), 0)
        g = ImageDraw.Draw(gl)
        g.polygon([(w * 0.58, y0 + FRAME), (w * 0.66, y0 + FRAME), (w * 0.48, h - FRAME), (w * 0.40, h - FRAME)], fill=26)
        g.polygon([(w * 0.70, y0 + FRAME), (w * 0.72, y0 + FRAME), (w * 0.54, h - FRAME), (w * 0.52, h - FRAME)], fill=34)
        gl = gl.filter(ImageFilter.GaussianBlur(6))
        white = Image.new("RGBA", (w, h), (255, 255, 255, 0))
        white.putalpha(gl)
        im.alpha_composite(white)
        return im

    def _plate(self, i, col):
        txt = f"TANK {self.no[i]:02d}"
        f = R.font(R.F_ANTON, 30)
        tw = int(f.getlength(txt))
        im = Image.new("RGBA", (tw + 40, 42), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, tw + 39, 41), 8, fill=(200, 206, 210, 255), outline=(60, 70, 80, 255), width=2)
        dr.text((20, 21), txt, font=f, fill=INK, anchor="lm")
        return im

    # ------------------------------------------------------------------ left: aquarium label
    def label(self, img, b, lt, t):
        i = self.idx(b)
        col = self.acc(i)
        if b["kind"] == "creature":
            self.s.paste(img, self.s.text_img(("lab", i), lambda: self._label(i)), (LX, LY), 1.0)
            facts = self.segs[i].get("facts", [])
            for k, (lab, val) in enumerate(facts):
                a = R.ease((lt - 1.0 - k * 0.9) / 0.5)
                if a <= 0.01:
                    continue
                row = self.s.text_img(("fact", i, k), lambda lab=lab, val=val: self._fact(lab, val, col))
                self.s.paste(img, row, (LX + 24 + int((1 - a) * 60), LY + 290 + k * 64), a)
        else:
            self.s.paste(img, self.s.text_img(("guide", i, b["kind"]), lambda: self._guide(i, b["kind"])), (LX, LY), 1.0)

    def _sign(self, col):
        im = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
        sh = Image.new("L", (LW, LH), 0)
        ImageDraw.Draw(sh).rounded_rectangle((10, 14, LW - 4, LH - 2), 22, fill=150)
        sh = sh.filter(ImageFilter.GaussianBlur(8))
        black = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
        black.putalpha(sh)
        im.alpha_composite(black)
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, LW - 12, LH - 14), 22, fill=CREAM + (250,))
        dr.rounded_rectangle((0, 0, LW - 12, 70), 22, fill=INK + (255,))
        dr.rectangle((0, 50, LW - 12, 70), fill=INK + (255,))
        dr.rectangle((0, 70, LW - 12, 78), fill=col + (255,))
        for x, y in ((18, 96), (LW - 30, 96), (18, LH - 32), (LW - 30, LH - 32)):     # screws
            dr.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(170, 166, 156, 255))
            dr.line((x - 3, y - 3, x + 3, y + 3), fill=(110, 106, 98, 255), width=2)
        return im, dr

    def _label(self, i):
        s = self.segs[i]
        col = self.acc(i)
        im, dr = self._sign(col)
        h = self.hall[i]
        dr.text((28, 36), f"SALON {h + 1} · {self.hall_names[h] if h < len(self.hall_names) else ''}",
                font=R.font(R.F_UI, 26), fill=col, anchor="lm")
        dr.text((LW - 40, 36), f"TANK {self.no[i]:02d} / {len(self.cr):02d}", font=R.font(R.F_ANTON, 30),
                fill=(255, 255, 255), anchor="rm")
        name = R.tr_upper(s["name"])
        f = R.font(R.F_ANTON, 62)
        while dr.textlength(name, font=f) > LW - 80 and f.size > 34:
            f = R.font(R.F_ANTON, f.size - 2)
        dr.text((30, 96), name, font=f, fill=INK)
        ly = 96 + f.size + 20
        dr.text((32, ly), s["latin"], font=R.font(R.F_IT, 30), fill=(70, 84, 98))
        y = ly + 50
        ft = R.font(R.F_UI, 22)
        x = 30
        for txt in (s.get("cls", ""), s.get("range", "")):
            if not txt:
                continue
            txt = R.tr_upper(txt)
            tw = dr.textlength(txt, font=ft)
            dr.rounded_rectangle((x, y, x + tw + 28, y + 36), 18, fill=(INK + (255,)) if x == 30 else None,
                                 outline=INK + (255,), width=2)
            dr.text((x + 14, y + 18), txt, font=ft, fill=(255, 255, 255) if x == 30 else INK, anchor="lm")
            x += tw + 44
        dr.line((30, 284, LW - 44, 284), fill=(190, 184, 170, 255), width=2)
        return im

    def _fact(self, lab, val, col):
        im = Image.new("RGBA", (LW - 70, 58), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 4, 50, 54), 12, fill=INK + (255,))
        dr.ellipse((14, 18, 36, 40), fill=col + (255,))                 # porthole bullet
        dr.ellipse((19, 23, 27, 31), fill=(255, 255, 255, 200))
        dr.text((66, 4), R.tr_upper(lab), font=R.font(R.F_UI, 20), fill=(96, 104, 112))
        fv = R.font(R.F_ANTON, 30)
        while dr.textlength(val, font=fv) > LW - 150 and fv.size > 20:
            fv = R.font(R.F_ANTON, fv.size - 2)
        dr.text((66, 24), val, font=fv, fill=INK)
        return im

    def _guide(self, i, kind):
        col = self.acc(i)
        im, dr = self._sign(col)
        dr.text((28, 36), "AKVARYUM REHBERİ", font=R.font(R.F_ANTON, 32), fill=(255, 255, 255), anchor="lm")
        done = sum(1 for c in self.cr if c < i) if kind != "outro" else len(self.cr)
        dr.text((LW / 2 - 6, 118), "TÜRKİYE DENİZLERİ", font=R.font(R.F_UI, 28), fill=(96, 104, 112), anchor="mm")
        dr.text((LW / 2 - 6, 198), f"{done:02d} / {len(self.cr):02d}", font=R.font(R.F_ANTON, 110), fill=INK, anchor="mm")
        dr.text((LW / 2 - 6, 272), "ZİYARET EDİLEN TANK", font=R.font(R.F_UI, 24), fill=(96, 104, 112), anchor="mm")
        h = self.hall[i] if kind not in ("intro", "cold") else -1
        for k, nm in enumerate(self.hall_names):
            y = 318 + k * 52
            on = k == h
            c = ACC[k % 3]
            dr.rounded_rectangle((40, y, LW - 52, y + 42), 12, fill=(INK + (255,)) if on else None,
                                 outline=INK + (255,), width=2)
            dr.ellipse((54, y + 11, 74, y + 31), fill=c + (255,))
            dr.text((88, y + 21), f"SALON {k + 1}  ·  {nm}", font=R.font(R.F_UI, 24),
                    fill=(255, 255, 255) if on else INK, anchor="lm")
            if on:
                dr.text((LW - 70, y + 21), "BURADASINIZ", font=R.font(R.F_UI, 18), fill=c, anchor="rm")
        return im

    # ------------------------------------------------------------------ bottom-left: tank wall
    def thumb(self, i):
        if i not in self.thumbs:
            ms = self.s.photos.get(f"{i:02d}") or []
            ph = Image.open(self.s.doc / "photos" / ms[0]["file"]).convert("RGB")
            cx, cy = self.segs[i].get("portrait", [0.5, 0.5])
            w, h = TW - 8, TH - 22
            side_h = ph.height * 0.75
            side_w = side_h * w / h
            if side_w > ph.width:
                side_w = ph.width
                side_h = side_w * h / w
            x0 = min(max(cx * ph.width - side_w / 2, 0), ph.width - side_w)
            y0 = min(max(cy * ph.height - side_h / 2, 0), ph.height - side_h)
            self.thumbs[i] = ph.resize((w, h), Image.LANCZOS, box=(x0, y0, x0 + side_w, y0 + side_h))
        return self.thumbs[i]

    def wall_xy(self, k):
        n = len(self.cr)
        per = math.ceil(n / 2)
        row, c = divmod(k, per)
        cnt = per if row == 0 else n - per
        x0 = WX + (LW - 12 - (cnt * TW + (cnt - 1) * TG)) / 2
        return int(x0 + c * (TW + TG)), WY + row * (TH + 12)

    def wall(self, img, now, filled, t):
        key = ("wall", tuple(filled), self.hall[min(now, len(self.segs) - 1)] if now < 10 ** 5 else 9)
        im = self.s.text_img(key, lambda: self._wall(filled))
        self.s.paste(img, im, (0, 0), 1.0)
        if now in self.no:
            x, y = self.wall_xy(self.no[now] - 1)
            p = 0.5 + 0.5 * math.sin(t * 4)
            dr = ImageDraw.Draw(img)
            c = self.acc(now)
            dr.rounded_rectangle((x - 5, y - 5, x + TW + 5, y + TH + 5), 14, outline=c, width=3 + int(2 * p))

    def _wall(self, filled):
        im = Image.new("RGBA", (R.W, R.H), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        for k, i in enumerate(self.cr):
            x, y = self.wall_xy(k)
            c = ACC[self.hall[i] % 3]
            wat = tuple(int(v) for v in WATER[self.hall[i] % 3])
            dr.rounded_rectangle((x, y, x + TW, y + TH), 12, fill=(12, 16, 20, 235), outline=(70, 86, 96, 255), width=2)
            dr.rectangle((x + 12, y + 5, x + TW - 12, y + 8), fill=c + (255,))
            if i in filled:
                im.paste(self.thumb(i), (x + 4, y + 14))
            else:
                dr.rectangle((x + 4, y + 14, x + TW - 4, y + TH - 8), fill=wat + (255,))
                cxf, cyf = x + TW / 2, y + TH / 2 + 4                         # little fish silhouette
                dr.ellipse((cxf - 22, cyf - 11, cxf + 14, cyf + 11), fill=(255, 255, 255, 40))
                dr.polygon([(cxf + 10, cyf), (cxf + 26, cyf - 12), (cxf + 26, cyf + 12)], fill=(255, 255, 255, 40))
                dr.text((cxf - 5, cyf), "?", font=R.font(R.F_ANTON, 30), fill=(255, 255, 255, 150), anchor="mm")
            dr.text((x + 8, y + TH - 10), f"{k + 1:02d}", font=R.font(R.F_UI, 16), fill=(255, 255, 255, 220), anchor="ls")
        return im

    # ------------------------------------------------------------------ card-area panels
    def _zone(self, seg, i):
        col = self.acc(i)
        cw, ch = R.CARD[2], R.CARD[3]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((70, 90, cw - 70, ch - 80), 28, fill=(10, 22, 40, 236), outline=col + (255,), width=5)
        h = self.hall[i]
        dr.text((120, 160), f"SALON {h + 1} / {self.nhalls}", font=R.font(R.F_ANTON, 52), fill=col, anchor="lm")
        # arrow
        ax, ay = cw - 190, 160
        dr.polygon([(ax - 60, ay - 18), (ax + 10, ay - 18), (ax + 10, ay - 42), (ax + 70, ay), (ax + 10, ay + 42),
                    (ax + 10, ay + 18), (ax - 60, ay + 18)], fill=col + (255,))
        name = seg["name"]
        f = R.font(R.F_ANTON, 140)
        while dr.textlength(name, font=f) > cw - 220:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((cw / 2, ch * 0.5), name, font=f, fill="white", anchor="mm")
        sub = R.tr_upper(seg.get("range", ""))
        dr.text((cw / 2, ch * 0.5 + 100), sub, font=R.font(R.F_UI, 36), fill=(200, 220, 235), anchor="mm")
        tanks = []
        for k in range(i + 1, len(self.segs)):
            if self.segs[k]["type"] in ("zone", "outro"):
                break
            if self.segs[k]["type"] == "creature":
                tanks.append(f"{self.no[k]:02d}")
        if tanks:
            dr.text((cw / 2, ch - 140), "TANKLAR  " + "  ·  ".join(tanks), font=R.font(R.F_UI, 32), fill=col, anchor="mm")
        return im

    def _board(self, seg, i):
        col = self.acc(i)
        cw, ch = R.CARD[2], R.CARD[3]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((80, 70, cw - 80, ch - 70), 26, fill=CREAM + (245,), outline=INK + (255,), width=6)
        dr.rounded_rectangle((80, 70, cw - 80, 180), 26, fill=INK + (255,))
        dr.rectangle((80, 150, cw - 80, 180), fill=INK + (255,))
        dr.rectangle((80, 180, cw - 80, 190), fill=col + (255,))
        dr.text((cw / 2, 128), seg.get("tag", "KIYAS"), font=R.font(R.F_ANTON, 56), fill=col, anchor="mm")
        f = R.font(R.F_ANTON, 190)
        while dr.textlength(seg["value"], font=f) > cw - 240:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((cw / 2, ch / 2 + 40), seg["value"], font=f, fill=INK, anchor="mm")
        dr.text((cw / 2, ch - 140), R.tr_upper(seg["name"]), font=R.font(R.F_UI, 48), fill=(60, 70, 84), anchor="mm")
        return im

    # ------------------------------------------------------------------ frame
    def draw(self, img, t, b, lt, default):
        k = b["kind"]
        if k == "end":
            default()
            return
        i = self.idx(b)
        alpha = R.ease(lt / 0.6) * R.ease((b["dur"] - lt) / 0.6)
        if k in ("creature", "intro", "outro"):
            default()
            self.tank(img, i, alpha, t)
        elif k == "landmark":
            if self.s.photos.get(f"{i:02d}"):
                default()
                self.tank(img, i, alpha, t)
            else:
                self.s.paste(img, self.s.text_img(("board", i), lambda: self._board(b["seg"], i)),
                             (R.CARD[0], R.CARD[1]), alpha)
        elif k == "zone":
            self.s.paste(img, self.s.text_img(("zone", i), lambda: self._zone(b["seg"], i)), (R.CARD[0], R.CARD[1]), alpha)
        pa = 1.0 if t > R.COLD_OPEN + 1.2 else R.ease((t - R.COLD_OPEN) / 1.2)
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0)) if pa < 0.999 else None
        tgt = layer if layer is not None else img
        self.label(tgt, b, lt, t)
        if k == "outro":
            filled, now = list(self.cr), 10 ** 6
        else:
            filled = [c for c in self.cr if c < i or (c == i and k == "creature" and lt > 1.5)]
            now = i
        self.wall(tgt, now, filled, t)
        if layer is not None:
            self.s.paste(img, layer, (0, 0), pa)
