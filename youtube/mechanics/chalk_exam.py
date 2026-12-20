"""Chalk exam: "the world's smartest animals" sit an intelligence exam in an old school classroom.

- Background: a real-looking green chalkboard (smudges, half-erased chalk scribbles, little chalk doodles of brains and
  question marks) in a wooden frame with a chalk tray; chalk dust drifts slowly through the light.
- The photo card is a print taped to the board with four strips of masking tape.
- Right: a cream "ZEKÂ KARNESİ" (intelligence report card) pinned to the board: student number "ÖĞRENCİ 05 / 11",
  name, latin name, class chip, then six skill rows (ALET KULLANIMI, AYNA TESTİ, HAFIZA, PLANLAMA, SORUN ÇÖZME,
  İLETİŞİM). The skills the narration proves are ticked one by one with a red pen; below a "KANIT" box writes the
  verified key number in big handwriting, and at the end of the segment the teacher's red "AFERİN!" stamp appears.
- Under the card: the "SINIF DEFTERİ" (class register), one desk name-tag per student. Empty desks show "?", every
  animal we have met takes its seat as a round portrait, so the classroom fills up during the film.
- Chapters (zone) are lessons: "DERS n / 3" and the lesson name are written on the board in chalk, letter by letter,
  and underlined; every lesson has its own chalk colour (yellow, pink, sky blue). Comparisons (landmark) are big
  yellow sticky notes.

script.json:
  "mechanic": "chalk_exam",
  "journey": {"meter": false, "card": [40, 64, 1120, 630], "sub_cx": 960, ...}, every segment "depth": 0
  creature: "cls": "KUŞ", "skills": ["HAFIZA", "PLANLAMA"], "proof": ["SAKLADIĞI TOHUM", "98.000"],
            optional "portrait": [cx, cy]
  zone: "range" = lesson subtitle; landmark: "value", optional "tag".
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import doc_render as R

SKILLS = ["ALET KULLANIMI", "AYNA TESTİ", "HAFIZA", "PLANLAMA", "SORUN ÇÖZME", "İLETİŞİM"]
CHALK = [(255, 232, 120), (255, 150, 196), (140, 214, 255)]   # lesson chalk colours
BOARD = np.array([30, 62, 48], np.float32)
PAPER = (246, 240, 222)
INK = (34, 40, 66)
RED = (214, 40, 46)
PX, PY, PW, PH = 1196, 52, 690, 800      # report card
REG_Y = 728                               # class register (under the card)


def chalkify(im, seed=0, holes=0.22):
    """Knock random holes into the alpha so text/lines look drawn with chalk."""
    arr = np.array(im)
    rng = np.random.default_rng(seed)
    n = rng.uniform(0, 1, arr.shape[:2])
    a = arr[..., 3].astype(np.float32)
    a = np.where(n < holes, a * 0.25, a * (0.78 + 0.22 * n))
    arr[..., 3] = np.clip(a, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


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
        self.nzones = max(1, sum(s["type"] == "zone" for s in segs))
        self.cr_idx = [i for i, s in enumerate(segs) if s["type"] == "creature"]
        self.no = {i: k + 1 for k, i in enumerate(self.cr_idx)}
        self.thumbs = {}
        self.board = self._board()
        rng = np.random.default_rng(11)
        self.dust = rng.uniform(0, 1, (90, 4))

    # ------------------------------------------------------------------ helpers
    def col(self, i):
        return CHALK[self.chap[min(i, len(self.chap) - 1)] % len(CHALK)]

    def bidx(self, b):
        return min(b.get("i", len(self.segs) - 1), len(self.segs) - 1)

    # ------------------------------------------------------------------ static chalkboard
    def _board(self):
        H, W = R.H, R.W
        rng = np.random.default_rng(4)
        base = np.broadcast_to(BOARD[None, None, :], (H, W, 3)).astype(np.float32).copy()
        # low-frequency smudges (old erasings)
        sm = Image.fromarray((rng.uniform(0, 255, (H // 40, W // 40))).astype(np.uint8)).resize((W, H), Image.BICUBIC)
        sm = np.asarray(sm.filter(ImageFilter.GaussianBlur(30)), np.float32) / 255.0
        base += ((sm - 0.5) * 26)[..., None]
        # fine grain
        base += rng.normal(0, 3.2, (H, W, 1)).astype(np.float32)
        # half-erased scribbles and doodles
        lay = Image.new("L", (W, H), 0)
        dr = ImageDraw.Draw(lay)
        f = R.font(R.F_UI, 46)
        for txt, x, y in (("? ? ?", 1300, 940), ("2 + 2 = 4", 120, 960), ("zekâ = ?", 760, 1000),
                          ("1 2 3 4 5 6 7 8 9", 300, 20), ("beyin", 1640, 10), ("?", 1890, 500), ("?", 8, 820)):
            dr.text((x, y), txt, font=f, fill=70)
        for _ in range(26):                     # erased swipes
            x, y = rng.uniform(0, W), rng.uniform(0, H)
            dr.arc((x - 220, y - 60, x + 220, y + 60), rng.uniform(0, 180), rng.uniform(190, 360), fill=26, width=34)
        for cx, cy in ((1150, 980), (60, 120)):  # tiny brain doodles
            for k in range(5):
                dr.arc((cx - 40 + k * 8, cy - 26, cx + 10 + k * 8, cy + 18), 180, 360, fill=60, width=3)
            dr.ellipse((cx - 44, cy - 30, cx + 56, cy + 30), outline=60, width=3)
        lay = lay.filter(ImageFilter.GaussianBlur(2.2))
        base += (np.asarray(lay, np.float32) / 255.0)[..., None] * np.array([190, 205, 195], np.float32)
        # vignette + wooden frame bottom with chalk tray
        base *= self.s.vign
        base[H - 34:, :] = np.array([92, 58, 34], np.float32) + rng.normal(0, 6, (34, W, 1)).astype(np.float32)
        base[H - 34:H - 30, :] = np.array([150, 104, 64], np.float32)
        for x in (420, 432, 980, 1530):         # chalk sticks on the tray
            base[H - 44:H - 34, x:x + 70] = np.array([236, 232, 220], np.float32)
        base[H - 44:H - 34, 1000:1070] = np.array([255, 220, 110], np.float32)
        return np.clip(base, 0, 255)

    def background(self, d, t, b):
        fr = self.board.copy()
        for x, y, sz, sp in self.dust:
            px = (x * R.W + math.sin(t * 0.25 + y * 7) * 40) % R.W
            py = (y * R.H + t * 6 * (0.3 + sp)) % (R.H - 40)
            self.s.add(fr, px, py, 1 if sz < 0.75 else 2, 70 * (0.3 + 0.7 * sp), (0.95, 0.97, 0.93))
        return fr

    # ------------------------------------------------------------------ masking tape on the card
    def tape(self, img, a):
        im = self.s.text_img("tape", self._tape)
        x, y, w, h = R.CARD
        for k, fx in enumerate((0.18, 0.50)):        # two strips along the top edge, clear of the photo credit
            self.s.paste(img, im[k], (int(x + w * fx - im[k].width / 2), y - 30), a)

    def _tape(self):
        out = []
        for ang in (-4, 3):
            im = Image.new("RGBA", (190, 62), (0, 0, 0, 0))
            dr = ImageDraw.Draw(im)
            dr.rectangle((8, 10, 182, 52), fill=(232, 214, 168, 215))
            for k in range(10, 182, 9):
                dr.line((k, 10, k - 2, 15), fill=(200, 180, 130, 200))
                dr.line((k, 52, k + 2, 47), fill=(200, 180, 130, 200))
            out.append(im.rotate(ang, expand=True, resample=Image.BICUBIC))
        return out

    # ------------------------------------------------------------------ report card
    def card_bg(self, col):
        return self.s.text_img(("kbg", col), lambda: self._card_bg(col))

    def _card_bg(self, col):
        im = Image.new("RGBA", (PW + 30, PH + 30), (0, 0, 0, 0))
        sh = Image.new("L", im.size, 0)
        ImageDraw.Draw(sh).rectangle((18, 22, PW + 18, PH + 22), fill=150)
        im.putalpha(sh.filter(ImageFilter.GaussianBlur(10)))
        im = Image.composite(Image.new("RGBA", im.size, (0, 0, 0, 255)), Image.new("RGBA", im.size, (0, 0, 0, 0)), im.getchannel("A"))
        dr = ImageDraw.Draw(im)
        dr.rectangle((0, 0, PW, PH), fill=PAPER + (255,))
        for y in range(196, PH - 10, 46):                 # notebook lines
            dr.line((0, y, PW, y), fill=(150, 180, 215, 90), width=2)
        dr.line((70, 0, 70, PH), fill=(225, 120, 120, 150), width=2)   # margin
        dr.rectangle((0, 0, PW, 70), fill=(36, 52, 92, 255))
        dr.text((PW / 2, 36), "ZEKÂ KARNESİ", font=R.font(R.F_ANTON, 44), fill=col, anchor="mm")
        dr.ellipse((PW / 2 - 14, -10, PW / 2 + 14, 18), fill=(200, 40, 40, 255))      # push-pin
        return im

    def card_head(self, i, col):
        return self.s.text_img(("khead", i), lambda: self._card_head(i, col))

    def _card_head(self, i, col):
        s = self.segs[i]
        im = Image.new("RGBA", (PW, 200), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.text((86, 82), f"ÖĞRENCİ {self.no[i]:02d} / {len(self.cr_idx):02d}", font=R.font(R.F_UI, 24), fill=(110, 110, 120))
        cls = s.get("cls", "")
        if cls:
            f = R.font(R.F_UI, 24)
            tw = dr.textlength(cls, font=f)
            dr.rounded_rectangle((PW - tw - 64, 76, PW - 28, 112), 8, outline=INK + (255,), width=2)
            dr.text((PW - tw - 46, 94), cls, font=f, fill=INK, anchor="lm")
        name = R.tr_upper(s["name"])
        f = R.font(R.F_ANTON, 56)
        while dr.textlength(name, font=f) > PW - 120 and f.size > 30:
            f = R.font(R.F_ANTON, f.size - 2)
        dr.text((86, 112), name, font=f, fill=INK)
        dr.text((88, 112 + f.size + 10), s["latin"], font=R.font(R.F_IT, 28), fill=(90, 90, 104))
        return im

    def skills_img(self, i, n):
        return self.s.text_img(("skills", i, n), lambda: self._skills(i, n))

    def _skills(self, i, n):
        has = self.segs[i].get("skills", [])
        ticked = [k for k in SKILLS if k in has][:n]
        im = Image.new("RGBA", (PW, 330), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.text((86, 2), "GÖZLENEN BECERİLER", font=R.font(R.F_UI, 22), fill=(120, 120, 130))
        for k, sk in enumerate(SKILLS):
            y = 36 + k * 46
            on = sk in has
            dr.rectangle((88, y + 6, 118, y + 36), outline=INK + (255,), width=3)
            dr.text((136, y + 21), sk, font=R.font(R.F_UI, 30), fill=INK if on else (160, 160, 170), anchor="lm")
            if sk in ticked:      # red pen tick, slightly over the box like a teacher's mark
                dr.line((86, y + 20, 102, y + 38), fill=RED, width=7)
                dr.line((102, y + 38, 132, y - 4), fill=RED, width=7)
        return im

    def proof_img(self, i):
        return self.s.text_img(("proof", i), lambda: self._proof(i))

    def _proof(self, i):
        lab, val = self.segs[i].get("proof", ["", ""])
        im = Image.new("RGBA", (PW, 190), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((86, 6, PW - 30, 180), 14, outline=RED + (255,), width=3)
        dr.rectangle((104, -2, 220, 20), fill=PAPER + (255,))
        dr.text((112, 8), "KANIT", font=R.font(R.F_UI, 24), fill=RED, anchor="lm")
        dr.text((110, 36), R.tr_upper(lab), font=R.font(R.F_UI, 26), fill=(90, 90, 104))
        f = R.font(R.F_ANTON, 80)
        while dr.textlength(val, font=f) > PW - 170 and f.size > 36:
            f = R.font(R.F_ANTON, f.size - 2)
        dr.text((110, 70), val, font=f, fill=RED)
        return im

    def stamp_img(self):
        return self.s.text_img("aferin", self._stamp)

    def _stamp(self):
        im = Image.new("RGBA", (330, 140), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((6, 6, 323, 133), 26, outline=RED + (255,), width=8)
        dr.text((165, 72), "AFERİN!", font=R.font(R.F_ANTON, 78), fill=RED + (255,), anchor="mm")
        im = chalkify(im, 3, 0.10)
        return im.rotate(10, expand=True, resample=Image.BICUBIC)

    def creature_card(self, img, b, lt, col):
        i = b["i"]
        self.s.paste(img, self.card_head(i, col), (PX, PY), 1.0)
        nsk = len([k for k in SKILLS if k in self.segs[i].get("skills", [])])
        shown = sum(lt > 2.0 + k * 1.3 for k in range(nsk))
        self.s.paste(img, self.skills_img(i, shown), (PX, PY + 214), 1.0)
        pa = R.ease((lt - (2.4 + nsk * 1.3)) / 0.8)
        if pa > 0:
            self.s.paste(img, self.proof_img(i), (PX, PY + 560), pa)
        st0 = b["dur"] - 4.0
        if lt > st0:
            im = self.stamp_img()
            k = R.ease((lt - st0) / 0.25)
            sc = 1.6 - 0.6 * k
            w, h = int(im.width * sc), int(im.height * sc)
            self.s.paste(img, im.resize((w, h), Image.BILINEAR), (int(PX + PW - 165 - w / 2), int(PY + 420 - h / 2)),
                         min(1.0, (lt - st0) / 0.15) * 0.92)

    def info_card(self, img, b, col):
        i = self.bidx(b)
        key = ("kinfo", b["kind"], i)
        self.s.paste(img, self.s.text_img(key, lambda: self._info(b, col)), (PX, PY), 1.0)

    def _info(self, b, col):
        i = self.bidx(b)
        im = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        done = sum(1 for c in self.cr_idx if c < i) if b["kind"] != "outro" else len(self.cr_idx)
        dr.text((PW / 2 + 30, 140), "SINAVA GİREN ÖĞRENCİ", font=R.font(R.F_UI, 30), fill=(110, 110, 120), anchor="mm")
        dr.text((PW / 2 + 30, 290), f"{done:02d} / {len(self.cr_idx):02d}", font=R.font(R.F_ANTON, 170), fill=INK, anchor="mm")
        dr.text((PW / 2 + 30, 470), "BUGÜNÜN DERSİ", font=R.font(R.F_UI, 30), fill=(110, 110, 120), anchor="mm")
        dr.text((PW / 2 + 30, 540), "HAYVANLARDA ZEKÂ", font=R.font(R.F_ANTON, 58), fill=RED, anchor="mm")
        if b["kind"] in ("zone", "landmark", "travel"):
            s = self.segs[i]
            zi = i if s["type"] == "zone" else max([k for k in range(i) if self.segs[k]["type"] == "zone"] or [i])
            dr.text((PW / 2 + 30, 650), f"DERS {self.chap[i] + 1} / {self.nzones}", font=R.font(R.F_UI, 34), fill=INK, anchor="mm")
            dr.text((PW / 2 + 30, 705), self.segs[zi].get("name", ""), font=R.font(R.F_UI, 30), fill=(90, 90, 104), anchor="mm")
        return im

    # ------------------------------------------------------------------ class register under the card
    def thumb(self, i, r):
        key = (i, r)
        if key not in self.thumbs:
            ms = self.s.photos.get(f"{i:02d}") or []
            if not ms:
                return None
            ph = Image.open(self.s.doc / "photos" / ms[0]["file"]).convert("RGB")
            cx, cy = self.segs[i].get("portrait", [0.5, 0.45])
            side = int(min(ph.width, ph.height) * self.segs[i].get("portrait_zoom", 0.7))
            x0 = int(min(max(cx * ph.width - side / 2, 0), ph.width - side))
            y0 = int(min(max(cy * ph.height - side / 2, 0), ph.height - side))
            im = ph.crop((x0, y0, x0 + side, y0 + side)).resize((2 * r, 2 * r), Image.LANCZOS).convert("RGBA")
            m = Image.new("L", (2 * r, 2 * r), 0)
            ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
            im.putalpha(m)
            self.thumbs[key] = im
        return self.thumbs[key]

    def register(self, img, now, seated_now, col, t):
        met = [i for i in self.cr_idx if i < now or (i == now and seated_now)]
        im = self.s.text_img(("reg", tuple(met), col), lambda: self._register(met, col))
        self.s.paste(img, im, (R.CARD[0], REG_Y), 1.0)
        if now in self.cr_idx:
            k = self.cr_idx.index(now)
            cx = self.slot_x(k)
            r = 40 + 3 * math.sin(t * 4)
            ImageDraw.Draw(img).ellipse((R.CARD[0] + cx - r, REG_Y + 64 - r, R.CARD[0] + cx + r, REG_Y + 64 + r), outline=col, width=4)

    def slot_x(self, k):
        n = len(self.cr_idx)
        step = (R.CARD[2] - 40) / n
        return 20 + step * (k + 0.5)

    def _register(self, met, col):
        cw = R.CARD[2]
        im = Image.new("RGBA", (cw, 130), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        lab = Image.new("RGBA", (cw, 30), (0, 0, 0, 0))
        ImageDraw.Draw(lab).text((6, 0), f"SINIF DEFTERİ   {len(met):02d} / {len(self.cr_idx):02d}", font=R.font(R.F_UI, 24), fill=col + (255,))
        im.alpha_composite(chalkify(lab, 7, 0.12))
        r = 32
        for k, i in enumerate(self.cr_idx):
            cx, cy = self.slot_x(k), 64
            if i in met:
                th = self.thumb(i, r)
                if th is not None:
                    im.alpha_composite(th, (int(cx - r), int(cy - r)))
                dr.ellipse((cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2), outline=col + (255,), width=3)
            else:
                dr.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(230, 235, 225, 110), width=3)
                dr.text((cx, cy), "?", font=R.font(R.F_ANTON, 36), fill=(230, 235, 225, 120), anchor="mm")
            dr.text((cx, cy + r + 16), f"{k + 1:02d}", font=R.font(R.F_UI, 20), fill=(230, 235, 225, 170), anchor="mm")
        return im

    # ------------------------------------------------------------------ lessons and sticky notes in the card area
    def lesson(self, seg, i, col):
        return self.s.text_img(("lesson", i), lambda: self._lesson(seg, i, col))

    def _lesson(self, seg, i, col):
        cw, ch = R.CARD[2], R.CARD[3]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.text((cw / 2, 110), f"DERS {self.chap[i] + 1} / {self.nzones}", font=R.font(R.F_UI, 58), fill=(240, 244, 236), anchor="mm")
        name = seg["name"]
        f = R.font(R.F_ANTON, 150)
        while dr.textlength(name, font=f) > cw - 120:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((cw / 2, ch * 0.46), name, font=f, fill=col, anchor="mm")
        tw = dr.textlength(name, font=f)
        dr.line((cw / 2 - tw / 2, ch * 0.46 + f.size * 0.62, cw / 2 + tw / 2, ch * 0.46 + f.size * 0.58), fill=col, width=8)
        sub = seg.get("range", "")
        f2 = R.font(R.F_UI, 44)
        while dr.textlength(sub, font=f2) > cw - 140:
            f2 = R.font(R.F_UI, f2.size - 2)
        dr.text((cw / 2, ch * 0.80), sub, font=f2, fill=(240, 244, 236), anchor="mm")
        return chalkify(im, i)

    def sticky(self, seg, i):
        return self.s.text_img(("sticky", i), lambda: self._sticky(seg))

    def _sticky(self, seg):
        cw, ch = R.CARD[2], R.CARD[3]
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        side = 560
        x0, y0 = (cw - side) / 2, (ch - side) / 2 + 10
        note = Image.new("RGBA", (side + 40, side + 40), (0, 0, 0, 0))
        dn = ImageDraw.Draw(note)
        dn.rectangle((26, 30, side + 26, side + 30), fill=(0, 0, 0, 120))
        note = note.filter(ImageFilter.GaussianBlur(9))
        dn = ImageDraw.Draw(note)
        dn.rectangle((10, 10, side + 10, side + 10), fill=(255, 226, 90, 255))
        dn.rectangle((10, 10, side + 10, 70), fill=(245, 212, 70, 255))
        dn.text((side / 2 + 10, 44), seg.get("tag", "KIYAS"), font=R.font(R.F_UI, 34), fill=INK, anchor="mm")
        f = R.font(R.F_ANTON, 170)
        while dn.textlength(seg["value"], font=f) > side - 50:
            f = R.font(R.F_ANTON, f.size - 6)
        dn.text((side / 2 + 10, side / 2 + 10), seg["value"], font=f, fill=RED, anchor="mm")
        name = R.tr_upper(seg["name"])
        f2 = R.font(R.F_UI, 40)
        while dn.textlength(name, font=f2) > side - 50:
            f2 = R.font(R.F_UI, f2.size - 2)
        dn.text((side / 2 + 10, side - 50), name, font=f2, fill=INK, anchor="mm")
        note = note.rotate(-3, expand=False, resample=Image.BICUBIC)
        im.alpha_composite(note, (int(x0 - 10), int(y0 - 10)))
        return im

    # ------------------------------------------------------------------ frame
    def draw(self, img, t, b, lt, default):
        k = b["kind"]
        if k == "end":
            default()
            return
        i = self.bidx(b)
        col = self.col(i)
        alpha = R.ease(lt / 0.6) * R.ease((b["dur"] - lt) / 0.6)
        if k in ("creature", "intro", "outro"):
            default()
            self.tape(img, alpha)
        elif k == "landmark":
            if self.s.photos.get(f"{i:02d}") and lt > 5.0:
                default()
                self.tape(img, alpha)
            else:
                self.s.paste(img, self.sticky(b["seg"], i), (R.CARD[0], R.CARD[1]), alpha)
        elif k == "zone":
            im = self.lesson(b["seg"], i, col)
            wpx = int(im.width * min(1.0, lt / 2.2))          # written on the board from left to right
            if wpx > 4:
                self.s.paste(img, im.crop((0, 0, wpx, im.height)), (R.CARD[0], R.CARD[1]), R.ease((b["dur"] - lt) / 0.6))
        pa = 1.0 if t > R.COLD_OPEN + 1.2 else R.ease((t - R.COLD_OPEN) / 1.2)
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0)) if pa < 0.999 else None
        tgt = layer if layer is not None else img
        self.s.paste(tgt, self.card_bg(col), (PX, PY), 1.0)
        if k == "creature":
            self.creature_card(tgt, b, lt, col)
        else:
            self.info_card(tgt, b, col)
        now = i if k != "outro" else 10 ** 6
        self.register(tgt, now, (k == "creature" and lt > b["dur"] - 4.0) or k == "outro", col, t)
        if layer is not None:
            self.s.paste(img, layer, (0, 0), pa)
