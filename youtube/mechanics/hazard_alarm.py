"""Hazard alarm: Türkiye's most dangerous animals as a rising civil-defence alarm, countdown #10 -> #1.

The whole film is an emergency warning system that escalates:
- Three alarm levels (the zones): SARI (yellow), TURUNCU (orange), KIRMIZI (red). The level colours everything:
  the rotating siren beacon sweeping the dark background, the scrolling black/colour hazard tape at the top and
  bottom of the screen and around the photo card, the lamps and the warning triangle.
- Before every animal a full-screen alert: the screen flashes, a big warning triangle with "#7" slams in with the
  level name ("ALARM: TURUNCU").
- Right panel: a warning triangle that fills like a liquid gauge as the countdown nears #1, the rank inside it,
  three alarm lamps (the current one blinks and glows) and a "TEHDİT RAPORU" of three road-sign plates
  (weapon, where in Türkiye, risk), sliding in one after another.
- Under the card a "RİSK ÇİZGİSİ": a yellow-to-red gradient bar with one notch per rank; a marker slides along it and
  every animal we have met is pinned above its notch as a round portrait.
- Zones open as a big alarm sign on the card; landmarks are white enamel "ACİL DURUM BİLGİSİ" boards with a number.

script.json:
  "mechanic": "hazard_alarm",
  "journey": {"meter": false, "card": [40, 104, 1120, 630], "sub_cx": 960, ...}
  every segment "depth": 0; creatures carry "rank" (10..1), "threat": [["SİLAHI", ".."], ["NEREDE", ".."], ["RİSK", ".."]],
  optional "portrait": [cx, cy]. zone: "level": 0|1|2 and "range" (subtitle). landmark: "value", optional "tag".
"""
import math

import numpy as np
from PIL import Image, ImageDraw

import doc_render as R

LEVELS = [((255, 204, 0), "SARI"), ((255, 122, 0), "TURUNCU"), ((232, 36, 36), "KIRMIZI")]
BG = [np.array([22, 20, 14], np.float32), np.array([26, 16, 10], np.float32), np.array([28, 10, 12], np.float32)]
PX, PY, PW = 1205, 66, 680            # right panel
TRI_CX, TRI_Y, TRI_W, TRI_H = PX + PW // 2, PY + 4, 330, 285
LAMP_Y = PY + 300
ROWS_Y = PY + 468
GX0, GX1, GY = 70, 1130, 812          # risk gauge under the card


def mix(a, b, f):
    return tuple(int(a[k] + (b[k] - a[k]) * f) for k in range(3))


