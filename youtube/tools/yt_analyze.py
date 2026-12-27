"""The growth loop's brain (owner, 2026-11-30): every Short is scored by its views 48 hours after upload; formats and
upload hours that keep under-performing are dropped automatically and the winners get more slots; every weak video
gets a reason (hour, format, title, upload right after another one, animal group...). Writes:

  youtube/data/plan.json      read by shorts.py: format weights/status, upload hours (Turkey), minimum gap
  youtube/data/insights.md    the report the growth routine (youtube/GROWTH.md) reads before changing anything

  python youtube/tools/yt_analyze.py
Reads youtube/data/videos.json, snapshots.csv, channel.csv (yt_stats.py). No network.
"""
import csv
import datetime as dt
import json
import statistics as stat
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "youtube" / "data"
PLAN = DATA / "plan.json"
TR = dt.timezone(dt.timedelta(hours=3))
H48 = dt.timedelta(hours=48)
QUIZ_SINCE = "2026-11-22"     # the YouTube-only Short formats start here; older Shorts were Reels copies
MIN_N = 5                     # a format or hour needs this many scored Shorts before it can be judged
STUCK = 250                   # a Short under this at 48 h was not pushed by YouTube at all
BANNED = {"haber", "dosya", "sohbet"}   # owner did not like these (2026-11-22): never back in the rotation
DEFAULT = {"hours_tr": [10, 13, 16, 19, 23], "min_gap_min": 60,
           "formats": {f: {"status": "active", "weight": 1.0}
                       for f in ["tahmin", "top3", "piksel", "yakindan", "kart", "yalan"]},
           "history": []}
DEFAULT["formats"]["ipucu"] = {"status": "retired", "weight": 0.0,
                               "reason": "2026-11-30: 5 Short'un 4'ü 48 saatte 50 izlenmenin altında kaldı"}
for b in BANNED:
    DEFAULT["formats"][b] = {"status": "banned", "weight": 0.0, "reason": "sahibi beğenmedi (2026-11-22)"}


