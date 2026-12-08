"""The scheduler: compares what went out today (Turkey time) with the schedule and prints the workflows that have to
run now. watchdog.yml runs this every 5 minutes in a job that lasts ~5.5 hours and then starts its own next run,
because GitHub's own cron skipped most runs (30 Nov: the hourly Shorts cron ran twice, no post went out 09:00-18:00).
Posts, Reels and Shorts have no cron of their own any more, so a late cron can never add an extra post.

  python tools/watchdog.py          prints one workflow file per line (publish.yml, publish-reel.yml, ...)
  python tools/watchdog.py --show   also explains the counts
"""
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "youtube" / "tools"))
TR = dt.timezone(dt.timedelta(hours=3))
START = dt.date(2026, 11, 5)              # the 5 posts / 3 reels schedule starts here (5 quiz Shorts from 2026-11-22)

# (workflow, start times in Turkey, minutes after a start time before it is dispatched)
SCHEDULE = {
    "post": ("publish.yml", ["09:00", "12:00", "15:30", "18:00", "22:00"], 0),
    "reel": ("publish-reel.yml", ["10:15", "13:15", "19:45"], 0),   # the video takes ~10 min: up at 10:30, 13:30, 20:00
    "trial": ("trial-reel.yml", ["16:45"], 0),   # one trial Reel a day from the best posted Reels (tools/trial.py)
    # Shorts: youtube-shorts.yml runs hourly and catches up by itself (hours in youtube/data/plan.json)
}


def stamp(f, key):
    try:
        t = json.loads(f.read_text(encoding="utf-8")).get(key)
        return dt.datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(TR) if t else None
    except (OSError, ValueError):
        return None


def done_today(kind, today):
    files = {"post": (ROOT.glob("posted/*/published.json"), "published_at"),
             "reel": (ROOT.glob("posted_reels/*/published.json"), "published_at"),
             "short": (ROOT.glob("posted/*/youtube.json"), "uploaded_at"),
             "trial": (ROOT.glob("posted_reels/*/trial.json"), "published_at")}[kind]
    return sum(1 for f in files[0] if (t := stamp(f, files[1])) and t.date() == today)


def has_work(kind):
    if kind == "post":
        return any((d / "post.json").exists() for d in (ROOT / "queue").iterdir())
    if kind == "reel":
        return any((d / "reel.json").exists() for d in (ROOT / "queue_reels").iterdir())
    if kind == "trial":
        import trial
        return bool(trial.pick())
    import shorts
    return bool(shorts.pick(force=True))


def main():
    now = dt.datetime.now(TR)
    out = []
    if now.date() >= START:
        for kind, (wf, slots, grace) in SCHEDULE.items():
            due = sum(1 for s in slots
                      if now >= dt.datetime.combine(now.date(), dt.time.fromisoformat(s), TR) + dt.timedelta(minutes=grace))
            done = done_today(kind, now.date())
            work = has_work(kind) if done < due else False
            if "--show" in sys.argv:
                print(f"{kind}: due {due}, done {done}, work {work}", file=sys.stderr)
            if done < due and work:
                out.append(wf)
        import shorts
        if shorts.pick():                          # hours, gap and quota from youtube/data/plan.json
            out.append("youtube-shorts.yml")
    try:                                           # YouTube measurements every 6 hours
        last = (ROOT / "youtube" / "data" / "channel.csv").read_text(encoding="utf-8").strip().splitlines()[-1]
        age = dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(last.split(",")[0])
    except (OSError, ValueError, IndexError):
        age = dt.timedelta(days=1)
    if age > dt.timedelta(hours=6):
        out.append("youtube-stats.yml")
    print("\n".join(out))


if __name__ == "__main__":
    main()