class Mechanic:
    def __init__(self, scene):
        self.s = scene
        segs = scene.spec["segments"]
        self.segs = segs
        lv, self.level = 0, []
        for s in segs:
            if s["type"] == "zone":
                lv = s.get("level", lv)
            self.level.append(lv)
        self.cr = [i for i, s in enumerate(segs) if s["type"] == "creature"]
        self.ranks = sorted({s["rank"] for s in segs if s.get("rank") is not None}, reverse=True)
        self.top = max(self.ranks) if self.ranks else 10
        yy = np.linspace(0, 1, R.H, dtype=np.float32)[:, None]
        xx = np.linspace(0, 1, R.W, dtype=np.float32)[None, :]
        self.ang = np.arctan2(yy * R.H - 40, (xx * R.W - (R.W - 60)))[..., None].astype(np.float32)   # beacon top-right
        self.dist = np.sqrt((yy * R.H - 40) ** 2 + (xx * R.W - (R.W - 60)) ** 2)[..., None].astype(np.float32)
        self.vert = (1.1 - 0.5 * yy)[..., None]
        # faint diagonal hazard texture over the whole floor
        d = ((np.arange(R.W)[None, :] + np.arange(R.H)[:, None]) // 90) % 2
        self.diag = (d.astype(np.float32) * 0.035)[..., None]
        self.thumbs = {}

    # ---------------------------------------------------------------- helpers
    def bidx(self, b):
        return min(b.get("i", len(self.segs) - 1), len(self.segs) - 1)

    def col(self, i):
        return LEVELS[self.level[i]][0]

    # ---------------------------------------------------------------- background
    def background(self, d, t, b):
        i = self.bidx(b)
        lv = self.level[i]
        base = BG[lv]
        c = np.array(LEVELS[lv][0], np.float32)
        if b["kind"] == "zone" and lv > 0:              # fade from the previous level during the zone's first seconds
            f = R.ease((t - b["t0"]) / 2.5)
            base = BG[lv - 1] * (1 - f) + base * f
            c = np.array(LEVELS[lv - 1][0], np.float32) * (1 - f) + c * f
        frame = np.broadcast_to(base[None, None, :] * self.vert, (R.H, R.W, 3)).copy()
        frame += self.diag * c[None, None, :] * 0.5
        # rotating siren beacon: a soft wedge of light (faster at higher levels)
        speed = 0.55 + 0.35 * lv
        a0 = (t * speed) % (2 * math.pi) - math.pi
        da = np.abs(((self.ang - a0) + math.pi) % (2 * math.pi) - math.pi)
        wedge = np.exp(-(da / 0.22) ** 2) * np.exp(-self.dist / 1500.0)
        frame += wedge * c[None, None, :] * (0.20 + 0.06 * lv)
        # alert flash when a rank is announced
        if b["kind"] == "rank":
            lt = t - b["t0"]
            fl = max(0.0, 1 - lt / 0.5) * 0.45 + 0.12 * (0.5 + 0.5 * math.sin(lt * 18)) * (lt < 1.4)
            frame += fl * c[None, None, :]
        frame *= self.s.vign
        return frame

    # ---------------------------------------------------------------- hazard tape
    def tape(self, w, h, col, off):
        key = ("tape", w, h, col, off % 40)
        return self.s.text_img(key, lambda: self._tape(w, h, col, off % 40))

    def _tape(self, w, h, col, off):
        im = Image.new("RGBA", (w, h), (16, 16, 16, 255))
        dr = ImageDraw.Draw(im)
        for x in range(-h - 40 + off, w + 40, 40):
            dr.polygon([(x, h), (x + 20, h), (x + 20 + h, 0), (x + h, 0)], fill=col + (255,))
        return im

    def card_frame(self, img, col, a, t):
        x, y, w, h = R.CARD
        bw = 12
        off = int(t * 24)
        top = self.tape(w + 2 * bw, bw, col, off)
        side = self.tape(bw, h, col, off)
        self.s.paste(img, top, (x - bw, y - bw), a)
        self.s.paste(img, top, (x - bw, y + h), a)
        self.s.paste(img, side, (x - bw, y), a)
        self.s.paste(img, side, (x + w, y), a)

    def screen_tape(self, img, col, t):
        off = int(t * 30)
        tp = self.tape(R.W, 22, col, off)
        self.s.paste(img, tp, (0, 0), 0.9)
        self.s.paste(img, tp, (0, R.H - 22), 0.9)

    # ---------------------------------------------------------------- warning triangle
    def tri_pts(self, cx, y0, w, h):
        return [(cx, y0), (cx + w / 2, y0 + h), (cx - w / 2, y0 + h)]

    def triangle(self, col, fill, label):
        key = ("tri", col, round(fill, 2), label)
        return self.s.text_img(key, lambda: self._triangle(col, fill, label))

    def _triangle(self, col, fill, label):
        w, h = TRI_W, TRI_H
        im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).polygon(self.tri_pts(w / 2 + 10, 10, w, h), fill=255)
        body = Image.new("RGBA", im.size, (20, 20, 20, 235))
        dr = ImageDraw.Draw(body)
        lvl = 10 + h - h * fill                      # liquid level rises with the countdown
        dr.rectangle((0, lvl, im.width, im.height), fill=col + (255,))
        dr.line((0, lvl, im.width, lvl), fill=(255, 255, 255, 200), width=3)
        im.paste(body, (0, 0), m)
        dr = ImageDraw.Draw(im)
        dr.polygon(self.tri_pts(w / 2 + 10, 10, w, h), outline=col + (255,), width=10)
        f = R.font(R.F_ANTON, int(h * (0.42 if len(label) <= 3 else 0.32)))
        dr.text((w / 2 + 10, 10 + h * 0.64), label, font=f, fill="white", anchor="mm", stroke_width=6,
                stroke_fill=(10, 10, 10))
        return im

    # ---------------------------------------------------------------- lamps
    def lamps(self, img, lv, t, a=1.0):
        dr = ImageDraw.Draw(img)
        for k, (c, name) in enumerate(LEVELS):
            cx = PX + 120 + k * 220
            on = k == lv
            blink = on and (int(t * 3) % 2 == 0)
            if on:
                g = self.s.text_img(("glow", c), lambda c=c: self._glow(c))
                self.s.paste(img, g, (cx - 70, LAMP_Y - 30), 0.9 if blink else 0.5)
            fillc = c if on else mix(c, (20, 20, 20), 0.78)
            dr.ellipse((cx - 30, LAMP_Y + 10, cx + 30, LAMP_Y + 70), fill=fillc, outline=(230, 230, 230), width=3)
            if blink:
                dr.ellipse((cx - 14, LAMP_Y + 20, cx, LAMP_Y + 34), fill=(255, 255, 255))
            dr.text((cx, LAMP_Y + 92), name, font=R.font(R.F_UI, 24), fill=c if on else (130, 130, 130), anchor="mm")

    def _glow(self, c):
        n = 140
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        g = np.exp(-(((xx - 70) ** 2 + (yy - 70) ** 2) / (2 * 26 ** 2)))
        a = np.zeros((n, n, 4), np.uint8)
        a[..., 0], a[..., 1], a[..., 2] = c
        a[..., 3] = (g * 230).astype(np.uint8)
        return Image.fromarray(a, "RGBA")

    # ---------------------------------------------------------------- threat report
    def row_img(self, i, k, col):
        return self.s.text_img(("row", i, k, col), lambda: self._row(i, k, col))

    def _row(self, i, k, col):
        lab, val = self.segs[i]["threat"][k]
        im = Image.new("RGBA", (PW, 92), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 4, PW - 1, 87), 14, fill=(245, 242, 232, 240))
        dr.rounded_rectangle((0, 4, 190, 87), 14, fill=col + (255,))
        dr.rectangle((170, 4, 190, 87), fill=col + (255,))
        dr.text((95, 46), R.tr_upper(lab), font=R.font(R.F_ANTON, 30), fill=(16, 16, 16), anchor="mm")
        f = R.font(R.F_ANTON, 38)
        while dr.textlength(val, font=f) > PW - 240 and f.size > 22:
            f = R.font(R.F_ANTON, f.size - 2)
        dr.text((214, 46), val, font=f, fill=(20, 20, 24), anchor="lm")
        return im

    def head(self, i, col):
        return self.s.text_img(("head", i, col), lambda: self._head(i, col))

    def _head(self, i, col):
        s = self.segs[i]
        im = Image.new("RGBA", (PW, 50), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.text((4, 25), "TEHDİT RAPORU", font=R.font(R.F_UI, 26), fill=col, anchor="lm")
        dr.text((PW - 4, 25), f"ALARM: {LEVELS[self.level[i]][1]}", font=R.font(R.F_UI, 26), fill=(225, 225, 225),
                anchor="rm")
        return im

    def info(self, b, col):
        i = self.bidx(b)
        k = b["kind"]
        return self.s.text_img(("info", k, i, col), lambda: self._info(i, k, col))

    def _info(self, i, k, col):
        im = Image.new("RGBA", (PW, 300), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        done = sum(1 for c in self.cr if c < i) if k != "outro" else len(self.cr)
        dr.rounded_rectangle((0, 0, PW - 1, 290), 18, fill=(12, 12, 12, 200), outline=col + (200,), width=3)
        dr.text((PW / 2, 50), "AÇIKLANAN TEHLİKE", font=R.font(R.F_UI, 30), fill=(200, 200, 200), anchor="mm")
        dr.text((PW / 2, 150), f"{done:02d} / {len(self.cr):02d}", font=R.font(R.F_ANTON, 120), fill="white", anchor="mm")
        dr.text((PW / 2, 250), "TÜRKİYE'NİN EN TEHLİKELİLERİ", font=R.font(R.F_ANTON, 40), fill=col, anchor="mm")
        return im

    # ---------------------------------------------------------------- risk gauge
    def thumb(self, i, r):
        key = (i, r)
        if key not in self.thumbs:
            ms = self.s.photos.get(f"{i:02d}") or []
            ph = Image.open(self.s.doc / "photos" / ms[0]["file"]).convert("RGB")
            cx, cy = self.segs[i].get("portrait", [0.5, 0.5])
            side = int(min(ph.width, ph.height) * self.segs[i].get("portrait_zoom", 0.7))
            x0 = int(min(max(cx * ph.width - side / 2, 0), ph.width - side))
            y0 = int(min(max(cy * ph.height - side / 2, 0), ph.height - side))
            im = ph.crop((x0, y0, x0 + side, y0 + side)).resize((2 * r, 2 * r), Image.LANCZOS).convert("RGBA")
            m = Image.new("L", (2 * r, 2 * r), 0)
            ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
            im.putalpha(m)
            self.thumbs[key] = im
        return self.thumbs[key]

    def gx(self, rank):
        n = max(len(self.ranks) - 1, 1)
        return GX0 + 40 + (self.top - rank) / n * (GX1 - GX0 - 80)

    def gauge(self, met):
        return self.s.text_img(("gauge", tuple(met)), lambda: self._gauge(met))

    def _gauge(self, met):
        im = Image.new("RGBA", (R.W, 140), (0, 0, 0, 0))     # drawn at y = GY - 80
        dr = ImageDraw.Draw(im)
        y = 80
        w = GX1 - GX0
        grad = np.zeros((18, w, 4), np.uint8)
        for x in range(w):
            f = x / (w - 1)
            c = mix(LEVELS[0][0], LEVELS[1][0], f * 2) if f < 0.5 else mix(LEVELS[1][0], LEVELS[2][0], (f - 0.5) * 2)
            grad[:, x, :3] = c
        grad[..., 3] = 255
        g = Image.fromarray(grad, "RGBA")
        gm = Image.new("L", (w, 18), 0)
        ImageDraw.Draw(gm).rounded_rectangle((0, 0, w - 1, 17), 9, fill=255)
        im.paste(g, (GX0, y), gm)
        dr.text((GX0, y + 40), "DAHA AZ TEHLİKELİ", font=R.font(R.F_UI, 20), fill=(200, 200, 200), anchor="lm")
        dr.text((GX1, y + 40), "EN TEHLİKELİ", font=R.font(R.F_UI, 20), fill=(255, 120, 110), anchor="rm")
        dr.text(((GX0 + GX1) / 2, y + 40), "RİSK ÇİZGİSİ", font=R.font(R.F_UI, 20), fill=(230, 230, 230), anchor="mm")
        for i in self.cr:
            rk = self.segs[i]["rank"]
            x = self.gx(rk)
            dr.line((x, y - 4, x, y + 22), fill=(15, 15, 15), width=3)
            if i in met:
                th = self.thumb(i, 30)
                im.alpha_composite(th, (int(x - 30), y - 72))
                dr.ellipse((x - 32, y - 74, x + 32, y - 10), outline=self.col(i) + (255,), width=3)
            else:
                dr.ellipse((x - 22, y - 62, x + 22, y - 18), fill=(255, 255, 255, 18), outline=(255, 255, 255, 80), width=2)
                dr.text((x, y - 40), str(rk), font=R.font(R.F_ANTON, 26), fill=(255, 255, 255, 120), anchor="mm")
        return im

    def marker(self, img, x, col):
        dr = ImageDraw.Draw(img)
        y = GY + 20
        dr.polygon([(x, y), (x - 13, y + 20), (x + 13, y + 20)], fill="white", outline=col)

    # ---------------------------------------------------------------- zone / landmark / rank boards
    def zone_board(self, seg, i):
        return self.s.text_img(("zb", i), lambda: self._zone_board(seg, i))

    def _zone_board(self, seg, i):
        cw, ch = R.CARD[2], R.CARD[3]
        c, name = LEVELS[self.level[i]]
        im = self._tape(cw, ch, c, 0)
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((40, 40, cw - 41, ch - 41), 20, fill=(14, 14, 14, 255))
        dr.text((cw / 2, 130), "ALARM SEVİYESİ", font=R.font(R.F_UI, 46), fill=(225, 225, 225), anchor="mm")
        f = R.font(R.F_ANTON, 210)
        dr.text((cw / 2, ch / 2 + 10), name, font=f, fill=c, anchor="mm")
        sub = R.tr_upper(seg.get("range", ""))
        f2 = R.font(R.F_UI, 40)
        while dr.textlength(sub, font=f2) > cw - 160:
            f2 = R.font(R.F_UI, f2.size - 2)
        dr.text((cw / 2, ch - 120), sub, font=f2, fill="white", anchor="mm")
        return im

    def lm_board(self, seg, i):
        return self.s.text_img(("lb", i), lambda: self._lm_board(seg, i))

    def _lm_board(self, seg, i):
        cw, ch = R.CARD[2], R.CARD[3]
        c = self.col(i)
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((40, 30, cw - 41, ch - 31), 28, fill=(246, 244, 236, 250), outline=(30, 30, 30, 255), width=8)
        dr.rounded_rectangle((40, 30, cw - 41, 150), 28, fill=c + (255,))
        dr.rectangle((40, 120, cw - 41, 150), fill=c + (255,))
        dr.text((cw / 2, 92), seg.get("tag", "ACİL DURUM BİLGİSİ"), font=R.font(R.F_ANTON, 60), fill=(16, 16, 16), anchor="mm")
        f = R.font(R.F_ANTON, 220)
        while dr.textlength(seg["value"], font=f) > cw - 180:
            f = R.font(R.F_ANTON, f.size - 6)
        dr.text((cw / 2, ch / 2 + 40), seg["value"], font=f, fill=(20, 20, 24), anchor="mm")
        f2 = R.font(R.F_UI, 46)
        name = R.tr_upper(seg["name"])
        while dr.textlength(name, font=f2) > cw - 180:
            f2 = R.font(R.F_UI, f2.size - 2)
        dr.text((cw / 2, ch - 95), name, font=f2, fill=(50, 50, 56), anchor="mm")
        return im

    def rank_alert(self, img, b, lt):
        i = b["i"]
        c, name = LEVELS[self.level[i]]
        rk = b["rank"]
        k = R.ease(lt / 0.35)
        a = k * R.ease((b["dur"] - lt) / 0.35)
        tri = self.s.text_img(("bigtri", rk, c), lambda: self._triangle(c, 1.0 - 0.0, f"#{rk}"))
        sc = 1.25 - 0.25 * k
        w, h = int(tri.width * sc), int(tri.height * sc)
        t2 = tri.resize((w, h), Image.BILINEAR)
        self.s.paste(img, t2, (R.W // 2 - w // 2, 250 - (h - tri.height) // 2), a)
        lab = self.s.text_img(("alarmlab", name), lambda: self._alarm_label(c, name))
        self.s.paste(img, lab, (R.W // 2 - lab.width // 2, 640), a)

    def _alarm_label(self, c, name):
        f = R.font(R.F_ANTON, 80)
        txt = f"ALARM: {name}"
        tw = int(f.getlength(txt))
        im = Image.new("RGBA", (tw + 80, 120), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, tw + 79, 119), 20, fill=(12, 12, 12, 220), outline=c + (255,), width=5)
        dr.text((tw / 2 + 40, 60), txt, font=f, fill=c, anchor="mm")
        return im

    # ---------------------------------------------------------------- frame
    def draw(self, img, t, b, lt, default):
        k = b["kind"]
        if k == "end":
            default()
            return
        i = self.bidx(b)
        col = self.col(i)
        self.screen_tape(img, col, t)
        if k == "rank":
            self.rank_alert(img, b, lt)
            return
        alpha = R.ease(lt / 0.6) * R.ease((b["dur"] - lt) / 0.6)
        if k in ("creature", "intro", "outro"):
            default()
            self.card_frame(img, col, alpha, t)
        elif k == "landmark":
            if self.s.photos.get(f"{i:02d}") and lt > 4.0:
                default()
                self.card_frame(img, col, alpha, t)
            else:
                self.s.paste(img, self.lm_board(b["seg"], i), (R.CARD[0], R.CARD[1]), alpha)
        elif k == "zone":
            self.s.paste(img, self.zone_board(b["seg"], i), (R.CARD[0], R.CARD[1]), alpha)
        pa = 1.0 if t > R.COLD_OPEN + 1.2 else R.ease((t - R.COLD_OPEN) / 1.2)
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0)) if pa < 0.999 else None
        tgt = layer if layer is not None else img
        # triangle: fill = how far down the countdown we are
        if k == "creature":
            rk = b["seg"]["rank"]
            fill = (self.top - rk + 1) / len(self.ranks)
            label = f"#{rk}"
        else:
            past = [self.segs[c]["rank"] for c in self.cr if c < i] if k != "outro" else [1]
            fill = (self.top - min(past) + 1) / len(self.ranks) if past else 0.0
            label = "!"
        self.s.paste(tgt, self.triangle(col, fill, label), (TRI_CX - TRI_W // 2 - 10, TRI_Y - 10), 1.0)
        self.lamps(tgt, self.level[i], t)
        if k == "creature":
            self.s.paste(tgt, self.head(i, col), (PX, ROWS_Y - 58), 1.0)
            for r in range(len(b["seg"].get("threat", []))):
                st = 1.0 + r * 1.2
                if lt > st:
                    f = R.ease((lt - st) / 0.4)
                    self.s.paste(tgt, self.row_img(i, r, col), (int(PX + 60 * (1 - f)), ROWS_Y + r * 96), f)
        else:
            self.s.paste(tgt, self.info(b, col), (PX, ROWS_Y - 40), 1.0)
        # risk gauge
        met = [c for c in self.cr if c < i or (c == i and k == "creature" and lt > 1.0)] if k != "outro" else list(self.cr)
        self.s.paste(tgt, self.gauge(met), (0, GY - 80), 1.0)
        if k == "creature":
            self.marker(tgt, self.gx(b["seg"]["rank"]), col)
        if layer is not None:
            self.s.paste(img, layer, (0, 0), pa)