def ts(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def load_plan():
    try:
        p = json.loads(PLAN.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        p = json.loads(json.dumps(DEFAULT))
    for k, v in DEFAULT.items():
        p.setdefault(k, v)
    return p


def views_at_48h(videos):
    """Interpolated from the snapshots; a video first measured after 48 h gets its first measured value (Shorts get
    nearly all their views in the first two days), marked approximate."""
    series = defaultdict(list)
    with open(DATA / "snapshots.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            series[r["video_id"]].append((ts(r["t"]), int(r["views"])))
    now = dt.datetime.now(dt.timezone.utc)
    out = {}
    for vid, v in videos.items():
        pub = ts(v["published_at"])
        target = pub + H48
        s = sorted(series.get(vid, []))
        if not s or now < target:
            continue
        before = [p for p in s if p[0] <= target]
        after = [p for p in s if p[0] >= target]
        if before and after:
            (t0, v0), (t1, v1) = before[-1], after[0]
            f = 0 if t1 == t0 else (target - t0) / (t1 - t0)
            out[vid] = (round(v0 + (v1 - v0) * f), False)
        elif after:
            out[vid] = (after[0][1], True)
    return out


def median(x):
    return stat.median(x) if x else 0


def main():
    videos = json.loads((DATA / "videos.json").read_text(encoding="utf-8"))
    v48 = views_at_48h(videos)
    plan = load_plan()
    today = dt.datetime.now(TR).date()
    shorts = sorted(((vid, v) for vid, v in videos.items() if v["kind"] == "short" and v["public"]),
                    key=lambda x: x[1]["published_at"])
    # gap to the previous Short: Shorts that went up minutes after another one looked weaker (2026-11-30)
    prev = None
    for vid, v in shorts:
        t = ts(v["published_at"])
        v["gap_min"] = round((t - prev).total_seconds() / 60) if prev else None
        prev = t
    scored = [(vid, v, v48[vid][0]) for vid, v in shorts if vid in v48 and v["published_at"][:10] >= QUIZ_SINCE]
    recent = scored[-60:]                       # judge on the last ~2 weeks, the algorithm changes
    base = median([s for *_, s in recent])

    def table(key):
        g = defaultdict(list)
        for vid, v, s in recent:
            g[key(v)].append((s, v))
        out = {}
        for k, x in g.items():
            sc = [s for s, _ in x]
            an = [v for _, v in x if "a_views" in v]       # YouTube Analytics, 2-3 days behind
            av = sum(v["a_views"] for v in an)
            out[k] = {"n": len(x), "median": median(sc), "stuck": sum(s < STUCK for s in sc) / len(x),
                      "watch": median([v["a_averageViewPercentage"] for v in an]) if an else None,
                      "subs_k": 1000 * sum(v["a_subscribersGained"] for v in an) / av if av else None}
        return out

    an_all = [v for _, v, _ in recent if "a_views" in v]
    base_subs_k = 1000 * sum(v["a_subscribersGained"] for v in an_all) / max(1, sum(v["a_views"] for v in an_all))         if an_all else None
    by_format = table(lambda v: v.get("format") or "?")
    by_hour = table(lambda v: v["hour_tr"])
    by_gap = table(lambda v: "<60 dk" if (v["gap_min"] or 999) < 60 else ">=60 dk")
    by_group = table(lambda v: v.get("group") or "?")
    by_title = table(lambda v: "soru (?)" if "?" in v["title"] else ("ünlem (!)" if "!" in v["title"] else "düz"))
    # length: Shorts stall at ~1.000 views and a shorter Short is watched to a larger share (2026-12-27: 25-34 sn %44,
    # 45+ sn %33), which is what lets YouTube push it past the first test audience
    by_len = table(lambda v: "<25 sn" if v["sec"] < 25 else "25-34 sn" if v["sec"] < 35 else "35-44 sn" if v["sec"] < 45 else "45+ sn")

    # ---- formats: weight by performance, retire the ones that keep failing ----
    now_s = dt.datetime.now(TR).strftime("%Y-%m-%d %H:%M")
    fm = plan["formats"]
    for f, st in by_format.items():
        if f in ("teaser", "?") or fm.get(f, {}).get("status") in ("banned", "retired"):
            continue
        e = fm.setdefault(f, {"status": "trial", "weight": 1.0})
        if st["n"] >= MIN_N:
            e["status"] = "active"
            w = (st["median"] / base) ** 2 if base else 1.0
            if st["subs_k"] is not None and base_subs_k:     # the goal is subscribers too: reward formats that convert
                w *= max(0.5, min(2.0, st["subs_k"] / base_subs_k))
            e["weight"] = round(max(0.3, min(3.0, w)), 2)
    active = [f for f, e in fm.items() if e["status"] == "active"]
    for f in sorted(active, key=lambda f: by_format.get(f, {}).get("median", base)):
        st = by_format.get(f)
        if not st or st["n"] < MIN_N or len([a for a in fm.values() if a["status"] == "active"]) <= 3:
            continue
        if st["median"] < 0.5 * base or st["stuck"] >= 0.6:
            fm[f].update(status="retired", weight=0.0,
                         reason=f"{now_s}: medyan {st['median']:.0f} (genel {base:.0f}), takılma %{st['stuck'] * 100:.0f}")
            plan["history"].append(f"{now_s} format kaldırıldı: {f} ({fm[f]['reason']})")
    for f, e in fm.items():
        if e["status"] == "trial":
            e["weight"] = 1.2                   # new formats get a fair chance until they have MIN_N scores

    # ---- upload hours: move the worst slot to an untried hour, at most once every 3 days ----
    hours = plan["hours_tr"]
    last_move = max((h[:16] for h in plan["history"] if "saat" in h), default="2000-01-01")
    if (dt.datetime.now(TR) - dt.datetime.fromisoformat(last_move).replace(tzinfo=TR)).days >= 3:
        judged = [h for h in hours if by_hour.get(h, {}).get("n", 0) >= MIN_N]
        worst = min(judged, key=lambda h: by_hour[h]["median"], default=None)
        if worst is not None and by_hour[worst]["median"] < 0.6 * base:
            pref = [12, 18, 20, 21, 15, 9, 22, 11, 17, 14, 8]
            free = [h for h in pref if all(abs(h - o) >= 2 for o in hours if o != worst)]
            tried = sorted((h for h in free if by_hour.get(h, {}).get("n", 0) >= 3), key=lambda h: -by_hour[h]["median"])
            untried = [h for h in free if by_hour.get(h, {}).get("n", 0) < 3]
            new = (tried[:1] if tried and by_hour[tried[0]]["median"] >= base else []) + untried[:1]
            if new:
                plan["hours_tr"] = sorted(set(hours) - {worst} | {new[0]})
                plan["history"].append(f"{now_s} saat değişti: {worst}:00 -> {new[0]}:00 "
                                       f"(medyan {by_hour[worst]['median']:.0f}, genel {base:.0f})")
    # ---- animal groups YouTube keeps ignoring are not made into Shorts (quota goes to the ones that get views) ----
    skip = set(plan.get("skip_groups", []))
    for g, st in by_group.items():
        if g != "?" and st["n"] >= MIN_N and st["median"] < 0.4 * base and g not in skip:
            skip.add(g)
            plan["history"].append(f"{now_s} grup Short'a çevrilmiyor: {g} (medyan {st['median']:.0f}, genel {base:.0f})")
    plan["skip_groups"] = sorted(skip)
    plan["updated"] = now_s
    plan["baseline_48h"] = base
    PLAN.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")

    # ---- why was a Short weak? compare each factor with the overall median ----
    def why(v, s):
        r = []
        for name, tab, k in (("format", by_format, v.get("format") or "?"), ("saat", by_hour, v["hour_tr"]),
                             ("grup", by_group, v.get("group") or "?")):
            st = tab.get(k)
            if st and st["n"] >= 3 and st["median"] < 0.75 * base:
                r.append(f"{name} {k} zayıf (medyan {st['median']:.0f})")
        if (v["gap_min"] or 999) < 60:
            r.append(f"bir önceki Short'tan {v['gap_min']} dk sonra yüklendi")
        if len(v["title"]) > 55:
            r.append("başlık uzun")
        return "; ".join(r) or "belirgin bir dış sebep yok: içerik/kapak/ilk saniyeler zayıf (kurguya bak)"

    chan = list(csv.DictReader(open(DATA / "channel.csv", encoding="utf-8")))

    def subs_delta(days):
        if not chan:
            return None
        last = chan[-1]
        lim = ts(last["t"]) - dt.timedelta(days=days)
        old = [c for c in chan if ts(c["t"]) <= lim]
        return int(last["subscribers"]) - int(old[-1]["subscribers"]) if old else None

    L = [f"# YouTube büyüme raporu — {now_s} (TR)", "",
         "Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.", ""]
    if chan:
        L += [f"- Abone: **{chan[-1]['subscribers']}**, toplam izlenme {chan[-1]['views']}, video {chan[-1]['videos']}",
              f"- Abone değişimi: son 1 gün {subs_delta(1)}, son 7 gün {subs_delta(7)} (None = henüz yeterli ölçüm yok)", ""]
    L += [f"Son {len(recent)} puanlanmış Short'un 48 saat medyanı: **{base:.0f}** (takılma eşiği {STUCK}).",
          "İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone "
          f"(Short ortalaması {'' if base_subs_k is None else f'{base_subs_k:.2f}'}). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.", ""]
    weekly = defaultdict(list)
    for vid, v, s in scored:
        d = dt.date.fromisoformat(v["published_at"][:10])
        weekly[d - dt.timedelta(days=d.weekday())].append(s)
    L += ["## Haftalık gidiş (48 saat medyanı)", "", "| Hafta | Short | Medyan | Toplam |", "|---|---|---|---|"]
    L += [f"| {k} | {len(x)} | {median(x):.0f} | {sum(x)} |" for k, x in sorted(weekly.items())]

    def dump(title, tab, label):
        out = ["", f"## {title}", "", f"| {label} | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |",
               "|---|---|---|---|---|---|---|"]
        for k, st in sorted(tab.items(), key=lambda kv: -kv[1]["median"]):
            state = fm.get(k, {}).get("status", "") if label == "Format" else ""
            w = "" if st["watch"] is None else f"%{st['watch']:.0f}"
            sk = "" if st["subs_k"] is None else f"{st['subs_k']:.2f}"
            out.append(f"| {k} | {st['n']} | {st['median']:.0f} | %{st['stuck'] * 100:.0f} | {w} | {sk} | {state} |")
        return out
    L += dump("Formatlar", by_format, "Format")
    L += dump("Yükleme saati (TR)", by_hour, "Saat")
    L += dump("Bir önceki Short'a uzaklık", by_gap, "Ara")
    L += dump("Canlı grubu", by_group, "Grup")
    L += dump("Başlık tipi", by_title, "Başlık")
    L += dump("Süre", by_len, "Süre")
    L += ["", "## Plan (shorts.py bunu uyguluyor)", "",
          f"- Yükleme saatleri: {', '.join(f'{h}:05' for h in plan['hours_tr'])}, en az {plan['min_gap_min']} dk ara",
          "- Formatlar: " + ", ".join(f"{f} ({e['status']}, ağırlık {e['weight']})" for f, e in fm.items()
                                      if e["status"] in ("active", "trial")),
          f"- Short'a çevrilmeyen canlı grupları: {', '.join(plan['skip_groups']) or 'yok'}",
          "- Kaldırılanlar: " + ", ".join(f"{f} — {e.get('reason', '')}" for f, e in fm.items() if e["status"] == "retired"),
          ""]
    weak = [(vid, v, s) for vid, v, s in recent if s < 0.5 * base][-15:]
    L += ["## Az izlenenler ve olası sebep", ""]
    L += [f"- {v['published_at'][:16]} {v.get('format')} {s} izl. — {v['title'][:50]} — **{why(v, s)}**"
          for vid, v, s in weak] or ["- yok"]
    top = sorted(recent, key=lambda x: -x[2])[:8]
    L += ["", "## En iyiler (ne ortak? kurgu, başlık, canlı)", ""]
    L += [f"- {s} izl. — {v.get('format')} — {v['hour_tr']}:00 — {v.get('group')} — {v['title'][:60]}" for vid, v, s in top]

    docs = sorted(((vid, v) for vid, v in videos.items() if v["kind"] == "doc" and v["public"]),
                  key=lambda x: x[1]["published_at"])
    series = defaultdict(list)
    with open(DATA / "snapshots.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["video_id"] in dict(docs):
                series[r["video_id"]].append((ts(r["t"]), int(r["views"])))
    # weekly views of all documentaries together: on 9 Dec they fell from ~80/day to ~8/day and nobody acted for
    # 18 days (owner, 2026-12-27), so a fall of more than half is now an alarm the growth routine must act on
    def doc_views_at(t):
        return sum(max([n for at, n in s if at <= t], default=0) for s in series.values())
    now = dt.datetime.now(dt.timezone.utc)
    this_week = doc_views_at(now) - doc_views_at(now - dt.timedelta(days=7))
    last_week = doc_views_at(now - dt.timedelta(days=7)) - doc_views_at(now - dt.timedelta(days=14))
    L += ["", "## Belgeseller", "", f"Son 7 günde tüm belgesellerin izlenmesi: **{this_week}** (önceki 7 gün {last_week})."]
    if last_week >= 50 and this_week < last_week / 2:
        L += ["", f"**BELGESEL ALARMI:** izlenme yarıdan fazla düştü ({last_week} → {this_week}). GROWTH.md bölüm 4.0'ı uygula."]
    L += ["", "Gösterim/TO: YouTube'un küçük resmi kaç kez gösterdiği ve tıklanma oranı (Reporting API, 1-2 gün gecikmeli). "
          "TO %3'ün altındaysa kapak/başlık zayıf; Ort. izlenen 4 dk'nın altındaysa içerik/açılış zayıf.",
          "", "| Yayın | Yaş (gün) | İzlenme | Son 7 gün/gün | Dk | Ort. izlenen | Gösterim | TO | Abone | Başlık |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for vid, v in docs:
        age = (dt.datetime.now(dt.timezone.utc) - ts(v["published_at"])).days
        s = sorted(series.get(vid, []))
        week = [p for p in s if p[0] >= s[-1][0] - dt.timedelta(days=7)] if s else []
        rate = (week[-1][1] - week[0][1]) / max(1, (week[-1][0] - week[0][0]).days) if len(week) > 1 and \
            (week[-1][0] - week[0][0]).days >= 1 else None
        watched = (f"{v['a_averageViewDuration'] / 60:.1f} dk (%{v['a_averageViewPercentage']:.0f})"
                   if "a_averageViewDuration" in v else "")
        L.append(f"| {v['published_at'][:10]} | {age} | {v['views']} | {'' if rate is None else f'{rate:.1f}'} | "
                 f"{v['sec'] // 60} | {watched} | {v.get('r_impressions', '')} | "
                 f"{'' if 'r_ctr' not in v else '%' + str(v['r_ctr'])} | "
                 f"{v.get('a_subscribersGained', '')} | {v['title']} [{vid}] |")
    L += ["", "## Geçmiş kararlar", ""] + [f"- {h}" for h in plan["history"][-20:]]
    (DATA / "insights.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"baseline {base:.0f}, hours {plan['hours_tr']}, active "
          f"{[f for f, e in fm.items() if e['status'] in ('active', 'trial')]}")


if __name__ == "__main__":
    main()
