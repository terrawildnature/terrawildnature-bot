"""YouTube measurements for the growth loop (owner, 2026-11-30: "every day more views and subscribers; find out why a
video is watched less and change the format until one works").

Every run appends one snapshot of every video's views/likes/comments to youtube/data/snapshots.csv and the channel
totals to youtube/data/channel.csv, and rewrites youtube/data/videos.json: what each video is (Short format, teaser,
documentary), when it went up (Turkey time), its title and the post data behind it. yt_analyze.py reads these.

  python youtube/tools/yt_stats.py
Needs env YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (GitHub secrets).
"""
import csv
import datetime as dt
import json
import re
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from yt_upload import access_token, request  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "youtube" / "data"
TR = dt.timezone(dt.timedelta(hours=3))


def api(path, tok, **params):
    url = "https://www.googleapis.com/youtube/v3/" + path + "?" + urllib.parse.urlencode(params)
    return json.load(request(url, tok, method="GET"))


def seconds(d):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d)
    h, mi, s = (int(x or 0) for x in m.groups())
    return h * 3600 + mi * 60 + s


def load(f):
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def known():
    """video id -> what the repo knows about it (kind, format, post data, upload time)."""
    out = {}
    for f in ROOT.glob("posted/*/youtube.json"):
        j, post = load(f), load(f.parent / "post.json")
        out[j.get("video_id")] = {"kind": "short", "format": j.get("format", "tahmin"), "music": j.get("music"),
                                  "source": f.parent.name, "group": post.get("group"),
                                  "hook_style": post.get("hook_style"), "uploaded_at": j.get("uploaded_at")}
    for f in ROOT.glob("youtube/doc_shorts/*/youtube.json"):   # the documentary's own mini Short
        j, post = load(f), load(f.parent / "post.json")
        out[j.get("video_id")] = {"kind": "short", "format": "docmini", "source": f.parent.name, "group": post.get("group"),
                                  "doc": post.get("doc"), "uploaded_at": j.get("uploaded_at")}
    for f in ROOT.glob("posted_reels/*/youtube.json"):
        j, reel = load(f), load(f.parent / "reel.json")
        out[j.get("video_id")] = {"kind": "short", "format": "reels", "source": f.parent.name,
                                  "group": reel.get("group"), "hook_style": reel.get("hook_style"),
                                  "uploaded_at": j.get("uploaded_at")}
    for f in ROOT.glob("youtube/docs/*/status.json"):
        j, meta = load(f), load(f.parent / "meta.json")
        out[j.get("video_id")] = {"kind": "doc", "format": meta.get("format") or meta.get("journey", {}).get("mode")
                                  or "doc", "source": f.parent.name, "uploaded_at": j.get("uploaded_at")}
    for f in ROOT.glob("youtube/docs/*/teaser.json"):
        j = load(f)
        out[j.get("video_id")] = {"kind": "short", "format": "teaser", "source": f.parent.name,
                                  "uploaded_at": j.get("uploaded_at")}
    out.pop(None, None)
    return out


def analytics(tok):
    """Lifetime YouTube Analytics per video (needs the yt-analytics.readonly scope, granted 2026-11-30): how much of
    the video people watch and how many subscribed from it. Lags 2-3 days. {} if the API is not reachable."""
    end = dt.date.today().isoformat()
    try:
        r = json.load(request("https://youtubeanalytics.googleapis.com/v2/reports?" + urllib.parse.urlencode({
            "ids": "channel==MINE", "startDate": "2026-11-01", "endDate": end, "dimensions": "video",
            "metrics": "views,averageViewPercentage,averageViewDuration,subscribersGained,subscribersLost,shares",
            "sort": "-views", "maxResults": 200}), tok, method="GET"))
    except Exception as e:
        print(f"analytics not available: {e}")
        return {}
    names = [c["name"] for c in r["columnHeaders"]]
    return {row[0]: {"a_" + n: row[i] for i, n in enumerate(names) if n != "video"} for row in r.get("rows", [])}


