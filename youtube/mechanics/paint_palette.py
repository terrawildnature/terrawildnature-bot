"""Paint palette: "Türkiye'nin en renkli hayvanları" painted onto an artist's table, from red to violet.

- Background: warm cream watercolour paper (grain, deckle shading) with soft watercolour blooms and paint splatters in
  the colours of the current chapter (warm reds/oranges/yellows, cool greens/blues/violets, a full rainbow at the end).
  When a new chapter (zone) starts the paper cross-fades to the new blooms; tiny pigment flecks drift across it.
- The photo card is a print pinned to the paper with a strip of artist's tape and a painted brush stroke behind it.
- Right: a "RENK KARTELASI" (paint swatch card, like a paint-shop colour chart): header bar in the animal's main colour,
  "RENK 05 / 10", name, latin name, then three paint chips slide in one by one with the colour name and its HEX code,
  and a "NEREDE" line. At the end of the segment a round "PALETE EKLENDİ" seal is pressed on the card.
- Under the card: the "SPEKTRUM" ribbon (red → violet). A paint brush travels along it to the animal's hue, leaving a
  painted trail; every animal we have met is pinned above its hue as a round portrait.
- Under the swatch card: a wooden painter's palette with one paint well per animal; each animal fills its well with its
  main colour, so the palette fills up during the film.
- Chapters (zone): "BÖLÜM n / 3" and the chapter name painted with a brush stroke that sweeps from left to right, with
  colour dots of the chapter. Comparisons (landmark) are big paint chips ("value" huge, "name" below).

script.json:
  "mechanic": "paint_palette", "journey": {"meter": false, "card": [40, 64, 1120, 630], "sub_cx": 960, ...}
  zone: "range" = subtitle, "chapter_colors": [[r,g,b], ...] (blooms of that chapter)
  creature: "swatches": [["KİRAZ KIRMIZISI", [196, 30, 45]], ...] (3; the first is the main colour), "hue": 0-300
            (position on the spectrum ribbon), optional "portrait": [cx, cy], "portrait_zoom"
  landmark: "value", "name", optional "tag", "color": [r,g,b]
"""
import colorsys
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import doc_render as R

PAPER = np.array([244, 236, 220], np.float32)
INK = (46, 40, 52)
GREY = (120, 112, 120)
PX, PY, PW, PH = 1196, 52, 690, 642          # swatch card
SY = 716                                     # spectrum ribbon area (under the photo card)
PALY = 704                                   # painter's palette (under the swatch card)
DEFAULT = [[(214, 48, 49), (244, 140, 40), (250, 204, 40)]]


