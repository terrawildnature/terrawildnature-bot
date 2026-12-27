"""Decibel meter: "Dünyanın en gürültülü hayvanları" measured with a handheld sound level meter in a recording booth.

- Background: a dark recording booth wall in the colour of the current chapter (forest green for loud calls measured at
  one metre, amber for calls heard kilometres away, deep navy for the underwater chapter): an oscilloscope graticule,
  acoustic foam wedges along the top and bottom edges and slow sound ripples that spread out from behind the photo card.
- The photo card gets a blinking red "● KAYIT" tag with a running recording timer.
- Right: a handheld sound level meter (rubber bumper in the chapter colour):
  * analog gauge whose scale changes with the chapter (dB in air 40-140, range in km 0-10, dB under water 80-240) with
    green / yellow / red bands; the needle swings to the animal's value with a spring overshoot and trembles while the
    narrator speaks; animals without a measured value leave the needle at rest ("ÖLÇÜM YOK" lamp),
  * a small green oscilloscope screen whose waveform grows with the voice and the animal's loudness,
  * an LCD readout (value, unit, what was measured) and the record card ("KAYIT 05 / 10", name, latin name),
  * three mode lamps (HAVA dB · MENZİL km · SU ALTI dB): the active chapter is lit.
- Under the card: the "KAYIT ŞERİDİ": one slot per animal on a tape line with a moving play head; every recorded animal
  appears there as a round portrait with its value, the current one sends out pulsing rings.
- Chapters (zone): oscilloscope title card ("BÖLÜM n / 3", name, sub line, a live sine wave in the chapter colour).
  Comparisons (landmark) without photos: a big LCD panel with the value, the name and a tag.

script.json:
  "mechanic": "decibel_meter", "journey": {"meter": false, "card": [40, 60, 1120, 630], "sub_cx": 960, ...}
  zone: "range" = sub line, "scale": {"label": "dB · HAVA", "min": 40, "max": 140, "ticks": [...],
        "bands": [[from, to, [r,g,b]], ...]}, "mode": 0|1|2 (lit mode lamp), "color": [r,g,b]
  creature / landmark: "gauge": number or null (needle value on the chapter scale), "lcd": "125", "unit": "dB",
        "lcd_sub": "1 METREDE", optional "portrait": [cx, cy], "portrait_zoom"; landmark also "value", "tag"
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import doc_render as R

PX, PY, PW, PH = 1188, 28, 700, 834            # the meter
GX, GY, GR = PX + PW // 2, PY + 356, 210        # gauge hub and radius
CHORD = 128                                     # the dial face is cut flat this far below the hub
A0, A1 = 205.0, -25.0                           # gauge sweep (degrees, counter-clockwise from +x)
SY = 712                                        # recording strip (under the card)
BASES = [(8, 22, 18), (30, 20, 8), (5, 16, 32)]
DEF_COLS = [(84, 226, 130), (255, 178, 40), (60, 200, 245)]
LCD_BG = (176, 196, 150)
LCD_INK = (28, 40, 24)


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
        self.zones = [s for s in segs if s["type"] == "zone"] or [{"name": "-"}]
        self.cr_idx = [i for i, s in enumerate(segs) if s["type"] == "creature"]
        self.no = {i: k + 1 for k, i in enumerate(self.cr_idx)}
        self.thumbs = {}
        self.walls = {}
        rng = np.random.default_rng(7)
        self.ph = rng.uniform(0, 2 * math.pi, 6)

    # ------------------------------------------------------------------ helpers
    def bidx(self, b):
        return min(b.get("i", len(self.segs) - 1), len(self.segs) - 1)

    def zone(self, i):
        return self.zones[min(self.chap[i], len(self.zones) - 1)]

    def col(self, i):
        z = self.zone(i)
        return tuple(z.get("color", DEF_COLS[min(self.chap[i], 2)]))

    def scale(self, i):
        return self.zone(i).get("scale", {"label": "dB", "min": 0, "max": 140, "ticks": [0, 20, 40, 60, 80, 100, 120, 140]})

    def ang(self, v, sc):
        u = (v - sc["min"]) / float(sc["max"] - sc["min"])
        u = min(max(u, -0.02), 1.03)
        return math.radians(A0 + (A1 - A0) * u)

    def voice_on(self, b, t):
        if "voice" not in b:
            return 0.0
        vt = t - b["voice"]
        for s0, s1, _ in b.get("subs", []):
            if s0 - 0.05 <= vt <= s1 + 0.1:
                return 1.0
        return 0.0

    def loud(self, i):
        s = self.segs[i]
        g = s.get("gauge")
        if g is None:
            return 0.35
        sc = self.scale(i)
        return 0.35 + 0.65 * min(max((g - sc["min"]) / float(sc["max"] - sc["min"]), 0), 1)

    def last_gauge(self, i):
        """Needle value of the latest segment up to i (in i's chapter) that has a gauge."""
        c = self.chap[i]
        for k in range(i, -1, -1):
            if self.chap[k] != c:
                break
            if self.segs[k].get("gauge") is not None and self.segs[k]["type"] in ("creature", "landmark"):
                return self.segs[k]["gauge"]
        return None

    # ------------------------------------------------------------------ booth wall
    def wall(self, c):
        if c not in self.walls:
            self.walls[c] = self._wall(c)
        return self.walls[c]

    def _wall(self, c):
        H, W = R.H, R.W
        base = np.array(BASES[min(c, 2)], np.float32)
        col = tuple(self.zones[min(c, len(self.zones) - 1)].get("color", DEF_COLS[min(c, 2)]))
        rng = np.random.default_rng(40 + c)
        yy = np.linspace(0, 1, H)[:, None, None]
        fr = base[None, None, :] * (0.75 + 0.5 * (1 - abs(yy - 0.45) * 1.6)) + rng.normal(0, 2.0, (H, W, 1))
        fr = np.broadcast_to(fr, (H, W, 3)).astype(np.float32).copy()
        im = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).convert("RGBA")
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dr = ImageDraw.Draw(lay)
        for x in range(0, W, 48):              # oscilloscope graticule
            dr.line((x, 0, x, H), fill=col + (16 if x % 240 else 34,), width=1)
        for y in range(0, H, 48):
            dr.line((0, y, W, y), fill=col + (16 if y % 240 else 34,), width=1)
        for x in range(0, W, 12):              # minor ticks on the centre axes
            dr.line((x, 538, x, 546), fill=col + (40,))
        for k in range(0, W + 80, 80):         # acoustic foam wedges, top and bottom edges
            for (y0, y1) in ((0, 26), (H - 26, H)):
                dr.polygon([(k, y0), (k + 40, y1 if y0 == 0 else y0), (k + 80, y0)] if y0 == 0 else
                           [(k, y1), (k + 40, y0), (k + 80, y1)], fill=(0, 0, 0, 90))
                dr.line((k + 40, y0, k + 40, y1), fill=col + (22,))
        im.alpha_composite(lay)
        fr = np.asarray(im.convert("RGB"), np.float32) * np.clip(self.s.vign * 1.1, 0.55, 1.0)
        return Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8))

    def background(self, d, t, b):
        i = self.bidx(b) if b["kind"] != "end" else len(self.segs) - 1
        c = min(self.chap[i], len(self.zones) - 1)
        img = self.wall(c).copy()
        if b["kind"] == "zone" and c > 0:
            lt = t - b["t0"]
            if lt < 1.4:
                img = Image.blend(self.wall(c - 1), img, R.ease(lt / 1.4))
        col = self.col(i)
        # slow sound ripples from behind the photo card
        dr = ImageDraw.Draw(img)
        cx, cy = R.CARD[0] + R.CARD[2] / 2, R.CARD[1] + R.CARD[3] / 2
        for k in range(4):
            ph = (t * 0.22 + k / 4.0) % 1.0
            r = 380 + ph * 900
            a = (1 - ph) ** 2
            c2 = tuple(int(BASES[min(c, 2)][n] + (col[n] - BASES[min(c, 2)][n]) * 0.22 * a) for n in range(3))
            dr.ellipse((cx - r, cy - r * 0.7, cx + r, cy + r * 0.7), outline=c2, width=3)
        return img

    # ------------------------------------------------------------------ meter body
    def body(self, c):
        return self.s.text_img(("body", c), lambda: self._body(c))

    def _body(self, c):
        col = tuple(self.zones[min(c, len(self.zones) - 1)].get("color", DEF_COLS[min(c, 2)]))
        im = Image.new("RGBA", (PW + 50, PH + 50), (0, 0, 0, 0))
        sh = Image.new("L", im.size, 0)
        ImageDraw.Draw(sh).rounded_rectangle((18, 26, PW + 18, PH + 26), 44, fill=170)
        im = Image.composite(Image.new("RGBA", im.size, (0, 0, 0, 255)), im, sh.filter(ImageFilter.GaussianBlur(14)))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, PW, PH), 44, fill=col + (255,))                       # rubber bumper
        dr.rounded_rectangle((14, 14, PW - 14, PH - 14), 34, fill=(30, 32, 36, 255))       # graphite face
        dr.rounded_rectangle((14, 14, PW - 14, 70), 34, fill=(22, 23, 26, 255))
        dr.rectangle((14, 44, PW - 14, 70), fill=(22, 23, 26, 255))
        dr.text((44, 42), "SES ÖLÇER", font=R.font(R.F_ANTON, 34), fill=(235, 235, 235), anchor="lm")
        dr.text((228, 44), "TW-240 · dB / km", font=R.font(R.F_ROBOTO, 22), fill=(150, 150, 156), anchor="lm")
        return im

    def dial(self, c):
        return self.s.text_img(("dial", c), lambda: self._dial(c))

    def _dial(self, c):
        z = self.zones[min(c, len(self.zones) - 1)]
        sc = z.get("scale", {"label": "dB", "min": 0, "max": 140, "ticks": [0, 20, 40, 60, 80, 100, 120, 140]})
        sz = 2 * GR + 80
        im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        o = sz / 2
        m = Image.new("L", (sz, sz), 0)
        dm = ImageDraw.Draw(m)
        dm.ellipse((o - GR - 22, o - GR - 22, o + GR + 22, o + GR + 22), fill=255)
        dm.rectangle((0, o + CHORD, sz, sz), fill=0)
        face = Image.new("RGBA", (sz, sz), (12, 12, 14, 255))
        im.paste(face, (0, 0), m)
        m2 = Image.new("L", (sz, sz), 0)
        dm2 = ImageDraw.Draw(m2)
        dm2.ellipse((o - GR - 16, o - GR - 16, o + GR + 16, o + GR + 16), fill=255)
        dm2.rectangle((0, o + CHORD - 6, sz, sz), fill=0)
        im.paste(Image.new("RGBA", (sz, sz), (236, 232, 220, 255)), (0, 0), m2)
        dr = ImageDraw.Draw(im)
        for a, bb, bc in z.get("bands", []):        # coloured bands
            a0, a1 = math.degrees(self.ang(a, sc)), math.degrees(self.ang(bb, sc))
            dr.arc((o - GR + 6, o - GR + 6, o + GR - 6, o + GR - 6), -a0, -a1, fill=tuple(bc) + (255,), width=18)
        span = sc["max"] - sc["min"]
        minor = span / 40.0
        for k in range(41):
            v = sc["min"] + k * minor
            a = self.ang(v, sc)
            r0 = GR - 30 if k % 5 else GR - 44
            dr.line((o + math.cos(a) * r0, o - math.sin(a) * r0, o + math.cos(a) * (GR - 14), o - math.sin(a) * (GR - 14)),
                    fill=(30, 30, 34, 255), width=2 if k % 5 else 4)
        f = R.font(R.F_ANTON, 34)
        for v in sc["ticks"]:
            a = self.ang(v, sc)
            r = GR - 76
            dr.text((o + math.cos(a) * r, o - math.sin(a) * r), f"{v:g}", font=f, fill=(30, 30, 34), anchor="mm")
        dr.text((o, o + 62), sc["label"], font=R.font(R.F_UI, 30), fill=(60, 60, 64), anchor="mm")
        dr.text((o, o + 98), R.tr_upper(z.get("name", "")), font=R.font(R.F_UI, 22), fill=(120, 118, 112), anchor="mm")
        return im

    def needle(self, img, v, sc, jitter):
        a = self.ang(v, sc) + jitter
        dr = ImageDraw.Draw(img)
        L = GR - 26
        tip = (GX + math.cos(a) * L, GY - math.sin(a) * L)
        back = (GX - math.cos(a) * 46, GY + math.sin(a) * 46)
        nx, ny = -math.sin(a) * 6, -math.cos(a) * 6
        dr.polygon([(back[0] + nx, back[1] + ny), tip, (back[0] - nx, back[1] - ny)], fill=(220, 30, 30))
        dr.ellipse((GX - 22, GY - 22, GX + 22, GY + 22), fill=(24, 24, 28), outline=(200, 200, 200), width=3)

    # ------------------------------------------------------------------ scope, LCD and record card
    def scope(self, img, t, amp, col):
        x0, y0, w, h = PX + 34, PY + 494, PW - 68, 76
        dr = ImageDraw.Draw(img)
        dr.rounded_rectangle((x0, y0, x0 + w, y0 + h), 12, fill=(6, 20, 12), outline=(70, 80, 72), width=3)
        for k in range(1, 8):
            dr.line((x0 + k * w / 8, y0 + 4, x0 + k * w / 8, y0 + h - 4), fill=(20, 52, 32))
        dr.line((x0 + 4, y0 + h / 2, x0 + w - 4, y0 + h / 2), fill=(26, 66, 40))
        xs = np.linspace(0, 1, 160)
        env = np.sin(np.pi * xs) ** 0.6
        y = (np.sin(xs * 31 + t * 9 + self.ph[0]) * 0.55 + np.sin(xs * 73 - t * 13 + self.ph[1]) * 0.3
             + np.sin(xs * 151 + t * 21 + self.ph[2]) * 0.15 * amp) * env * amp * (h / 2 - 8)
        pts = [(x0 + 6 + (w - 12) * x, y0 + h / 2 + yy) for x, yy in zip(xs, y)]
        dr.line(pts, fill=(60, 120, 80), width=6)
        dr.line(pts, fill=col if amp > 0.2 else (120, 230, 150), width=2)
        dr.text((x0 + 12, y0 + 8), "DALGA", font=R.font(R.F_ROBOTO, 16), fill=(90, 160, 110))

    def lcd(self, i, kind):
        return self.s.text_img(("lcd", i, kind), lambda: self._lcd(i, kind))

    def _lcd(self, i, kind):
        s = self.segs[i]
        w, h = PW - 68, 116
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, w - 1, h - 1), 12, fill=LCD_BG + (255,), outline=(70, 80, 72, 255), width=3)
        if kind in ("creature", "landmark") and s.get("lcd"):
            val, unit, sub = s["lcd"], s.get("unit", ""), s.get("lcd_sub", "")
        else:
            met = len([c for c in self.cr_idx if c < i]) if kind != "outro" else len(self.cr_idx)
            val, unit, sub = f"{met:02d}", f"/ {len(self.cr_idx):02d}", "KAYDEDİLEN HAYVAN"
        f = R.font(R.F_ANTON, 86)
        while dr.textlength(val, font=f) > w - 250 and f.size > 40:
            f = R.font(R.F_ANTON, f.size - 4)
        dr.text((24, 58), "".join("8" if ch.isdigit() else ch for ch in val), font=f, fill=(160, 180, 136), anchor="lm")   # unlit segments
        dr.text((24, 58), val, font=f, fill=LCD_INK, anchor="lm")
        tw = dr.textlength(val, font=f)
        dr.text((40 + tw, 78), unit, font=R.font(R.F_ANTON, 40), fill=LCD_INK, anchor="ls")
        fs = R.font(R.F_UI, 24)
        lines, cur = [], ""
        for wd in sub.split():
            nxt = (cur + " " + wd).strip()
            if dr.textlength(nxt, font=fs) > 230 and cur:
                lines.append(cur)
                cur = wd
            else:
                cur = nxt
        lines.append(cur)
        for k, l in enumerate(lines[:3]):
            dr.text((w - 20, 58 + (k - (min(len(lines), 3) - 1) / 2) * 28), l, font=fs, fill=LCD_INK, anchor="rm")
        return im

    def card_info(self, i, kind):
        return self.s.text_img(("rec", i, kind), lambda: self._card_info(i, kind))

    def _card_info(self, i, kind):
        s = self.segs[i]
        w = PW - 68
        im = Image.new("RGBA", (w, 120), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        col = self.col(i)
        if kind == "creature":
            top, name, sub = f"KAYIT {self.no[i]:02d} / {len(self.cr_idx):02d}", R.tr_upper(s["name"]), s["latin"]
        elif kind == "landmark":
            top, name, sub = s.get("tag", "KIYAS"), R.tr_upper(s["name"]), ""
        elif kind == "zone":
            top, name, sub = f"BÖLÜM {self.chap[i] + 1} / {len(self.zones)}", s["name"], s.get("range", "")
        else:
            top, name, sub = "SES ÖLÇER", "EN GÜRÜLTÜLÜ HAYVANLAR", "Kayıt başlıyor" if kind == "intro" else "Kayıt tamamlandı"
        dr.text((0, 14), top, font=R.font(R.F_UI, 24), fill=col, anchor="lm")
        f = R.font(R.F_ANTON, 46)
        while dr.textlength(name, font=f) > w and f.size > 26:
            f = R.font(R.F_ANTON, f.size - 2)
        dr.text((0, 30), name, font=f, fill=(240, 240, 240))
        if sub:
            dr.text((2, 30 + int(f.size * 1.32)), sub, font=R.font(R.F_IT, 28), fill=(170, 172, 178))
        return im

    def modes(self, img, c, t):
        labels = ["HAVA · dB", "MENZİL · km", "SU ALTI · dB"]
        dr = ImageDraw.Draw(img)
        w = (PW - 68) / 3
        for k, lab in enumerate(labels):
            x = PX + 34 + k * w
            on = k == min(c, 2)
            lc = tuple(self.zones[min(k, len(self.zones) - 1)].get("color", DEF_COLS[k])) if on else (70, 72, 78)
            dr.rounded_rectangle((x + 4, PY + 80, x + w - 4, PY + 118), 10, fill=(18, 19, 22), outline=lc, width=2)
            dr.ellipse((x + 16, PY + 92, x + 30, PY + 106), fill=lc)
            dr.text((x + 40, PY + 99), lab, font=R.font(R.F_UI, 22), fill=(230, 230, 230) if on else (120, 122, 128), anchor="lm")

    # ------------------------------------------------------------------ recording strip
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

    def strip_bg(self, met, c):
        return self.s.text_img(("strip", met, c), lambda: self._strip(met, c))

    def _strip(self, met, c):
        im = Image.new("RGBA", (R.W, 170), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((self.RX0 - 60, 6, self.RX1 + 60, 160), 22, fill=(0, 0, 0, 120))
        dr.text((self.RX0 - 36, 24), "KAYIT ŞERİDİ", font=R.font(R.F_UI, 20), fill=(190, 190, 196, 255), anchor="lm")
        dr.line((self.RX0 - 30, 74, self.RX1 + 30, 74), fill=(120, 120, 126, 255), width=3)
        r = 36
        for n, i in enumerate(self.cr_idx):
            x = self.slot_x(n)
            col = self.col(i)
            if i in met:
                th = self.thumb(i, r)
                if th is not None:
                    im.alpha_composite(th, (int(x - r), 74 - r))
                dr.ellipse((x - r - 3, 71 - r, x + r + 3, 77 + r), outline=col + (255,), width=4)
                s = self.segs[i]
                txt = f"{s.get('lcd', '')} {s.get('unit', '')}".strip()
                f = R.font(R.F_ANTON, 26)
                while dr.textlength(txt, font=f) > 96 and f.size > 16:
                    f = R.font(R.F_ANTON, f.size - 1)
                dr.text((x, 136), txt, font=f, fill=(240, 240, 240, 255), anchor="mm")
            else:
                dr.ellipse((x - r, 74 - r, x + r, 74 + r), fill=(26, 28, 32, 230), outline=(80, 82, 88, 255), width=3)
                dr.text((x, 74), "?", font=R.font(R.F_ANTON, 36), fill=(90, 92, 98, 255), anchor="mm")
        return im

    def strip(self, img, i, k, lt, t, dur):
        met = tuple(c for c in self.cr_idx if c < i or (c == i and k == "creature" and lt > 1.2) or k == "outro")
        c = min(self.chap[i], len(self.zones) - 1)
        self.s.paste(img, self.strip_bg(met, c), (0, SY), 1.0)
        dr = ImageDraw.Draw(img)
        done = [self.cr_idx.index(m) for m in met]
        if k == "creature" and i in self.cr_idx:
            n = self.cr_idx.index(i)
            x = self.slot_x(n)
            col = self.col(i)
            for q in range(3):                     # pulsing rings around the animal being recorded
                ph = (t * 0.9 + q / 3.0) % 1.0
                rr = 40 + ph * 34
                a = int(255 * (1 - ph))
                dr.ellipse((x - rr, SY + 74 - rr, x + rr, SY + 74 + rr), outline=col if a > 120 else tuple(int(v * 0.6) for v in col), width=3)
            hx = x
        else:
            hx = self.slot_x(max(done)) + 50 if done else self.RX0 - 30
            if k == "outro":
                hx = self.RX1 + 30
        if k == "creature" and i in self.cr_idx:   # play head above the slot being recorded
            dr.polygon([(hx - 10, SY + 16), (hx + 10, SY + 16), (hx, SY + 30)], fill=(230, 40, 40))
        else:
            dr.polygon([(hx - 9, SY + 40), (hx + 9, SY + 40), (hx, SY + 54)], fill=(230, 40, 40))
            dr.line((hx, SY + 54, hx, SY + 100), fill=(230, 40, 40), width=3)

    # ------------------------------------------------------------------ card-area panels
    def rec_tag(self, img, lt, a):
        x, y = R.CARD[0] + 22, R.CARD[1] + 20
        im = self.s.text_img(("rectag", int(lt)), lambda: self._rec_tag(int(lt)))
        self.s.paste(img, im, (x, y), a)
        if int(lt * 2) % 2 == 0:
            ImageDraw.Draw(img).ellipse((x + 16, y + 13, x + 34, y + 31), fill=(240, 30, 30))

    def _rec_tag(self, sec):
        im = Image.new("RGBA", (200, 44), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, 199, 43), 12, fill=(0, 0, 0, 150))
        dr.ellipse((16, 13, 34, 31), outline=(240, 30, 30, 255), width=2)
        dr.text((46, 22), f"KAYIT  {sec // 60:02d}:{sec % 60:02d}", font=R.font(R.F_UI, 24), fill="white", anchor="lm")
        return im

    def chapter(self, seg, i):
        return self.s.text_img(("chapter", i), lambda: self._chapter(seg, i))

    def _chapter(self, seg, i):
        cw, ch = R.CARD[2], R.CARD[3]
        col = self.col(i)
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, cw - 1, ch - 1), 26, fill=(6, 12, 10, 225), outline=col + (200,), width=4)
        for k in range(1, 12):
            dr.line((k * cw / 12, 10, k * cw / 12, ch - 10), fill=col + (28,))
        for k in range(1, 8):
            dr.line((10, k * ch / 8, cw - 10, k * ch / 8), fill=col + (28,))
        dr.text((cw / 2, 92), f"BÖLÜM {self.chap[i] + 1} / {len(self.zones)}", font=R.font(R.F_UI, 50), fill=col, anchor="mm")
        f = R.font(R.F_ANTON, 140)
        while dr.textlength(seg["name"], font=f) > cw - 100:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((cw / 2, ch * 0.40), seg["name"], font=f, fill="white", anchor="mm")
        sub = seg.get("range", "")
        f2 = R.font(R.F_UI, 44)
        while dr.textlength(sub, font=f2) > cw - 120:
            f2 = R.font(R.F_UI, f2.size - 2)
        dr.text((cw / 2, ch * 0.60), sub, font=f2, fill=(220, 224, 220), anchor="mm")
        return im

    def chapter_wave(self, img, i, lt, a):
        col = self.col(i)
        x0, y0, w = R.CARD[0] + 60, R.CARD[1] + int(R.CARD[3] * 0.80), R.CARD[2] - 120
        xs = np.linspace(0, 1, 220)
        amp = 46 * min(1.0, lt / 1.5) * a
        y = np.sin(xs * 26 - lt * 6) * np.sin(np.pi * xs) * amp + np.sin(xs * 61 + lt * 9) * 0.25 * amp
        pts = [(x0 + w * x, y0 + yy) for x, yy in zip(xs, y)]
        dr = ImageDraw.Draw(img)
        dr.line(pts, fill=tuple(int(v * 0.5) for v in col), width=8)
        dr.line(pts, fill=col, width=3)

    def lm_panel(self, seg, i):
        return self.s.text_img(("lmp", i), lambda: self._lm_panel(seg, i))

    def _lm_panel(self, seg, i):
        cw, ch = R.CARD[2], R.CARD[3]
        col = self.col(i)
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        w, h = 900, 520
        x0, y0 = (cw - w) / 2, (ch - h) / 2
        dr.rounded_rectangle((x0 + 12, y0 + 18, x0 + w + 12, y0 + h + 18), 30, fill=(0, 0, 0, 120))
        dr.rounded_rectangle((x0, y0, x0 + w, y0 + h), 30, fill=(30, 32, 36, 255), outline=col + (255,), width=10)
        dr.rounded_rectangle((x0 + 40, y0 + 90, x0 + w - 40, y0 + 360), 16, fill=LCD_BG + (255,))
        dr.text((x0 + 44, y0 + 50), seg.get("tag", "KIYAS"), font=R.font(R.F_UI, 34), fill=col, anchor="lm")
        val = seg.get("value", "")
        f = R.font(R.F_ANTON, 200)
        while dr.textlength(val, font=f) > w - 140:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((x0 + w / 2, y0 + 226), val, font=f, fill=LCD_INK, anchor="mm")
        name = R.tr_upper(seg["name"])
        f2 = R.font(R.F_ANTON, 60)
        while dr.textlength(name, font=f2) > w - 80:
            f2 = R.font(R.F_ANTON, f2.size - 2)
        dr.text((x0 + w / 2, y0 + 440), name, font=f2, fill="white", anchor="mm")
        return im

    # ------------------------------------------------------------------ frame
    def draw(self, img, t, b, lt, default):
        k = b["kind"]
        if k == "end":
            default()
            return
        i = self.bidx(b)
        c = min(self.chap[i], len(self.zones) - 1)
        alpha = R.ease(lt / 0.6) * R.ease((b["dur"] - lt) / 0.6)
        seg = self.segs[i]
        if k in ("creature", "intro", "outro") or (k == "landmark" and self.s.photos.get(f"{i:02d}")):
            default()
            if k == "creature":
                self.rec_tag(img, lt, alpha)
        elif k == "landmark":
            self.s.paste(img, self.lm_panel(seg, i), (R.CARD[0], R.CARD[1]), alpha)
        elif k == "zone":
            a = R.ease(lt / 0.8) * R.ease((b["dur"] - lt) / 0.6)
            self.s.paste(img, self.chapter(seg, i), (R.CARD[0], R.CARD[1]), a)
            self.chapter_wave(img, i, lt, a)

        pa = 1.0 if t > R.COLD_OPEN + 1.2 else R.ease((t - R.COLD_OPEN) / 1.2)
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        self.s.paste(layer, self.body(c), (PX, PY), 1.0)
        self.s.paste(layer, self.dial(c), (GX - GR - 40, GY - GR - 40), 1.0)
        sc = self.scale(i)
        # needle: spring towards this segment's value; previous value until it arrives
        tgt = seg.get("gauge") if k in ("creature", "landmark") else None
        prev = self.last_gauge(i - 1) if i > 0 and self.chap[i - 1] == self.chap[i] else None
        rest = sc["min"] - (sc["max"] - sc["min"]) * 0.02
        v0 = prev if prev is not None else rest
        if tgt is not None:
            u = max(0.0, lt - 0.6)
            sp = 1 - math.exp(-3.2 * u) * math.cos(5.5 * u)
            v = v0 + (tgt - v0) * sp
        else:
            v = v0 if k != "zone" else rest + (v0 - rest) * (1 - R.ease(lt / 1.2))
            if k == "creature":
                v = rest
        on = self.voice_on(b, t)
        loud = self.loud(i) if k in ("creature", "landmark") else 0.4
        jit = (math.sin(t * 23) * 0.6 + math.sin(t * 37 + 1) * 0.4) * 0.012 * on * (loud if tgt is not None else 0.3)
        self.needle(layer, v, sc, jit)
        dr = ImageDraw.Draw(layer)
        if k == "creature" and tgt is None:            # no measured value for this animal
            dr.rounded_rectangle((GX - 68, GY - 104, GX + 68, GY - 74), 9, fill=(60, 20, 20), outline=(220, 60, 60), width=2)
            dr.text((GX, GY - 89), "ÖLÇÜM YOK", font=R.font(R.F_UI, 19), fill=(255, 140, 140), anchor="mm")
        if int(t * 1.6) % 2 == 0:                       # record lamp
            dr.ellipse((PX + PW - 160, PY + 30, PX + PW - 142, PY + 48), fill=(240, 30, 30))
        dr.text((PX + PW - 132, PY + 39), "KAYIT", font=R.font(R.F_UI, 22), fill=(230, 230, 230), anchor="lm")
        self.scope(layer, t, 0.15 + 0.85 * on * loud, self.col(i))
        self.s.paste(layer, self.lcd(i, k), (PX + 34, PY + 578), 1.0)
        self.s.paste(layer, self.card_info(i, k), (PX + 34, PY + 702), 1.0)
        self.modes(layer, c, t)
        self.strip(layer, i, k, lt, t, b["dur"])
        self.s.paste(img, layer, (0, 0), pa)