def reach(tok):
    """Thumbnail impressions and click-through rate per video from the YouTube Reporting API (job
    channel_reach_basic_a1, created 2026-12-27; the Analytics API has no impressions). Daily CSV reports are summed
    into youtube/data/reach.json once each. Returns {video: {"r_impressions": n, "r_ctr": %}}; {} when unavailable."""
    f = DATA / "reach.json"
    try:
        store = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        store = {"done": [], "days": {}}
    try:
        base = "https://youtubereporting.googleapis.com/v1/jobs"
        jobs = json.load(request(base, tok, method="GET")).get("jobs", [])
        job = next(j["id"] for j in jobs if j["reportTypeId"] == "channel_reach_basic_a1")
        reports = json.load(request(f"{base}/{job}/reports", tok, method="GET")).get("reports", [])
        for r in reports:
            if r["id"] in store["done"]:
                continue
            rows = csv.DictReader(request(r["downloadUrl"], tok, method="GET").read().decode("utf-8").splitlines())
            for row in rows:
                day = store["days"].setdefault(row["video_id"], {}).setdefault(row["date"], [0, 0.0])
                n = int(float(row.get("video_thumbnail_impressions") or 0))
                day[0] += n
                day[1] += n * float(row.get("video_thumbnail_impressions_ctr") or 0)   # clicks, CTR is a fraction
            store["done"].append(r["id"])
        f.write_text(json.dumps(store), encoding="utf-8")
    except Exception as e:
        print(f"reach report not available: {e}")
    out = {}
    for vid, days in store["days"].items():
        n = sum(d[0] for d in days.values())
        if n:
            out[vid] = {"r_impressions": n, "r_ctr": round(100 * sum(d[1] for d in days.values()) / n, 2)}
    return out


def main():
    tok = access_token()
    ch = api("channels", tok, part="statistics,contentDetails", mine="true")["items"][0]
    uploads = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, page = [], None
    while True:
        p = {"part": "contentDetails", "playlistId": uploads, "maxResults": 50, **({"pageToken": page} if page else {})}
        r = api("playlistItems", tok, **p)
        ids += [i["contentDetails"]["videoId"] for i in r["items"]]
        if not (page := r.get("nextPageToken")):
            break
    ids = list(dict.fromkeys(ids))
    items = []
    for i in range(0, len(ids), 50):
        items += api("videos", tok, part="snippet,statistics,contentDetails,status", id=",".join(ids[i:i + 50]))["items"]

    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    DATA.mkdir(parents=True, exist_ok=True)
    meta, videos, an, rc = known(), {}, analytics(tok), reach(tok)
    for v in items:
        st, sn = v["status"], v["snippet"]
        public = st["privacyStatus"] == "public"
        at = sn["publishedAt"] if public or not st.get("publishAt") else st["publishAt"]
        sec = seconds(v["contentDetails"]["duration"])
        k = meta.get(v["id"], {})
        local = dt.datetime.fromisoformat(at.replace("Z", "+00:00")).astimezone(TR)
        videos[v["id"]] = {"title": sn["title"], "public": public, "published_at": at, "hour_tr": local.hour,
                           "weekday": local.weekday(), "sec": sec,
                           "kind": k.get("kind") or ("doc" if sec > 180 else "short"), "format": k.get("format"),
                           **{x: k[x] for x in ("source", "group", "hook_style", "music", "doc") if k.get(x)},
                           "views": int(v["statistics"].get("viewCount", 0)),
                           "likes": int(v["statistics"].get("likeCount", 0)),
                           "comments": int(v["statistics"].get("commentCount", 0)), **an.get(v["id"], {}),
                           **rc.get(v["id"], {})}
    (DATA / "videos.json").write_text(json.dumps(videos, ensure_ascii=False, indent=1), encoding="utf-8")

    snap = DATA / "snapshots.csv"
    new = not snap.exists()
    with open(snap, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["t", "video_id", "views", "likes", "comments"])
        for vid, v in videos.items():
            if v["public"]:
                w.writerow([now.isoformat(), vid, v["views"], v["likes"], v["comments"]])
    chf = DATA / "channel.csv"
    new = not chf.exists()
    with open(chf, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["t", "subscribers", "views", "videos"])
        s = ch["statistics"]
        w.writerow([now.isoformat(), s["subscriberCount"], s["viewCount"], s["videoCount"]])
    print(f"{len(videos)} videos, {ch['statistics']['subscriberCount']} subscribers, {ch['statistics']['viewCount']} views")


if __name__ == "__main__":
    main()
