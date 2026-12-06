"""Specimen file: "is this animal real?" — the world's strangest-looking animals examined in a UV research lab.

Every animal is opened as a classified SPECIMEN FILE:
- The photo card sits in a lab viewfinder (corner brackets). When a file opens, a glowing scan beam sweeps down the
  photo ("TARANIYOR"), and at the end of the segment a rubber stamp slams onto the photo: "GERÇEK" (real) — the answer
  to the film's question, every single time.
- On the right a dark lab-tablet panel: tab "TÜR DOSYASI No. 05 / 11", the name, latin name and class, then three
  "ANOMALİ" rows (the odd body part and the verified number) that are typed in one by one with a blinking cursor, and
  an "ANALİZ" progress bar that fills while the narrator speaks.
- Under it the "ARŞİV": one round slot per animal in the film. Unknown files are "?" slots; every animal we have met is
  filed there as a round portrait, so the archive fills up during the film.
- Background: a dark ultraviolet lab bench: blueprint grid, a slow UV scan band crossing the screen, floating motes.
  Each chapter has its own accent light (lime, magenta, amber) that tints the whole lab.
- Chapters (zone) open with a big "BÖLÜM n / 3" folder card; landmarks are "KIYAS" lab labels with a big number.

script.json:
  "mechanic": "specimen_file",
  "journey": {"meter": false, "card": [40, 96, 1180, 664], "sub_cx": 960, ...}
  every segment "depth": 0
  creature: "cls": "MEMELİ", "anomaly": [["BURUN", "10 cm'yi geçer"], [..], [..]] (3 rows), optional "portrait": [cx, cy]
  zone: "range" = chapter subtitle; landmark: "value", optional "tag".
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import doc_render as R

ACC = [(186, 255, 72), (255, 84, 176), (255, 186, 64)]          # chapter accent lights
BGC = [np.array([14, 16, 34], np.float32), np.array([24, 10, 34], np.float32), np.array([26, 16, 22], np.float32)]
PX, PY, PW, PH = 1250, 96, 630, 770
ROWS_Y, BAR_Y, ARCH_Y = 245, 487, 552             # panel sections (relative to PY)                               # right panel
STAMP = (176, 255, 120)


def mix(a, b, f):
    return tuple(int(a[k] + (b[k] - a[k]) * f) for k in range(3))


class Mechanic:
    def __init__(self, scene):
        self.s = scene
        self.j = scene.spec["journey"]
        segs = scene.spec["segments"]
        self.segs = segs
        ch, self.chap = -1, []
        for s in segs:                       # chapter index of every segment (before the first zone: chapter 0)
            if s["type"] == "zone":
                ch += 1
            self.chap.append(max(ch, 0))
        self.nzones = max(1, sum(s["type"] == "zone" for s in segs))
        self.cr_idx = [i for i, s in enumerate(segs) if s["type"] == "creature"]
        self.fileno = {i: k + 1 for k, i in enumerate(self.cr_idx)}
        self.blk = {b["i"]: b for b in scene.blocks if "seg" in b}
        # blueprint grid (static)
        g = np.zeros((R.H, R.W), np.float32)
        g[::40, :] = 0.35
        g[:, ::40] = 0.35
        g[::200, :] = 0.8
        g[:, ::200] = 0.8
        self.grid = g[..., None]
        yy = np.linspace(0, 1, R.H, dtype=np.float32)[:, None, None]
        self.yy = yy
        xx = np.linspace(-1, 1, R.W, dtype=np.float32)[None, :, None]
        self.glow = np.exp(-(((xx + 0.32) / 0.55) ** 2 + ((yy - 0.42) / 0.42) ** 2)).astype(np.float32)   # behind the card
        self.band_y = np.arange(R.H, dtype=np.float32)[:, None, None]
        rng = np.random.default_rng(17)
        self.motes = rng.uniform(0, 1, (120, 4))
        self.thumbs = {}

    # ------------------------------------------------------------------ helpers
    def acc(self, i):
        return ACC[self.chap[i] % len(ACC)] if i is not None and i >= 0 else ACC[0]

    def bidx(self, b):
        return b.get("i", len(self.segs) - 1)

    # ------------------------------------------------------------------ background: UV lab bench
    def background(self, d, t, b):
        i = min(self.bidx(b), len(self.segs) - 1)
        c = self.chap[i]
        # blend chapter colours during the zone's first seconds
        base, acc = BGC[c % 3], np.array(self.acc(i), np.float32)
        if b["kind"] in ("zone", "travel") and c > 0:
            f = R.ease((t - b["t0"]) / 2.0) if b["kind"] == "zone" else 0.0
            base = BGC[(c - 1) % 3] * (1 - f) + base * f
            acc = np.array(ACC[(c - 1) % 3], np.float32) * (1 - f) + acc * f
        frame = base[None, None, :] * (1.15 - 0.55 * self.yy)
        frame = np.broadcast_to(frame, (R.H, R.W, 3)).copy()
        frame += self.grid * (acc * 0.07)[None, None, :]
        frame += self.glow * (acc * 0.16)[None, None, :]
        # slow UV scan band crossing the screen every 14 s
        y0 = ((t % 14.0) / 14.0) * (R.H + 400) - 200
        band = np.exp(-((self.band_y - y0) / 60.0) ** 2)
        frame += band * (acc * 0.10)[None, None, :]
        frame *= self.s.vign
        for x, y, sz, sp in self.motes:
            px = (x * R.W + math.sin(t * 0.3 + y * 9) * 30) % R.W
            py = (y * R.H - t * 9 * (0.3 + sp)) % R.H
            self.s.add(frame, px, py, 1 if sz < 0.7 else 2, 90 * (0.3 + 0.7 * sp), tuple(v / 255 for v in self.acc(i)))
        return frame

    # ------------------------------------------------------------------ viewfinder + scan on the card
    def brackets(self, img, col, a):
        key = ("brk", col)
        im = self.s.text_img(key, lambda: self._brackets(col))
        self.s.paste(img, im, (R.CARD[0] - 14, R.CARD[1] - 14), a)

    def _brackets(self, col):
        cw, ch = R.CARD[2] + 28, R.CARD[3] + 28
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        L, w = 70, 5
        for (x, y, sx, sy) in ((0, 0, 1, 1), (cw - 1, 0, -1, 1), (0, ch - 1, 1, -1), (cw - 1, ch - 1, -1, -1)):
            dr.line((x, y, x + sx * L, y), fill=col + (235,), width=w)
            dr.line((x, y, x, y + sy * L), fill=col + (235,), width=w)
        return im

    def scan(self, img, col, x):
        """Scan beam at fraction x (0..1) of the card height."""
        im = self.s.text_img(("beam", col), lambda: self._beam(col))
        y = int(R.CARD[1] + x * R.CARD[3]) - im.height + 8
        top = max(y, R.CARD[1])
        crop = im.crop((0, top - y, im.width, im.height))
        if crop.height > 0:
            self.s.paste(img, crop, (R.CARD[0], top), 1.0)
        tag = self.s.text_img(("scantag", col), lambda: self._tag("TARANIYOR", col))
        self.s.paste(img, tag, (R.CARD[0] + 30, R.CARD[1] + 26), 0.6 + 0.4 * abs(math.sin(x * 20)))

    def _beam(self, col):
        cw = R.CARD[2]
        h = 150
        a = np.zeros((h, cw, 4), np.uint8)
        a[..., 0], a[..., 1], a[..., 2] = col
        ramp = (np.linspace(0, 1, h) ** 2.2 * 90).astype(np.uint8)
        a[..., 3] = ramp[:, None]
        a[h - 6:h - 2, :, :3] = 255
        a[h - 6:h - 2, :, 3] = 235
        return Image.fromarray(a, "RGBA")

    def _tag(self, txt, col):
        f = R.font(R.F_UI, 26)
        tw = int(f.getlength(txt))
        im = Image.new("RGBA", (tw + 64, 46), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, tw + 63, 45), 10, fill=(8, 8, 16, 200), outline=col + (230,), width=2)
        dr.ellipse((14, 15, 30, 31), fill=(255, 60, 60))
        dr.text((42, 23), txt, font=f, fill=col, anchor="lm")
        return im

    def stamp(self, img, lt_s):
        """Rubber stamp 'GERÇEK' slamming onto the photo (lt_s = seconds since the stamp started)."""
        im = self.s.text_img("stamp", self._stamp)
        k = R.ease(lt_s / 0.28)
        sc = (1.7 - 0.7 * k) * 0.82
        a = min(1.0, lt_s / 0.18) * 0.88
        w, h = int(im.width * sc), int(im.height * sc)
        st = im.resize((w, h), Image.BILINEAR)
        cx, cy = R.CARD[0] + R.CARD[2] - 250, R.CARD[1] + 150
        self.s.paste(img, st, (int(cx - w / 2), int(cy - h / 2)), a)

    def _stamp(self):
        f = R.font(R.F_ANTON, 96)
        txt = "GERÇEK"
        tw = int(f.getlength(txt))
        w, h = tw + 120, 190
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((6, 6, w - 7, h - 7), 22, outline=STAMP + (255,), width=10)
        dr.rounded_rectangle((22, 22, w - 23, h - 23), 14, outline=STAMP + (200,), width=3)
        dr.text((w / 2, h / 2 - 12), txt, font=f, fill=STAMP + (255,), anchor="mm")
        dr.text((w / 2, h - 38), "✓ DOĞRULANDI", font=R.font(R.F_UI, 26), fill=STAMP + (255,), anchor="mm")
        # worn ink: knock random holes in the alpha
        rng = np.random.default_rng(5)
        arr = np.array(im)
        holes = rng.uniform(0, 1, arr.shape[:2]) < 0.12
        arr[..., 3] = np.where(holes, (arr[..., 3] * 0.35).astype(np.uint8), arr[..., 3])
        im = Image.fromarray(arr, "RGBA").rotate(-9, expand=True, resample=Image.BICUBIC)
        return im

    # ------------------------------------------------------------------ right panel
    def thumb(self, i, r):
        key = (i, r)
        if key not in self.thumbs:
            ms = self.s.photos.get(f"{i:02d}") or []
            if not ms:
                return None
            ph = Image.open(self.s.doc / "photos" / ms[0]["file"]).convert("RGB")
            cx, cy = self.segs[i].get("portrait", [0.5, 0.45])
            side = int(min(ph.width, ph.height) * self.segs[i].get("portrait_zoom", 0.8))
            x0 = int(min(max(cx * ph.width - side / 2, 0), ph.width - side))
            y0 = int(min(max(cy * ph.height - side / 2, 0), ph.height - side))
            im = ph.crop((x0, y0, x0 + side, y0 + side)).resize((2 * r, 2 * r), Image.LANCZOS).convert("RGBA")
            m = Image.new("L", (2 * r, 2 * r), 0)
            ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
            im.putalpha(m)
            self.thumbs[key] = im
        return self.thumbs[key]

    def panel_bg(self, col):
        return self.s.text_img(("pbg", col), lambda: self._panel_bg(col))

    def _panel_bg(self, col):
        im = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 18, PW - 1, PH - 1), 24, fill=(10, 10, 22, 214), outline=col + (150,), width=2)
        dr.rounded_rectangle((26, 0, 330, 64), 14, fill=col + (255,))
        for y in range(90, PH - 20, 6):          # faint scanlines on the tablet
            dr.line((4, y, PW - 5, y), fill=(255, 255, 255, 6))
        return im

    def archive(self, img, now, show_now, col, y0, t):
        n = len(self.cr_idx)
        met = [i for i in self.cr_idx if i < now or (i == now and show_now)]
        key = ("arch", tuple(met), col)
        im = self.s.text_img(key, lambda: self._archive(met, col))
        self.s.paste(img, im, (PX, y0), 1.0)
        if now in self.cr_idx:                   # pulsing ring on the open file
            k = self.cr_idx.index(now)
            cx, cy = self.slot_xy(k, n)
            r = 37 + 3 * math.sin(t * 4)
            dr = ImageDraw.Draw(img)
            dr.ellipse((PX + cx - r - 6, y0 + cy - r - 6, PX + cx + r + 6, y0 + cy + r + 6), outline=col, width=3)

    def slot_xy(self, k, n):
        per = math.ceil(n / 2)
        row, colm = divmod(k, per)
        cnt = per if row == 0 else n - per
        step = 94
        x0 = PW / 2 - (cnt - 1) * step / 2
        return x0 + colm * step, 72 + row * 86

    def _archive(self, met, col):
        n = len(self.cr_idx)
        im = Image.new("RGBA", (PW, 200), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.text((34, 4), "ARŞİV", font=R.font(R.F_UI, 24), fill=col)
        dr.text((PW - 34, 4), f"{len(met):02d} / {n:02d} DOSYA", font=R.font(R.F_UI, 24), fill=(220, 224, 235), anchor="ra")
        r = 36
        for k, i in enumerate(self.cr_idx):
            cx, cy = self.slot_xy(k, n)
            if i in met:
                th = self.thumb(i, r)
                if th is not None:
                    im.alpha_composite(th, (int(cx - r), int(cy - r)))
                dr.ellipse((cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2), outline=col + (255,), width=3)
            else:
                dr.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, 14), outline=(255, 255, 255, 70), width=2)
                dr.text((cx, cy), "?", font=R.font(R.F_ANTON, 40), fill=(255, 255, 255, 90), anchor="mm")
        return im

    def file_head(self, i, col):
        return self.s.text_img(("head", i, col), lambda: self._file_head(i, col))

    def _file_head(self, i, col):
        s = self.segs[i]
        im = Image.new("RGBA", (PW, 300), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.text((178, 32), "TÜR DOSYASI", font=R.font(R.F_ANTON, 34), fill=(10, 10, 16), anchor="mm")
        dr.text((PW - 34, 34), f"No. {self.fileno[i]:02d} / {len(self.cr_idx):02d}", font=R.font(R.F_UI, 28),
                fill=col, anchor="rm")
        name = R.tr_upper(s["name"])
        f = R.font(R.F_ANTON, 60)
        while dr.textlength(name, font=f) > PW - 70 and f.size > 34:
            f = R.font(R.F_ANTON, f.size - 2)
        dr.text((34, 78), name, font=f, fill="white")
        ly = 78 + f.size + 22
        dr.text((36, ly), s["latin"], font=R.font(R.F_IT, 30), fill=(200, 206, 222))
        cls = s.get("cls", "")
        if cls:
            ft = R.font(R.F_UI, 24)
            tw = dr.textlength("SINIF  " + cls, font=ft)
            y = ly + 48
            dr.rounded_rectangle((34, y, 34 + tw + 32, y + 40), 10, outline=col + (220,), width=2)
            dr.text((50, y + 20), "SINIF  " + cls, font=ft, fill=col, anchor="lm")
        return im

    def anomaly_rows(self, i, n, col):
        return self.s.text_img(("rows", i, n, col), lambda: self._rows(i, n, col))

    def _rows(self, i, n, col):
        rows = self.segs[i].get("anomaly", [])[:n]
        im = Image.new("RGBA", (PW, 240), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.line((34, 6, PW - 34, 6), fill=(255, 255, 255, 50), width=1)
        dr.text((34, 18), "ANOMALİ RAPORU", font=R.font(R.F_UI, 22), fill=(170, 176, 196))
        for k, (lab, val) in enumerate(rows):
            y = 40 + k * 66
            dr.rounded_rectangle((34, y + 2, 44, y + 56), 4, fill=col + (255,))
            dr.text((60, y), R.tr_upper(lab), font=R.font(R.F_UI, 20), fill=col)
            fv = R.font(R.F_ANTON, 32)
            while dr.textlength(val, font=fv) > PW - 110 and fv.size > 22:
                fv = R.font(R.F_ANTON, fv.size - 2)
            dr.text((60, y + 22), val, font=fv, fill="white")
        return im

    def creature_panel(self, img, t, b, lt, col):
        i = b["i"]
        self.s.paste(img, self.file_head(i, col), (PX, PY), 1.0)
        nrows = len(self.segs[i].get("anomaly", []))
        shown = sum(lt > 1.2 + k * 1.1 for k in range(nrows))
        if shown:
            self.s.paste(img, self.anomaly_rows(i, shown, col), (PX, PY + ROWS_Y), 1.0)
        dr = ImageDraw.Draw(img)
        if shown < nrows and int(t * 2.5) % 2 == 0:     # blinking cursor where the next row will appear
            y = PY + ROWS_Y + 40 + shown * 66 + 22
            dr.rectangle((PX + 60, y, PX + 78, y + 32), fill=col)
        # analysis bar
        v0, v1 = b["voice"] - b["t0"], b["dur"] - 1.0
        p = min(max((lt - v0) / max(v1 - v0, 0.1), 0), 1)
        y = PY + BAR_Y
        dr.text((PX + 34, y), "ANALİZ", font=R.font(R.F_UI, 22), fill=(170, 176, 196))
        dr.text((PX + PW - 34, y), f"%{int(p * 100)}", font=R.font(R.F_UI, 22), fill=col, anchor="ra")
        dr.rounded_rectangle((PX + 34, y + 32, PX + PW - 34, y + 50), 8, outline=(255, 255, 255, 90), width=2)
        if p > 0.01:
            dr.rounded_rectangle((PX + 36, y + 34, PX + 36 + (PW - 72) * p, y + 48), 7, fill=col)

    def info_panel(self, img, b, col):
        i = self.bidx(b)
        k = b["kind"]
        key = ("info", k, i, col)
        im = self.s.text_img(key, lambda: self._info(b, col))
        self.s.paste(img, im, (PX, PY), 1.0)

    def _info(self, b, col):
        im = Image.new("RGBA", (PW, 520), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.text((178, 32), "TÜR ARŞİVİ", font=R.font(R.F_ANTON, 34), fill=(10, 10, 16), anchor="mm")
        i = self.bidx(b)
        done = sum(1 for c in self.cr_idx if c < i)
        n = len(self.cr_idx)
        dr.text((PW / 2, 150), "İNCELENEN DOSYA", font=R.font(R.F_UI, 28), fill=(170, 176, 196), anchor="mm")
        dr.text((PW / 2, 270), f"{done:02d}/{n:02d}", font=R.font(R.F_ANTON, 170), fill="white", anchor="mm")
        q = "BU HAYVANLAR GERÇEK Mİ?"
        dr.text((PW / 2, 420), q, font=R.font(R.F_ANTON, 44), fill=col, anchor="mm")
        if b["kind"] == "zone":
            dr.text((PW / 2, 480), f"BÖLÜM {self.chap[i] + 1} / {self.nzones}", font=R.font(R.F_UI, 30),
                    fill=(220, 224, 235), anchor="mm")
        return im

    # ------------------------------------------------------------------ card-area panels
    def zone_panel(self, seg, i, col):
        return self.s.text_img(("zp", i, col), lambda: self._zone_panel(seg, i, col))

    def _zone_panel(self, seg, i, col):
        cw, ch = R.CARD[2], R.CARD[3]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        # folder shape
        dr.rounded_rectangle((60, 120, cw - 60, ch - 40), 26, fill=(12, 12, 24, 225), outline=col + (220,), width=4)
        dr.rounded_rectangle((60, 70, 470, 150), 20, fill=col + (255,))
        dr.rectangle((60, 120, 470, 150), fill=col + (255,))
        dr.text((265, 108), f"BÖLÜM {self.chap[i] + 1} / {self.nzones}", font=R.font(R.F_ANTON, 44), fill=(10, 10, 16),
                anchor="mm")
        name = seg["name"]
        f = R.font(R.F_ANTON, 150)
        while dr.textlength(name, font=f) > cw - 200:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((cw / 2 + 5, ch * 0.5 + 6), name, font=f, fill=(0, 0, 0, 160), anchor="mm")
        dr.text((cw / 2, ch * 0.5), name, font=f, fill="white", anchor="mm")
        f2 = R.font(R.F_UI, 40)
        sub = R.tr_upper(seg.get("range", ""))
        while dr.textlength(sub, font=f2) > cw - 220:
            f2 = R.font(R.F_UI, f2.size - 2)
        dr.text((cw / 2, ch * 0.5 + 130), sub, font=f2, fill=col, anchor="mm")
        # names of the files in this chapter (like a folder index)
        names = []
        for k in range(i + 1, len(self.segs)):
            s = self.segs[k]
            if s["type"] == "zone" or s["type"] == "outro":
                break
            if s["type"] == "creature":
                names.append(f"{self.fileno[k]:02d}")
        if names:
            txt = "DOSYALAR  " + "  ·  ".join(names)
            dr.text((cw / 2, ch - 100), txt, font=R.font(R.F_UI, 30), fill=(200, 206, 222), anchor="mm")
        return im

    def landmark_panel(self, seg, i, col):
        return self.s.text_img(("lp", i, col), lambda: self._landmark_panel(seg, col))

    def _landmark_panel(self, seg, col):
        cw, ch = R.CARD[2], R.CARD[3]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((60, 60, cw - 60, ch - 60), 26, fill=(240, 238, 228, 238), outline=col + (255,), width=6)
        dr.rectangle((60, 60, cw - 60, 170), fill=(18, 18, 26, 255))
        dr.text((cw / 2, 115), seg.get("tag", "KIYAS ETİKETİ"), font=R.font(R.F_ANTON, 58), fill=col, anchor="mm")
        f = R.font(R.F_ANTON, 200)
        while dr.textlength(seg["value"], font=f) > cw - 200:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((cw / 2, ch / 2 + 30), seg["value"], font=f, fill=(18, 18, 26), anchor="mm")
        f2 = R.font(R.F_UI, 50)
        name = R.tr_upper(seg["name"])
        while dr.textlength(name, font=f2) > cw - 200:
            f2 = R.font(R.F_UI, f2.size - 2)
        dr.text((cw / 2, ch - 130), name, font=f2, fill=(40, 40, 52), anchor="mm")
        for x in range(90, cw - 90, 26):          # barcode-ish tick strip like a lab label
            hh = 22 if (x // 26) % 5 else 36
            dr.line((x, ch - 72 - hh, x, ch - 72), fill=(40, 40, 52), width=3)
        return im

    # ------------------------------------------------------------------ frame
    def draw(self, img, t, b, lt, default):
        k = b["kind"]
        if k == "end":
            default()
            return
        i = min(self.bidx(b), len(self.segs) - 1)
        col = self.acc(i)
        alpha = R.ease(lt / 0.6) * R.ease((b["dur"] - lt) / 0.6)
        if k in ("creature", "intro", "outro"):
            default()
            self.brackets(img, col, alpha)
        elif k == "landmark":
            if self.s.photos.get(f"{i:02d}") and lt > 4.0:
                default()
                self.brackets(img, col, alpha)
            else:
                self.s.paste(img, self.landmark_panel(b["seg"], i, col), (R.CARD[0], R.CARD[1]), alpha)
        elif k == "zone":
            self.s.paste(img, self.zone_panel(b["seg"], i, col), (R.CARD[0], R.CARD[1]), alpha)
        if k == "creature":
            if 0.6 < lt < 3.4:
                self.scan(img, col, (lt - 0.6) / 2.8)
            st0 = b["dur"] - 4.2
            if lt > st0:
                self.stamp(img, lt - st0)
        pa = 1.0 if t > R.COLD_OPEN + 1.2 else R.ease((t - R.COLD_OPEN) / 1.2)
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0)) if pa < 0.999 else None
        tgt = layer if layer is not None else img
        self.s.paste(tgt, self.panel_bg(col), (PX, PY - 18), 1.0)
        if k == "creature":
            self.creature_panel(tgt, t, b, lt, col)
        else:
            self.info_panel(tgt, b, col)
        now = i if k != "outro" else 10 ** 6
        self.archive(tgt, now, k == "creature" and lt > b["dur"] - 4.2 or k == "outro", col, PY + ARCH_Y, t)
        if layer is not None:
            self.s.paste(img, layer, (0, 0), pa)
