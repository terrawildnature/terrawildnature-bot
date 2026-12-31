"""Red list: "Türkiye'nin en nadir hayvanları" climbing the IUCN Red List scale, from near threatened to critically endangered.

- Background: a field-notebook page whose colour drains as the threat rises (moss green for NT, dry ochre for VU,
  burnt orange for EN, deep crimson for CR, ash grey for the animals Turkey has already lost). Faint contour lines run
  across it, a huge pale category code ("VU") sits behind the photo card and grey ash flakes drift down: few and slow
  at the start, thicker and faster near the end.
- The photo card gets a round IUCN badge in the corner (category code and Turkish name).
- Right: the "KIRMIZI LİSTE" panel, a red cloth-bound record book:
  * the seven IUCN circles LC NT VU EN CR EW EX in their official colours; a pointer slides to the animal's
    category with a little overshoot and the active circle grows and pulses,
  * the category in big letters ("TEHLİKEDE") with its English code,
  * the record card ("TÜR 05 / 16", name, latin name),
  * three fact rows that slide in one by one (where in Turkey, threat, a verified number),
  * a thin "RİSK" bar under the scale that fills to the category.
- Under the card: the "KORUMA DEFTERİ": one slot per animal; every animal met appears as a round portrait ringed in
  its category colour, the current one pulses.
- Chapters (zone): a big category disc that fills like a gauge ("BÖLÜM n / 4", name, sub line).
  Records (landmark) without photos: a red-book page with a stamp, the big value and the name.

script.json:
  "mechanic": "red_list", "journey": {"meter": false, "card": [40, 60, 1120, 630], "sub_cx": 960, ...}
  zone / creature / landmark: "cat": "NT" | "VU" | "EN" | "CR" | "EX" (zone: the chapter's category)
  creature: "facts": [["TÜRKİYE'DE", "Burdur Gölü"], ["TEHDİT", "..."], ["REKOR", "..."]], optional "portrait": [cx, cy],
            "portrait_zoom"
  landmark: "value", "tag" (stamp text), optional "cat"
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import doc_render as R

PX, PY, PW, PH = 1188, 28, 700, 834             # the record book
SY = 712                                         # protection ledger (under the card)
CATS = ["LC", "NT", "VU", "EN", "CR", "EW", "EX"]
CAT_COL = {"LC": (96, 178, 89), "NT": (190, 214, 40), "VU": (245, 214, 22), "EN": (250, 130, 50),
           "CR": (214, 36, 24), "EW": (120, 50, 100), "EX": (30, 30, 32)}
CAT_TR = {"LC": "DÜŞÜK RİSK", "NT": "YAKIN TEHDİT", "VU": "HASSAS", "EN": "TEHLİKEDE", "CR": "KRİTİK",
          "EW": "DOĞADA TÜKENDİ", "EX": "TÜKENDİ"}
CAT_EN = {"LC": "LEAST CONCERN", "NT": "NEAR THREATENED", "VU": "VULNERABLE", "EN": "ENDANGERED",
          "CR": "CRITICALLY ENDANGERED", "EW": "EXTINCT IN THE WILD", "EX": "EXTINCT"}
PAGE = {"LC": (22, 44, 30), "NT": (20, 46, 34), "VU": (52, 44, 16), "EN": (60, 30, 12), "CR": (52, 10, 16),
        "EW": (30, 22, 30), "EX": (22, 22, 24)}
BOOK = (120, 16, 22)


class Mechanic:
    def __init__(self, scene):
        self.s = scene
        segs = scene.spec["segments"]
        self.segs = segs
        ch, self.chap = -1, []
        for s in segs:
            if s["type"] == "zone":
                ch += 1
            self.chap.append(max(ch, 0))
        self.zones = [s for s in segs if s["type"] == "zone"] or [{"name": "-", "cat": "NT"}]
        self.cr_idx = [i for i, s in enumerate(segs) if s["type"] == "creature"]
        self.no = {i: k + 1 for k, i in enumerate(self.cr_idx)}
        # category of every segment: own "cat", else its chapter's
        self.cat = []
        for i, s in enumerate(segs):
            z = self.zones[min(self.chap[i], len(self.zones) - 1)]
            self.cat.append(s.get("cat") or z.get("cat", "NT"))
        self.cat[0] = self.zones[0].get("cat", "NT")
        self.thumbs = {}
        self.pages = {}
        rng = np.random.default_rng(11)
        self.ash = rng.uniform(0, 1, (90, 4))          # x, phase, size, drift

    # ------------------------------------------------------------------ helpers
    def bidx(self, b):
        return min(b.get("i", len(self.segs) - 1), len(self.segs) - 1)

    def ci(self, c):
        return CATS.index(c) if c in CATS else 1

    def threat(self, i):
        """0 (NT) … 1 (EX) for background effects."""
        return min(max((self.ci(self.cat[i]) - 1) / 5.0, 0.0), 1.0)

    def prev_cat(self, i):
        for k in range(i - 1, -1, -1):
            if self.segs[k]["type"] in ("creature", "landmark", "zone"):
                return self.cat[k]
        return self.cat[0]

    # ------------------------------------------------------------------ background
    def page(self, c):
        if c not in self.pages:
            self.pages[c] = self._page(c)
        return self.pages[c]

    def _page(self, c):
        H, W = R.H, R.W
        base = np.array(PAGE.get(c, PAGE["NT"]), np.float32)
        rng = np.random.default_rng(5 + self.ci(c))
        yy = np.linspace(0, 1, H)[:, None, None]
        xx = np.linspace(0, 1, W)[None, :, None]
        fr = base[None, None, :] * (0.7 + 0.55 * (1 - np.abs(yy - 0.42) * 1.4) * (1 - np.abs(xx - 0.35) * 0.6))
        fr = fr + rng.normal(0, 2.2, (H, W, 1))
        # contour lines (a topographic map of an imaginary mountain)
        X, Y = np.meshgrid(np.linspace(-1.6, 1.6, W // 4), np.linspace(-0.9, 0.9, H // 4))
        z = (np.exp(-((X + 0.5) ** 2 + (Y - 0.1) ** 2) * 1.6) + 0.7 * np.exp(-((X - 0.9) ** 2 + (Y + 0.3) ** 2) * 2.4)
             + 0.25 * np.sin(X * 3.1 + Y * 2.2))
        lines = (np.abs(((z * 9) % 1.0) - 0.5) < 0.045).astype(np.float32)
        lines = np.array(Image.fromarray((lines * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32) / 255
        fr = fr + lines[:, :, None] * 16
        im = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).convert("RGBA")
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dr = ImageDraw.Draw(lay)
        col = CAT_COL.get(c, (200, 200, 200))
        f = R.font(R.F_ANTON, 520)
        dr.text((R.CARD[0] + R.CARD[2] * 0.5, R.CARD[1] + R.CARD[3] * 0.52), c, font=f, fill=col + (26,), anchor="mm")
        for x in range(0, W, 96):                          # notebook grid
            dr.line((x, 0, x, H), fill=(255, 255, 255, 7))
        for y in range(0, H, 96):
            dr.line((0, y, W, y), fill=(255, 255, 255, 7))
        im.alpha_composite(lay)
        fr = np.asarray(im.convert("RGB"), np.float32) * np.clip(self.s.vign * 1.1, 0.5, 1.0)
        return Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8))

    def background(self, d, t, b):
        i = self.bidx(b) if b["kind"] != "end" else len(self.segs) - 1
        c = self.cat[i]
        img = self.page(c).copy()
        lt = t - b.get("t0", t)
        pc = self.prev_cat(i)
        if pc != c and lt < 1.6 and b["kind"] in ("zone", "landmark", "creature"):
            img = Image.blend(self.page(pc), img, R.ease(lt / 1.6))
        # drifting ash: more, faster and greyer as the threat rises
        th = self.threat(i)
        n = int(18 + 70 * th)
        dr = ImageDraw.Draw(img)
        for k in range(n):
            x0, ph, sz, dx = self.ash[k]
            sp = 0.025 + 0.05 * th
            y = ((t * sp + ph) % 1.0) * (R.H + 40) - 20
            x = (x0 * R.W + math.sin(t * 0.6 + ph * 9) * 30 * (0.5 + dx)) % R.W
            r = 1.5 + sz * 3.2
            g = int(150 + 70 * (1 - th) * dx)
            dr.ellipse((x - r, y - r * 0.6, x + r, y + r * 0.6), fill=(g, g - 8, g - 16))
        return img

    # ------------------------------------------------------------------ the record book (right panel)
    def book(self):
        return self.s.text_img(("book",), self._book)

    def _book(self):
        im = Image.new("RGBA", (PW + 50, PH + 50), (0, 0, 0, 0))
        sh = Image.new("L", im.size, 0)
        ImageDraw.Draw(sh).rounded_rectangle((18, 26, PW + 18, PH + 26), 26, fill=170)
        im = Image.composite(Image.new("RGBA", im.size, (0, 0, 0, 255)), im, sh.filter(ImageFilter.GaussianBlur(14)))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, PW, PH), 26, fill=BOOK + (255,))                         # red cloth cover
        for y in range(6, PH, 5):                                                            # cloth weave
            dr.line((8, y, PW - 8, y), fill=(140, 24, 30, 60))
        dr.rounded_rectangle((18, 18, PW - 18, PH - 18), 18, fill=(238, 230, 212, 255))      # paper
        dr.rounded_rectangle((18, 18, PW - 18, 92), 18, fill=BOOK + (255,))
        dr.rectangle((18, 70, PW - 18, 92), fill=BOOK + (255,))
        dr.rectangle((40, 34, 64, 74), fill=(238, 230, 212, 255))                            # tiny red-book icon
        dr.rectangle((44, 38, 60, 70), fill=(200, 30, 36, 255))
        dr.text((80, 55), "KIRMIZI LİSTE", font=R.font(R.F_ANTON, 38), fill=(250, 240, 230), anchor="lm")
        dr.text((PW - 40, 57), "IUCN · TÜRKİYE", font=R.font(R.F_UI, 22), fill=(240, 190, 190), anchor="rm")
        for y in range(380, PH - 40, 46):                                                    # ruled lines
            dr.line((44, y, PW - 44, y), fill=(200, 190, 170, 255))
        dr.line((96, 330, 96, PH - 30), fill=(220, 150, 150, 255), width=2)                  # margin line
        return im

    SC_Y = PY + 150                     # centre line of the category circles
    SC_X0, SC_X1 = PX + 82, PX + PW - 82

    def cat_x(self, c):
        k = self.ci(c) if isinstance(c, str) else c
        return self.SC_X0 + (self.SC_X1 - self.SC_X0) * k / 6.0

    def scale(self, img, i, k, lt, t):
        dr = ImageDraw.Draw(img)
        cur = self.cat[i]
        pc = self.prev_cat(i) if k in ("creature", "landmark", "zone") else cur
        u = max(0.0, lt - 0.3)
        sp = 1 - math.exp(-3.5 * u) * math.cos(5.0 * u) if pc != cur else 1.0
        px = self.cat_x(pc) + (self.cat_x(cur) - self.cat_x(pc)) * sp
        dr.line((self.SC_X0, self.SC_Y, self.SC_X1, self.SC_Y), fill=(120, 110, 96), width=4)
        for n, c in enumerate(CATS):
            x = self.cat_x(n)
            on = c == cur
            r = 34 if not on else 34 + 8 * (0.5 + 0.5 * math.sin(t * 4.0))
            col = CAT_COL[c]
            if on:
                dr.ellipse((x - r - 10, self.SC_Y - r - 10, x + r + 10, self.SC_Y + r + 10), outline=col, width=4)
            dr.ellipse((x - r, self.SC_Y - r, x + r, self.SC_Y + r), fill=col, outline=(40, 36, 30), width=3)
            tc = (255, 255, 255) if c in ("EN", "CR", "EW", "EX") else (30, 30, 24)
            dr.text((x, self.SC_Y), c, font=R.font(R.F_ANTON, 30 if not on else 36), fill=tc, anchor="mm")
        # pointer
        dr.polygon([(px - 14, self.SC_Y - 66), (px + 14, self.SC_Y - 66), (px, self.SC_Y - 46)], fill=(30, 26, 22))
        # risk bar
        y = self.SC_Y + 62
        dr.rounded_rectangle((self.SC_X0 - 30, y, self.SC_X1 + 30, y + 14), 7, fill=(214, 204, 184))
        fx = self.SC_X0 - 30 + (px - self.SC_X0 + 30)
        for xx in range(int(self.SC_X0 - 30), int(fx), 6):
            q = (xx - self.SC_X0) / float(self.SC_X1 - self.SC_X0)
            n = min(max(int(round(q * 6)), 0), 6)
            dr.rectangle((xx, y + 2, xx + 5, y + 12), fill=CAT_COL[CATS[n]])
        dr.text((self.SC_X0 - 30, y + 30), "RİSK", font=R.font(R.F_UI, 20), fill=(120, 100, 90), anchor="lm")
        dr.text((self.SC_X1 + 30, y + 30), "YOK OLUŞ", font=R.font(R.F_UI, 20), fill=(120, 100, 90), anchor="rm")

    def status(self, i, k):
        return self.s.text_img(("status", i, k), lambda: self._status(i, k))

    def _status(self, i, k):
        s = self.segs[i]
        c = self.cat[i]
        w = PW - 120
        im = Image.new("RGBA", (w, 440), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        col = CAT_COL[c]
        ink = tuple(int(v * 0.8) for v in col) if c not in ("NT", "VU") else (130, 110, 10)
        if c == "EX":
            ink = (40, 40, 44)
        f = R.font(R.F_ANTON, 64)
        name = CAT_TR[c]
        while dr.textlength(name, font=f) > w and f.size > 36:
            f = R.font(R.F_ANTON, f.size - 2)
        dr.text((0, 0), name, font=f, fill=ink)
        dr.text((2, 82), CAT_EN[c] + " · " + c, font=R.font(R.F_UI, 22), fill=(120, 108, 96))
        if k == "creature":
            top, nm, sub = f"TÜR {self.no[i]:02d} / {len(self.cr_idx):02d}", R.tr_upper(s["name"]), s.get("latin", "")
        elif k == "landmark":
            top, nm, sub = s.get("tag", "KAYIT"), R.tr_upper(s["name"]), ""
        elif k == "zone":
            top, nm, sub = f"BÖLÜM {self.chap[i] + 1} / {len(self.zones)}", s["name"], s.get("range", "")
        else:
            met = len(self.cr_idx) if k == "outro" else 0
            top, nm, sub = "KIRMIZI LİSTE", "TÜRKİYE'NİN EN NADİR HAYVANLARI", (f"{met} tür kaydedildi" if met else "Kayıt başlıyor")
        dr.text((0, 130), top, font=R.font(R.F_UI, 24), fill=(150, 40, 40))
        f2 = R.font(R.F_ANTON, 52)
        while dr.textlength(nm, font=f2) > w and f2.size > 26:
            f2 = R.font(R.F_ANTON, f2.size - 2)
        dr.text((0, 160), nm, font=f2, fill=(36, 30, 26))
        if sub:
            dr.text((2, 160 + int(f2.size * 1.3)), sub, font=R.font(R.F_IT, 28), fill=(110, 96, 86))
        return im

    def fact(self, i, n):
        return self.s.text_img(("fact", i, n), lambda: self._fact(i, n))

    def _fact(self, i, n):
        lab, val = self.segs[i]["facts"][n]
        w = PW - 140
        im = Image.new("RGBA", (w, 46), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        c = self.cat[i]
        dr.ellipse((0, 13, 18, 31), fill=CAT_COL[c], outline=(60, 50, 40), width=2)
        dr.text((32, 23), lab, font=R.font(R.F_UI, 22), fill=(150, 40, 40), anchor="lm")
        f = R.font(R.F_ANTON, 32)
        while dr.textlength(val, font=f) > w - 220 and f.size > 18:
            f = R.font(R.F_ANTON, f.size - 1)
        dr.text((w, 23), val, font=f, fill=(36, 30, 26), anchor="rm")
        return im

    # ------------------------------------------------------------------ protection ledger
    RX0, RX1 = 90, 1110

    def slot_x(self, n):
        N = max(len(self.cr_idx), 1)
        return self.RX0 + (self.RX1 - self.RX0) * (n + 0.5) / N

    def thumb(self, i, r):
        key = (i, r)
        if key not in self.thumbs:
            ms = self.s.photos.get(f"{i:02d}") or []
            if not ms:
                return None
            ph = Image.open(self.s.doc / "photos" / ms[0]["file"]).convert("RGB")
            cx, cy = self.segs[i].get("portrait", [0.5, 0.45])
            side = int(min(ph.width, ph.height) * self.segs[i].get("portrait_zoom", 0.6))
            x0 = int(min(max(cx * ph.width - side / 2, 0), ph.width - side))
            y0 = int(min(max(cy * ph.height - side / 2, 0), ph.height - side))
            im = ph.crop((x0, y0, x0 + side, y0 + side)).resize((2 * r, 2 * r), Image.LANCZOS).convert("RGBA")
            m = Image.new("L", (2 * r, 2 * r), 0)
            ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
            im.putalpha(m)
            self.thumbs[key] = im
        return self.thumbs[key]

    def ledger_bg(self, met):
        return self.s.text_img(("ledger", met), lambda: self._ledger(met))

    def _ledger(self, met):
        im = Image.new("RGBA", (R.W, 170), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((self.RX0 - 60, 6, self.RX1 + 60, 160), 22, fill=(236, 228, 210, 215))
        dr.text((self.RX0 - 36, 24), "KORUMA DEFTERİ", font=R.font(R.F_UI, 20), fill=(150, 40, 40, 255), anchor="lm")
        r = 30
        for n, i in enumerate(self.cr_idx):
            x = self.slot_x(n)
            col = CAT_COL[self.cat[i]]
            if i in met:
                th = self.thumb(i, r)
                if th is not None:
                    im.alpha_composite(th, (int(x - r), 80 - r))
                dr.ellipse((x - r - 3, 77 - r, x + r + 3, 83 + r), outline=col + (255,), width=5)
                dr.rounded_rectangle((x - 22, 120, x + 22, 146), 8, fill=col + (255,))
                tc = (255, 255, 255) if self.cat[i] in ("EN", "CR") else (30, 30, 24)
                dr.text((x, 133), self.cat[i], font=R.font(R.F_ANTON, 20), fill=tc, anchor="mm")
            else:
                dr.ellipse((x - r, 80 - r, x + r, 80 + r), fill=(210, 200, 180, 255), outline=(170, 160, 140, 255), width=3)
                dr.text((x, 80), "?", font=R.font(R.F_ANTON, 30), fill=(150, 140, 120, 255), anchor="mm")
        return im

    def ledger(self, img, i, k, lt, t):
        met = tuple(c for c in self.cr_idx if c < i or (c == i and k == "creature" and lt > 1.2) or k == "outro")
        self.s.paste(img, self.ledger_bg(met), (0, SY), 1.0)
        if k == "creature" and i in self.cr_idx:
            dr = ImageDraw.Draw(img)
            x = self.slot_x(self.cr_idx.index(i))
            col = CAT_COL[self.cat[i]]
            for q in range(2):
                ph = (t * 0.8 + q / 2.0) % 1.0
                rr = 36 + ph * 22
                dr.ellipse((x - rr, SY + 80 - rr, x + rr, SY + 80 + rr), outline=col if ph < 0.6 else tuple(int(v * 0.7) for v in col), width=3)

    # ------------------------------------------------------------------ card-area pieces
    def badge(self, i):
        return self.s.text_img(("badge", self.cat[i]), lambda: self._badge(self.cat[i]))

    def _badge(self, c):
        im = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        col = CAT_COL[c]
        dr.ellipse((6, 10, 194, 198), fill=(0, 0, 0, 110))
        dr.ellipse((0, 0, 186, 186), fill=col + (255,), outline=(255, 255, 255, 255), width=6)
        tc = (255, 255, 255) if c in ("EN", "CR", "EW", "EX") else (30, 30, 24)
        dr.text((93, 84), c, font=R.font(R.F_ANTON, 78), fill=tc, anchor="mm")
        f = R.font(R.F_UI, 22)
        t = CAT_TR[c]
        while dr.textlength(t, font=f) > 150 and f.size > 12:
            f = R.font(R.F_UI, f.size - 1)
        dr.text((93, 138), t, font=f, fill=tc, anchor="mm")
        return im

    def chapter(self, seg, i):
        return self.s.text_img(("chapter", i), lambda: self._chapter(seg, i))

    def _chapter(self, seg, i):
        cw, ch = R.CARD[2], R.CARD[3]
        c = self.cat[i]
        col = CAT_COL[c]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, cw - 1, ch - 1), 26, fill=(236, 228, 210, 235), outline=BOOK + (255,), width=8)
        dr.text((cw / 2, 70), f"BÖLÜM {self.chap[i] + 1} / {len(self.zones)}", font=R.font(R.F_UI, 44), fill=(150, 40, 40), anchor="mm")
        f = R.font(R.F_ANTON, 118)
        while dr.textlength(seg["name"], font=f) > cw - 420:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((cw / 2 + 150, ch * 0.42), seg["name"], font=f, fill=(36, 30, 26), anchor="mm")
        sub = seg.get("range", "")
        f2 = R.font(R.F_UI, 38)
        while dr.textlength(sub, font=f2) > cw - 460:
            f2 = R.font(R.F_UI, f2.size - 2)
        dr.text((cw / 2 + 150, ch * 0.62), sub, font=f2, fill=(110, 96, 86), anchor="mm")
        dr.text((cw / 2 + 150, ch * 0.78), CAT_EN[c], font=R.font(R.F_UI, 28), fill=tuple(int(v * 0.8) for v in col) if c not in ("NT", "VU") else (130, 110, 10), anchor="mm")
        return im

    def chapter_disc(self, img, i, lt, a):
        c = self.cat[i]
        col = CAT_COL[c]
        cx, cy, r = R.CARD[0] + 250, R.CARD[1] + R.CARD[3] * 0.52, 150
        u = R.ease(min(1.0, lt / 1.6))
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dr = ImageDraw.Draw(lay)
        dr.ellipse((cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14), fill=(60, 50, 40, int(255 * a)))
        dr.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(214, 204, 184, int(255 * a)))
        frac = u * (self.ci(c) / 6.0)
        dr.pieslice((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * frac, fill=col + (int(255 * a),))
        dr.ellipse((cx - r * 0.62, cy - r * 0.62, cx + r * 0.62, cy + r * 0.62), fill=(236, 228, 210, int(255 * a)))
        dr.text((cx, cy), c, font=R.font(R.F_ANTON, 92), fill=(36, 30, 26, int(255 * a)), anchor="mm")
        img.alpha_composite(lay) if img.mode == "RGBA" else img.paste(lay, (0, 0), lay)

    def lm_panel(self, seg, i):
        return self.s.text_img(("lmp", i), lambda: self._lm_panel(seg, i))

    def _lm_panel(self, seg, i):
        cw, ch = R.CARD[2], R.CARD[3]
        c = self.cat[i]
        col = CAT_COL[c]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        w, h = 920, 540
        x0, y0 = (cw - w) / 2, (ch - h) / 2
        dr.rounded_rectangle((x0 + 12, y0 + 18, x0 + w + 12, y0 + h + 18), 22, fill=(0, 0, 0, 120))
        dr.rounded_rectangle((x0, y0, x0 + w, y0 + h), 22, fill=BOOK + (255,))
        dr.rounded_rectangle((x0 + 16, y0 + 16, x0 + w - 16, y0 + h - 16), 14, fill=(238, 230, 212, 255))
        for y in range(int(y0 + 120), int(y0 + h - 30), 44):
            dr.line((x0 + 40, y, x0 + w - 40, y), fill=(210, 200, 180, 255))
        dr.text((x0 + 50, y0 + 62), seg.get("tag", "KAYIT"), font=R.font(R.F_UI, 34), fill=(150, 40, 40), anchor="lm")
        dr.rounded_rectangle((x0 + w - 190, y0 + 36, x0 + w - 46, y0 + 90), 12, fill=col + (255,))
        tc = (255, 255, 255) if c in ("EN", "CR", "EW", "EX") else (30, 30, 24)
        dr.text((x0 + w - 118, y0 + 63), c, font=R.font(R.F_ANTON, 36), fill=tc, anchor="mm")
        val = seg.get("value", "")
        f = R.font(R.F_ANTON, 190)
        while dr.textlength(val, font=f) > w - 140:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((x0 + w / 2, y0 + 250), val, font=f, fill=(36, 30, 26), anchor="mm")
        name = R.tr_upper(seg["name"])
        f2 = R.font(R.F_ANTON, 58)
        while dr.textlength(name, font=f2) > w - 100:
            f2 = R.font(R.F_ANTON, f2.size - 2)
        dr.text((x0 + w / 2, y0 + 440), name, font=f2, fill=BOOK, anchor="mm")
        return im

    # ------------------------------------------------------------------ frame
    def draw(self, img, t, b, lt, default):
        k = b["kind"]
        if k == "end":
            default()
            return
        i = self.bidx(b)
        alpha = R.ease(lt / 0.6) * R.ease((b["dur"] - lt) / 0.6)
        seg = self.segs[i]
        if k in ("creature", "intro", "outro") or (k == "landmark" and self.s.photos.get(f"{i:02d}")):
            default()
            if k == "creature":
                a = R.ease((lt - 0.4) / 0.5) * R.ease((b["dur"] - lt) / 0.6)
                bx = R.CARD[0] + 24
                by = R.CARD[1] + 24
                if 0.4 < lt < 1.0:                          # stamp: drops in slightly larger
                    sc = 1.0 + 0.35 * (1 - R.ease((lt - 0.4) / 0.6))
                    bd = self.badge(i).resize((int(200 * sc), int(200 * sc)), Image.LANCZOS)
                    self.s.paste(img, bd, (int(bx - 100 * (sc - 1)), int(by - 100 * (sc - 1))), a)
                else:
                    self.s.paste(img, self.badge(i), (bx, by), a)
        elif k == "landmark":
            self.s.paste(img, self.lm_panel(seg, i), (R.CARD[0], R.CARD[1]), alpha)
        elif k == "zone":
            a = R.ease(lt / 0.8) * R.ease((b["dur"] - lt) / 0.6)
            self.s.paste(img, self.chapter(seg, i), (R.CARD[0], R.CARD[1]), a)
            if a > 0.01:
                self.chapter_disc(img, i, lt, a)

        pa = 1.0 if t > R.COLD_OPEN + 1.2 else R.ease((t - R.COLD_OPEN) / 1.2)
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        self.s.paste(layer, self.book(), (PX, PY), 1.0)
        self.scale(layer, i, k, lt, t)
        self.s.paste(layer, self.status(i, k), (PX + 60, PY + 300), 1.0)
        if k == "creature" and seg.get("facts"):
            for n in range(min(3, len(seg["facts"]))):
                fa = R.ease((lt - 1.4 - n * 0.9) / 0.5)
                if fa > 0:
                    self.s.paste(layer, self.fact(i, n), (PX + 70 + int(40 * (1 - fa)), PY + 580 + n * 66), fa)
        elif k == "landmark":
            dr = ImageDraw.Draw(layer)
            dr.text((PX + 70, PY + 610), R.tr_upper(seg.get("value", "")), font=R.font(R.F_ANTON, 70), fill=BOOK)
        self.ledger(layer, i, k, lt, t)
        self.s.paste(img, layer, (0, 0), pa)