def hue_rgb(h):
    r, g, b = colorsys.hsv_to_rgb(h / 360.0, 0.85, 0.92)
    return int(r * 255), int(g * 255), int(b * 255)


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
        self.zones = [s for s in segs if s["type"] == "zone"] or [{"chapter_colors": DEFAULT[0]}]
        self.cr_idx = [i for i, s in enumerate(segs) if s["type"] == "creature"]
        self.no = {i: k + 1 for k, i in enumerate(self.cr_idx)}
        self.thumbs = {}
        self.papers = [self._paper(k, [tuple(c) for c in z.get("chapter_colors", DEFAULT[0])])
                       for k, z in enumerate(self.zones)]
        rng = np.random.default_rng(21)
        self.flecks = rng.uniform(0, 1, (70, 4))

    # ------------------------------------------------------------------ helpers
    def bidx(self, b):
        return min(b.get("i", len(self.segs) - 1), len(self.segs) - 1)

    def main_col(self, i):
        sw = self.segs[i].get("swatches")
        return tuple(sw[0][1]) if sw else (200, 60, 60)

    def chap_cols(self, i):
        z = self.zones[min(self.chap[i], len(self.zones) - 1)]
        return [tuple(c) for c in z.get("chapter_colors", DEFAULT[0])]

    # ------------------------------------------------------------------ watercolour paper
    def _paper(self, seed, cols):
        H, W = R.H, R.W
        rng = np.random.default_rng(100 + seed)
        base = np.broadcast_to(PAPER[None, None, :], (H, W, 3)).astype(np.float32).copy()
        grain = Image.fromarray(rng.uniform(0, 255, (H // 3, W // 3)).astype(np.uint8)).resize((W, H), Image.BICUBIC)
        base += ((np.asarray(grain, np.float32) / 255.0 - 0.5) * 10)[..., None]
        base += rng.normal(0, 2.2, (H, W, 1)).astype(np.float32)
        # watercolour blooms: soft blobs with darker rims, like pigment drying on wet paper
        for k in range(9):
            col = np.array(cols[k % len(cols)], np.float32)
            cx = rng.uniform(-0.05, 1.05) * W
            cy = rng.choice([rng.uniform(-0.1, 0.18), rng.uniform(0.82, 1.1), rng.uniform(0, 1)]) * H
            r = rng.uniform(160, 380)
            m = Image.new("L", (W // 4, H // 4), 0)
            dm = ImageDraw.Draw(m)
            pts = []
            for a in np.linspace(0, 2 * math.pi, 22, endpoint=False):
                rr = r * rng.uniform(0.7, 1.15) / 4
                pts.append((cx / 4 + math.cos(a) * rr, cy / 4 + math.sin(a) * rr * 0.8))
            dm.polygon(pts, fill=255)
            m = m.filter(ImageFilter.GaussianBlur(7))
            a = np.asarray(m.resize((W, H), Image.BICUBIC), np.float32) / 255.0
            rim = np.clip(a * (1 - a) * 4, 0, 1) ** 2
            amt = (a * 0.28 + rim * 0.22) * rng.uniform(0.6, 1.0)
            base = base * (1 - amt[..., None]) + col[None, None, :] * amt[..., None]
        # splatters
        sp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ds = ImageDraw.Draw(sp)
        for _ in range(140):
            col = cols[int(rng.integers(len(cols)))]
            x, y = rng.uniform(0, W), rng.uniform(0, H)
            if 30 < x < 1900 and 40 < y < 1000 and rng.uniform() < 0.75:
                continue   # most drops near the edges, the middle stays calm
            rr = rng.uniform(2, 9)
            ds.ellipse((x - rr, y - rr, x + rr, y + rr), fill=col + (int(rng.uniform(90, 170)),))
        sp = np.asarray(sp, np.float32)
        al = sp[..., 3:4] / 255.0
        base = base * (1 - al) + sp[..., :3] * al
        base *= np.clip(self.s.vign * 1.08, 0.8, 1.0)
        return np.clip(base, 0, 255)

    def background(self, d, t, b):
        i = self.bidx(b) if b["kind"] not in ("end",) else len(self.segs) - 1
        c = min(self.chap[i], len(self.papers) - 1)
        fr = self.papers[c]
        if b["kind"] == "zone" and c > 0:
            lt = t - b["t0"]
            if lt < 1.6:
                k = R.ease(lt / 1.6)
                fr = self.papers[c - 1] * (1 - k) + fr * k
        fr = fr.copy()
        cols = self.chap_cols(i)
        for x, y, sz, sp in self.flecks:
            px = (x * R.W + t * 9 * (0.3 + sp)) % R.W
            py = (y * R.H + math.sin(t * 0.3 + x * 9) * 30) % R.H
            col = np.array(cols[int(sz * 10) % len(cols)], np.float32) / 255.0 - 1.0
            self.s.add(fr, px, py, 2 if sz < 0.7 else 3, 60 * (0.4 + 0.6 * sp), col)
        return fr

    # ------------------------------------------------------------------ photo card decoration
    def stroke_img(self, col):
        return self.s.text_img(("stroke", col), lambda: self._stroke(col))

    def _stroke(self, col):
        x, y, w, h = R.CARD
        im = Image.new("RGBA", (w + 120, h + 120), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        rng = np.random.default_rng(sum(col))
        for k in range(22):   # dry-brush bristle lines behind the print
            yy = 50 + k * (h + 20) / 22 + rng.uniform(-6, 6)
            dr.line((rng.uniform(30, 70), yy, w + 120 - rng.uniform(10, 50), yy + rng.uniform(-10, 10)),
                    fill=col + (int(rng.uniform(50, 110)),), width=int(rng.uniform(14, 28)))
        return im.filter(ImageFilter.GaussianBlur(2))

    def tape(self, img, a):
        im = self.s.text_img("tape", self._tape)
        x, y, w, h = R.CARD
        self.s.paste(img, im, (int(x + w * 0.3 - im.width / 2), y - 28), a)

    def _tape(self):
        im = Image.new("RGBA", (230, 64), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rectangle((8, 10, 222, 54), fill=(238, 226, 196, 220))
        for k in range(10, 222, 8):
            dr.line((k, 10, k - 2, 14), fill=(205, 190, 150, 200))
            dr.line((k, 54, k + 2, 50), fill=(205, 190, 150, 200))
        return im.rotate(-3, expand=True, resample=Image.BICUBIC)

    # ------------------------------------------------------------------ swatch card
    def card_bg(self):
        return self.s.text_img("kbg", self._card_bg)

    def _card_bg(self):
        im = Image.new("RGBA", (PW + 40, PH + 40), (0, 0, 0, 0))
        sh = Image.new("L", im.size, 0)
        ImageDraw.Draw(sh).rounded_rectangle((16, 22, PW + 16, PH + 22), 18, fill=120)
        sh = sh.filter(ImageFilter.GaussianBlur(12))
        im = Image.composite(Image.new("RGBA", im.size, (60, 40, 30, 255)), im, sh)
        ImageDraw.Draw(im).rounded_rectangle((0, 0, PW, PH), 18, fill=(255, 253, 248, 255))
        return im

    def head(self, i):
        return self.s.text_img(("khead", i), lambda: self._head(i))

    def _head(self, i):
        s = self.segs[i]
        col = self.main_col(i)
        im = Image.new("RGBA", (PW, 200), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, PW, 64), 18, fill=col + (255,))
        dr.rectangle((0, 40, PW, 64), fill=col + (255,))
        lum = 0.3 * col[0] + 0.59 * col[1] + 0.11 * col[2]
        tc = (30, 26, 34) if lum > 150 else (255, 255, 255)
        dr.text((28, 32), "RENK KARTELASI", font=R.font(R.F_UI, 28), fill=tc, anchor="lm")
        dr.text((PW - 28, 32), f"RENK {self.no[i]:02d} / {len(self.cr_idx):02d}", font=R.font(R.F_UI, 28), fill=tc, anchor="rm")
        name = R.tr_upper(s["name"])
        f = R.font(R.F_ANTON, 60)
        while dr.textlength(name, font=f) > PW - 56 and f.size > 30:
            f = R.font(R.F_ANTON, f.size - 2)
        dr.text((28, 74), name, font=f, fill=INK)
        dr.text((30, 74 + int(f.size * 1.32)), s["latin"], font=R.font(R.F_IT, 30), fill=GREY)
        return im

    def chip(self, i, k):
        return self.s.text_img(("chip", i, k), lambda: self._chip(i, k))

    def _chip(self, i, k):
        lab, col = self.segs[i]["swatches"][k]
        col = tuple(col)
        cw, chh = 200, 262
        im = Image.new("RGBA", (cw + 12, chh + 12), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((6, 8, cw + 6, chh + 8), 10, fill=(0, 0, 0, 40))
        dr.rounded_rectangle((0, 0, cw, chh), 10, fill=(250, 248, 244, 255), outline=(220, 214, 206, 255), width=2)
        dr.rounded_rectangle((10, 10, cw - 10, 160), 6, fill=col + (255,))
        f = R.font(R.F_UI, 22)
        words, lines, cur = lab.split(), [], ""
        for w in words:
            nxt = (cur + " " + w).strip()
            if dr.textlength(nxt, font=f) > cw - 24 and cur:
                lines.append(cur)
                cur = w
            else:
                cur = nxt
        lines.append(cur)
        for n, l in enumerate(lines[:2]):
            dr.text((14, 168 + n * 26), l, font=f, fill=INK)
        dr.text((14, chh - 10), "#%02X%02X%02X" % col, font=R.font(R.F_ROBOTO, 20), fill=GREY, anchor="ls")
        return im

    def where(self, i):
        return self.s.text_img(("where", i), lambda: self._where(i))

    def _where(self, i):
        im = Image.new("RGBA", (PW, 70), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.text((28, 10), "NEREDE", font=R.font(R.F_UI, 22), fill=GREY)
        txt = self.segs[i].get("range", "")
        f = R.font(R.F_UI, 32)
        while dr.textlength(txt, font=f) > PW - 180 and f.size > 20:
            f = R.font(R.F_UI, f.size - 1)
        dr.text((150, 22), txt, font=f, fill=INK, anchor="lm")
        return im

    def seal(self, col):
        return self.s.text_img(("seal", col), lambda: self._seal(col))

    def _seal(self, col):
        im = Image.new("RGBA", (220, 220), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.ellipse((8, 8, 212, 212), fill=col + (235,))
        dr.ellipse((22, 22, 198, 198), outline=(255, 255, 255, 230), width=4)
        dr.text((110, 92), "PALETE", font=R.font(R.F_ANTON, 40), fill="white", anchor="mm")
        dr.text((110, 136), "EKLENDİ", font=R.font(R.F_ANTON, 40), fill="white", anchor="mm")
        return im.rotate(-12, resample=Image.BICUBIC)

    def creature_card(self, img, b, lt):
        i = b["i"]
        self.s.paste(img, self.head(i), (PX, PY), 1.0)
        n = len(self.segs[i].get("swatches", []))
        for k in range(min(n, 3)):
            a = R.ease((lt - 1.4 - k * 1.1) / 0.5)
            if a > 0:
                dy = int((1 - a) * 40)
                self.s.paste(img, self.chip(i, k), (PX + 24 + k * 220, PY + 196 + dy), a)
        aw = R.ease((lt - 5.0) / 0.6)
        if aw > 0:
            self.s.paste(img, self.where(i), (PX, PY + 484), aw)
        st0 = b["dur"] - 3.8
        if lt > st0:
            im = self.seal(self.main_col(i))
            k = R.ease((lt - st0) / 0.25)
            sc = 1.5 - 0.5 * k
            w, h = int(im.width * sc), int(im.height * sc)
            self.s.paste(img, im.resize((w, h), Image.BILINEAR),
                         (int(PX + PW - 130 - w / 2), int(PY + 560 - h / 2)), min(1.0, (lt - st0) / 0.15) * 0.95)

    def info_card(self, img, b):
        i = self.bidx(b)
        self.s.paste(img, self.s.text_img(("kinfo", b["kind"], i), lambda: self._info(b)), (PX, PY), 1.0)

    def _info(self, b):
        i = self.bidx(b)
        im = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        cols = self.chap_cols(i)
        done = sum(1 for c in self.cr_idx if c < i) if b["kind"] != "outro" else len(self.cr_idx)
        w = PW / len(cols)
        for k, c in enumerate(cols):   # header in the chapter's colours
            dr.rectangle((k * w, 0, (k + 1) * w, 64), fill=c + (255,))
        dr.rounded_rectangle((0, 0, PW, 64), 18, outline=(255, 253, 248, 255), width=0)
        dr.text((PW / 2, 150), "PALETTEKİ RENK", font=R.font(R.F_UI, 32), fill=GREY, anchor="mm")
        dr.text((PW / 2, 290), f"{done:02d} / {len(self.cr_idx):02d}", font=R.font(R.F_ANTON, 170), fill=INK, anchor="mm")
        dr.text((PW / 2, 450), "TÜRKİYE'NİN EN RENKLİ", font=R.font(R.F_ANTON, 46), fill=cols[0], anchor="mm")
        dr.text((PW / 2, 506), "HAYVANLARI", font=R.font(R.F_ANTON, 46), fill=cols[-1], anchor="mm")
        if b["kind"] in ("zone", "landmark", "travel"):
            zi = max([k for k in range(i + 1) if self.segs[k]["type"] == "zone"] or [i])
            dr.text((PW / 2, 580), f"BÖLÜM {self.chap[i] + 1} / {len(self.zones)} · {self.segs[zi].get('name', '')}",
                    font=R.font(R.F_UI, 28), fill=INK, anchor="mm")
        return im

    # ------------------------------------------------------------------ spectrum ribbon + portraits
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

    RX0, RX1 = 70, 1130          # ribbon x range (screen)

    def hx(self, hue):
        return self.RX0 + (self.RX1 - self.RX0) * min(max(hue, 0), 300) / 300.0

    def ribbon(self):
        return self.s.text_img("ribbon", self._ribbon)

    def _ribbon(self):
        w = self.RX1 - self.RX0
        im = Image.new("RGBA", (w + 40, 76), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        for x in range(w):
            c = hue_rgb(300 * x / w)
            dr.line((20 + x, 22, 20 + x, 44), fill=c + (70,))
        dr.text((60, 50), "SPEKTRUM", font=R.font(R.F_UI, 20), fill=GREY + (255,))
        dr.text((w + 20, 50), "KIRMIZIDAN MORA", font=R.font(R.F_UI, 20), fill=GREY + (255,), anchor="ra")
        return im

    def trail(self, upto):
        key = ("trail", int(upto))
        return self.s.text_img(key, lambda: self._trail(int(upto)))

    def _trail(self, upto):
        w = self.RX1 - self.RX0
        im = Image.new("RGBA", (w + 40, 60), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        rng = np.random.default_rng(5)
        jit = rng.uniform(-3, 3, w + 1)
        for x in range(min(upto, w)):
            c = hue_rgb(300 * x / w)
            dr.line((20 + x, 19 + jit[x], 20 + x, 47 - jit[x] * 0.6), fill=c + (255,))
        return im

    def spectrum(self, img, i, k, lt, t):
        met = [c for c in self.cr_idx if c < i or (c == i and k == "creature") or k == "outro"]
        cur = self.segs[i].get("hue") if k == "creature" else None
        prev = [self.segs[c].get("hue", 0) for c in self.cr_idx if c < i]
        h0 = prev[-1] if prev else 0
        h = h0 if cur is None else h0 + (cur - h0) * R.ease(lt / 2.5)
        if k == "outro":
            h = 300
        self.s.paste(img, self.ribbon(), (self.RX0 - 20, SY + 70), 1.0)
        bx = self.hx(h)
        self.s.paste(img, self.trail((bx - self.RX0) // 4 * 4), (self.RX0 - 20, SY + 70), 1.0)
        # paint brush tip
        dr = ImageDraw.Draw(img)
        dr.polygon([(bx, SY + 104), (bx - 10, SY + 124), (bx + 10, SY + 124)], fill=hue_rgb(h))
        dr.rectangle((bx - 7, SY + 124, bx + 7, SY + 138), fill=(190, 190, 196))
        dr.rectangle((bx - 6, SY + 138, bx + 6, SY + 158), fill=(150, 92, 52))
        r = 28
        N = max(len(self.cr_idx), 1)
        for c in met:
            hh = self.segs[c].get("hue", 0)
            hx = self.hx(hh)
            x = self.RX0 + (self.RX1 - self.RX0) * (self.cr_idx.index(c) + 0.5) / N
            y = SY + 36
            col = self.main_col(c)
            dr.line((x, y + r + 3, hx, SY + 90), fill=col, width=3)
            dr.ellipse((hx - 5, SY + 85, hx + 5, SY + 95), fill=col)
            th = self.thumb(c, r)
            if th is not None:
                self.s.paste(img, th, (int(x - r), int(y - r)), 1.0)
            rr = r + (3 * math.sin(t * 4) if c == i else 0)
            dr.ellipse((x - rr - 3, y - rr - 3, x + rr + 3, y + rr + 3), outline=col, width=5 if c == i else 4)

    # ------------------------------------------------------------------ painter's palette
    def palette(self, img, i, k, t):
        met = tuple(c for c in self.cr_idx if c < i or (c == i and k == "creature") or k == "outro")
        im = self.s.text_img(("pal", met), lambda: self._palette(met))
        self.s.paste(img, im, (PX - 10, PALY), 1.0)
        if k == "creature" and i in self.cr_idx:
            n = self.cr_idx.index(i)
            x, y = self.well(n)
            rr = 26 + 3 * math.sin(t * 4)
            ImageDraw.Draw(img).ellipse((PX - 10 + x - rr, PALY + y - rr, PX - 10 + x + rr, PALY + y + rr),
                                        outline=INK, width=3)

    def well(self, n):
        N = len(self.cr_idx)
        cols = (N + 1) // 2
        row, c = (0, n) if n < cols else (1, n - cols)
        return 64 + c * (470 / max(cols - 1, 1)) + (36 if row else 0), 52 + row * 66

    def _palette(self, met):
        im = Image.new("RGBA", (720, 170), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((10, 12, 708, 166), 70, fill=(60, 36, 20, 60))
        wood = Image.new("RGBA", im.size, (196, 150, 102, 255))
        dw = ImageDraw.Draw(wood)
        for y in range(18, 150, 11):     # wood grain
            dw.arc((-200, y - 40, 900, y + 30), 190, 350, fill=(178, 132, 88, 255), width=2)
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((4, 4, 700, 158), 70, fill=255)
        ImageDraw.Draw(m).ellipse((614, 56, 666, 108), fill=0)   # thumb hole
        im.paste(wood, (0, 0), m)
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((4, 4, 700, 158), 70, outline=(150, 104, 64, 255), width=3)
        dr.ellipse((614, 56, 666, 108), outline=(150, 104, 64, 255), width=3)
        for n, c in enumerate(self.cr_idx):
            x, y = self.well(n)
            dr.ellipse((x - 24, y - 22, x + 24, y + 22), fill=(236, 226, 210, 255), outline=(150, 112, 74, 255), width=2)
            if c in met:
                col = self.main_col(c)
                dr.ellipse((x - 20, y - 18, x + 18, y + 16), fill=col + (255,))
                dr.ellipse((x - 10, y - 12, x - 2, y - 6), fill=(255, 255, 255, 150))
        return im

    # ------------------------------------------------------------------ chapters and comparisons in the card area
    def chapter(self, seg, i):
        return self.s.text_img(("chapter", i), lambda: self._chapter(seg, i))

    def _chapter(self, seg, i):
        cw, ch = R.CARD[2], R.CARD[3]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        cols = [tuple(c) for c in seg.get("chapter_colors", DEFAULT[0])]
        rng = np.random.default_rng(i)
        for k, c in enumerate(cols):     # broad brush strokes behind the title
            y = ch * 0.30 + k * 60
            for _ in range(6):
                dr.line((rng.uniform(20, 80), y + rng.uniform(-18, 18), cw - rng.uniform(20, 80), y + rng.uniform(-18, 18)),
                        fill=c + (int(rng.uniform(120, 200)),), width=int(rng.uniform(26, 46)))
        im = im.filter(ImageFilter.GaussianBlur(1.5))
        dr = ImageDraw.Draw(im)
        dr.text((cw / 2, 90), f"BÖLÜM {self.chap[i] + 1} / {len(self.zones)}", font=R.font(R.F_UI, 54), fill=INK, anchor="mm")
        name = seg["name"]
        f = R.font(R.F_ANTON, 150)
        while dr.textlength(name, font=f) > cw - 120:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((cw / 2, ch * 0.42), name, font=f, fill="white", anchor="mm", stroke_width=6, stroke_fill=INK)
        sub = seg.get("range", "")
        f2 = R.font(R.F_UI, 46)
        while dr.textlength(sub, font=f2) > cw - 140:
            f2 = R.font(R.F_UI, f2.size - 2)
        dr.text((cw / 2, ch * 0.80), sub, font=f2, fill=INK, anchor="mm")
        for k, c in enumerate(cols):
            x = cw / 2 + (k - (len(cols) - 1) / 2) * 70
            dr.ellipse((x - 22, ch * 0.92 - 22, x + 22, ch * 0.92 + 22), fill=c + (255,))
        return im

    def bigchip(self, seg, i):
        return self.s.text_img(("bigchip", i), lambda: self._bigchip(seg))

    def _bigchip(self, seg):
        cw, ch = R.CARD[2], R.CARD[3]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        col = tuple(seg.get("color", [90, 70, 160]))
        w, h = 620, 580
        x0, y0 = (cw - w) / 2, (ch - h) / 2
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((x0 + 14, y0 + 18, x0 + w + 14, y0 + h + 18), 16, fill=(0, 0, 0, 60))
        dr.rounded_rectangle((x0, y0, x0 + w, y0 + h), 16, fill=(252, 250, 246, 255), outline=(220, 214, 206, 255), width=3)
        dr.rounded_rectangle((x0 + 20, y0 + 20, x0 + w - 20, y0 + 380), 10, fill=col + (255,))
        dr.text((x0 + 44, y0 + 54), seg.get("tag", "RENK BİLGİSİ"), font=R.font(R.F_UI, 32), fill="white")
        f = R.font(R.F_ANTON, 150)
        while dr.textlength(seg["value"], font=f) > w - 90:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((x0 + w / 2, y0 + 230), seg["value"], font=f, fill="white", anchor="mm")
        name = R.tr_upper(seg["name"])
        f2 = R.font(R.F_ANTON, 54)
        while dr.textlength(name, font=f2) > w - 60:
            f2 = R.font(R.F_ANTON, f2.size - 2)
        dr.text((x0 + 36, y0 + 410), name, font=f2, fill=INK)
        dr.text((x0 + 36, y0 + h - 30), "#%02X%02X%02X" % col, font=R.font(R.F_ROBOTO, 26), fill=GREY, anchor="ls")
        return im

    # ------------------------------------------------------------------ frame
    def draw(self, img, t, b, lt, default):
        k = b["kind"]
        if k == "end":
            default()
            return
        i = self.bidx(b)
        alpha = R.ease(lt / 0.6) * R.ease((b["dur"] - lt) / 0.6)
        if k in ("creature", "intro", "outro"):
            col = self.main_col(i) if k == "creature" else self.chap_cols(i)[0]
            x, y, w, h = R.CARD
            self.s.paste(img, self.stroke_img(col), (x - 60, y - 60), alpha * 0.9)
            default()
            self.tape(img, alpha)
        elif k == "landmark":
            self.s.paste(img, self.bigchip(b["seg"], i), (R.CARD[0], R.CARD[1]), alpha)
        elif k == "zone":
            im = self.chapter(b["seg"], i)
            wpx = int(im.width * min(1.0, lt / 1.8))          # painted from left to right
            if wpx > 4:
                self.s.paste(img, im.crop((0, 0, wpx, im.height)), (R.CARD[0], R.CARD[1]), R.ease((b["dur"] - lt) / 0.6))
        pa = 1.0 if t > R.COLD_OPEN + 1.2 else R.ease((t - R.COLD_OPEN) / 1.2)
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0)) if pa < 0.999 else None
        tgt = layer if layer is not None else img
        self.s.paste(tgt, self.card_bg(), (PX, PY), 1.0)
        if k == "creature":
            self.creature_card(tgt, b, lt)
        else:
            self.info_card(tgt, b)
        if layer is not None:
            self.s.paste(img, layer, (0, 0), pa)
            layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
            self.spectrum(layer, i, k, lt, t)
            self.palette(layer, i, k, t)
            self.s.paste(img, layer, (0, 0), pa)
        else:
            self.spectrum(img, i, k, lt, t)
            self.palette(img, i, k, t)
