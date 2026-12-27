"""Applies the growth routine's packaging changes and keeps the documentary playlist (owner, 2026-11-30: do everything
to get the documentaries watched more).

youtube/data/refresh.json is a list the routine (youtube/GROWTH.md) appends to:
  {"video_id": "...", "title": "<new title, <=60>", "thumbnail": "youtube/data/thumbs/<file>.jpg", "reason": "..."}
Either field may be left out. This applies every entry without "applied_at", then writes applied_at and the view count
at that moment (views_before), so yt_analyze/the routine can compare views per day before and after.

Every public documentary is also kept in the channel playlist "Belgeseller" (newest first), so a viewer who finishes
one is offered the next.

  python youtube/tools/yt_refresh.py
Needs env YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN.
"""
import datetime as dt
import io
import json
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from yt_upload import access_token, request  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "youtube" / "data"
API = "https://www.googleapis.com/youtube/v3/"
PLAYLIST = "Belgeseller"


def get(path, tok, **p):
    return json.load(request(API + path + "?" + urllib.parse.urlencode(p), tok, method="GET"))


def send(path, tok, body, method="POST", **p):
    return json.load(request(API + path + "?" + urllib.parse.urlencode(p), tok, json.dumps(body).encode(), method=method,
                             headers={"Content-Type": "application/json"}))


def apply_refresh(tok):
    f = DATA / "refresh.json"
    try:
        todo = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return
    changed = False
    for e in todo:
        if e.get("applied_at"):
            continue
        v = get("videos", tok, part="snippet,statistics", id=e["video_id"])["items"]
        if not v:
            e["applied_at"], e["error"] = dt.datetime.now(dt.timezone.utc).isoformat(), "video not found"
            changed = True
            continue
        sn = v[0]["snippet"]
        if e.get("title"):
            body = {"id": e["video_id"], "snippet": {k: sn[k] for k in ("title", "description", "categoryId", "tags",
                                                                       "defaultLanguage", "defaultAudioLanguage")
                                                     if k in sn}}
            e["old_title"] = sn["title"]
            body["snippet"]["title"] = e["title"][:100]
            send("videos", tok, body, method="PUT", part="snippet")
        if e.get("thumbnail"):
            from PIL import Image
            buf = io.BytesIO()
            Image.open(ROOT / e["thumbnail"]).convert("RGB").save(buf, "JPEG", quality=90)
            request(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={e['video_id']}", tok,
                    buf.getvalue(), headers={"Content-Type": "image/jpeg"})
        e["applied_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
        e["views_before"] = int(v[0]["statistics"].get("viewCount", 0))
        changed = True
        print(f"refreshed {e['video_id']}: {e.get('title') or ''} {e.get('thumbnail') or ''}")
    if changed:
        f.write_text(json.dumps(todo, ensure_ascii=False, indent=1), encoding="utf-8")


def playlist(tok):
    """Create "Belgeseller" once (id kept in youtube/data/playlists.json) and add the documentaries missing from it."""
    f = DATA / "playlists.json"
    try:
        known = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        known = {}
    if PLAYLIST not in known:
        r = send("playlists", tok, {"snippet": {"title": PLAYLIST, "defaultLanguage": "tr",
                                                "description": "Terra Wild Nature hayvan belgeselleri: her Çarşamba ve "
                                                               "Cumartesi 20:00'de yeni bir belgesel."},
                                    "status": {"privacyStatus": "public"}}, part="snippet,status")
        known[PLAYLIST] = r["id"]
        f.write_text(json.dumps(known, ensure_ascii=False, indent=1), encoding="utf-8")
    pid, have, page = known[PLAYLIST], set(), None
    while True:
        r = get("playlistItems", tok, part="contentDetails", playlistId=pid, maxResults=50, **({"pageToken": page} if page else {}))
        have |= {i["contentDetails"]["videoId"] for i in r["items"]}
        if not (page := r.get("nextPageToken")):
            break
    videos = json.loads((DATA / "videos.json").read_text(encoding="utf-8"))
    docs = sorted((v["published_at"], vid) for vid, v in videos.items() if v["kind"] == "doc" and v["public"])
    for _, vid in docs:               # oldest first, each at position 0: the newest ends up on top
        if vid not in have:
            send("playlistItems", tok, {"snippet": {"playlistId": pid, "position": 0,
                                                    "resourceId": {"kind": "youtube#video", "videoId": vid}}},
                 part="snippet")
            print(f"added {vid} to {PLAYLIST}")


def audio_language(tok, per_run=8):
    """english.localize() left defaultAudioLanguage out, so YouTube set it to en-US on every video (found 2026-12-27):
    put Turkish back, a few per run (50 quota units each; the daily quota also has to carry the uploads)."""
    ids = list(json.loads((DATA / "videos.json").read_text(encoding="utf-8")))
    left = per_run
    for i in range(0, len(ids), 50):
        for v in get("videos", tok, part="snippet", id=",".join(ids[i:i + 50]))["items"]:
            sn = v["snippet"]
            if sn.get("defaultAudioLanguage") == "tr" or left == 0:
                continue
            body = {k: sn[k] for k in ("title", "description", "categoryId", "tags", "defaultLanguage") if k in sn}
            send("videos", tok, {"id": v["id"], "snippet": {**body, "defaultAudioLanguage": "tr"}}, method="PUT",
                 part="snippet")
            left -= 1
            print(f"audio language tr: {v['id']}")


if __name__ == "__main__":
    tok = access_token()
    apply_refresh(tok)
    playlist(tok)
    audio_language(tok)
