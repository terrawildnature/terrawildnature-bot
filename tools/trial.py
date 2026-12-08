"""Trial Reels (owner, 2026-12-08: "en çok takipçi getiren reelslerimi deneme reelsi olarak da paylaş, otomatik").

A trial Reel is shown only to non-followers, which is where new followers come from. Once a day (watchdog.py, "trial")
the best already-posted Reel that has not had a trial yet is rendered again from its reel.json and published as a trial
(publish.py --trial, graduation MANUAL: it never goes to followers or the grid by itself).

Instagram does not report follows per Reel, so "brought the most followers" is approximated from data/stats.json:
score = reach + 20 x shares + 10 x saved (shares and saves are what makes non-followers follow). Only Reels at least
3 days old (their numbers have settled) and in the top 30% of all such Reels qualify.

  python tools/trial.py           prints the posted_reels/<dir> to trial next (nothing when none is due)
  python tools/trial.py --show    also prints the ranking
"""
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TR = dt.timezone(dt.timedelta(hours=3))
MIN_AGE = dt.timedelta(days=3)
TOP_SHARE = 0.3


def score(ins):
    return ins.get("reach", 0) + 20 * ins.get("shares", 0) + 10 * ins.get("saved", 0)


def stamp(f, key):
    try:
        t = json.loads(f.read_text(encoding="utf-8")).get(key)
        return dt.datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(TR) if t else None
    except (OSError, ValueError):
        return None


def failed_today():
    """A trial that failed today blocks the rest of the day, so a broken API is not retried every 5 minutes."""
    today = dt.datetime.now(TR).date()
    return any((t := stamp(f, "failed_at")) and t.date() == today for f in ROOT.glob("posted_reels/*/trial.json"))


def ranking():
    try:
        posts = json.loads((ROOT / "data" / "stats.json").read_text(encoding="utf-8"))["posts"]
    except (OSError, ValueError, KeyError):
        return []
    dirs = {}
    for f in ROOT.glob("posted_reels/*/published.json"):
        try:
            dirs[json.loads(f.read_text(encoding="utf-8"))["media_id"]] = f.parent
        except (OSError, ValueError, KeyError):
            pass
    now = dt.datetime.now(dt.timezone.utc)
    rows = [(score(p["insights"]), dirs[p["id"]]) for p in posts
            if p.get("media_product_type") == "REELS" and "insights" in p and p["id"] in dirs
            and now - dt.datetime.fromisoformat(p["timestamp"].replace("+0000", "+00:00")) >= MIN_AGE]
    rows.sort(key=lambda r: -r[0])
    return rows[:max(1, round(len(rows) * TOP_SHARE))]


def tried(d):
    """Published as a trial already, or failed twice (on two different days)."""
    try:
        t = json.loads((d / "trial.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return "media_id" in t or t.get("fails", 0) >= 2


def pick():
    if failed_today():
        return None
    for _, d in ranking():
        if not tried(d) and (d / "reel.json").exists():
            return d
    return None


if __name__ == "__main__":
    if "--show" in sys.argv:
        for s, d in ranking():
            print(f"{s:7d}  {d.name}{'  (denendi)' if tried(d) else ''}", file=sys.stderr)
    d = pick()
    if d:
        print(d.relative_to(ROOT).as_posix())
