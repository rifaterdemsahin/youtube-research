#!/usr/bin/env python3
"""
yt_outlier_collector.py — find AI videos whose views far exceed the channel's subscriber count.

Outlier factor = video views / channel subscribers
  e.g. 20,000 views on a 2,000-sub channel  ->  factor 10.0

Uses the official YouTube Data API v3 (standard library only, no pip installs).

Setup:
  1. Google Cloud Console -> enable "YouTube Data API v3" -> create an API key
  2. export YOUTUBE_API_KEY="your-key"
  3. python3 yt_outlier_collector.py --days 30 --min-ratio 10

Quota (default 10,000 units/day):
  search.list   = 100 units per page (50 results)   <- the expensive part
  videos.list   =   1 unit per 50 videos
  channels.list =   1 unit per 50 channels
  The defaults (12 queries x 2 pages) cost ~2,450 units per run.
"""

import argparse
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

API = "https://www.googleapis.com/youtube/v3"

DEFAULT_QUERIES = [
    "AI agents", "artificial intelligence", "ChatGPT", "Claude AI",
    "LLM tutorial", "AI tools", "Gemini AI", "AI automation",
    "machine learning", "prompt engineering", "n8n AI agent", "RAG tutorial",
]

# Words used to keep only AI-related videos when --strict is set
AI_KEYWORDS = [
    "ai", "a.i.", "artificial intelligence", "llm", "gpt", "chatgpt", "claude",
    "gemini", "openai", "anthropic", "agent", "machine learning", "deep learning",
    "neural", "prompt", "rag", "copilot", "midjourney", "stable diffusion",
    "automation", "n8n", "langchain", "mcp", "grok", "llama", "mistral", "deepseek",
]


class QuotaTracker:
    def __init__(self):
        self.used = 0

    def add(self, units):
        self.used += units


def resolve_auth():
    key = os.environ.get("YOUTUBE_API_KEY")
    if key and key.startswith("oauth:"):
        return key[6:], True
    if key:
        return key, False

    # Check Azure Key Vault for youtube-token
    try:
        import subprocess
        cmd = ['az', 'keyvault', 'secret', 'show', '--vault-name', 'dp-kv-deliverypilot', '--name', 'youtube-token', '--query', 'value', '-o', 'tsv']
        raw = subprocess.check_output(cmd, text=True, stderr=subprocess.DEVNULL).strip()
        tok = json.loads(raw)
        client_id = tok['client_id']
        client_secret = tok['client_secret']
        refresh_token = tok['refresh_token']
        token_uri = tok.get('token_uri', 'https://oauth2.googleapis.com/token')

        data = urllib.parse.urlencode({
            'client_id': client_id,
            'client_secret': client_secret,
            'refresh_token': refresh_token,
            'grant_type': 'refresh_token'
        }).encode()
        req = urllib.request.Request(token_uri, data=data, method='POST')
        with urllib.request.urlopen(req) as resp:
            token = json.loads(resp.read().decode())['access_token']
            return token, True
    except Exception:
        pass

    sys.exit("Set YOUTUBE_API_KEY first or configure Azure Key Vault youtube-token.")


def api_get(endpoint, params, auth, quota, cost, retries=3):
    token, is_bearer = auth
    if is_bearer:
        url = f"{API}/{endpoint}?{urllib.parse.urlencode(params)}"
        req = urllib.request.Request(url)
        req.add_header("Authorization", f"Bearer {token}")
    else:
        params = {**params, "key": token}
        url = f"{API}/{endpoint}?{urllib.parse.urlencode(params)}"
        req = urllib.request.Request(url)
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                quota.add(cost)
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="ignore")
            if e.code == 403 and "quota" in body.lower():
                sys.exit(f"[stop] Quota exceeded after ~{quota.used} units. Try again tomorrow.")
            if e.code in (500, 503) and attempt < retries - 1:
                time.sleep(2 ** attempt)
                continue
            sys.exit(f"[error] {endpoint} HTTP {e.code}: {body[:300]}")
        except urllib.error.URLError as e:
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
                continue
            sys.exit(f"[error] network: {e}")


def chunks(items, n=50):
    for i in range(0, len(items), n):
        yield items[i:i + n]


def search_videos(query, auth, quota, published_after, pages, region, lang, duration, order):
    ids, token = [], None
    for _ in range(pages):
        params = {
            "part": "id", "q": query, "type": "video", "maxResults": 50,
            "order": order, "publishedAfter": published_after,
        }
        if region:
            params["regionCode"] = region
        if lang:
            params["relevanceLanguage"] = lang
        if duration != "any":
            params["videoDuration"] = duration
        if token:
            params["pageToken"] = token
        data = api_get("search", params, auth, quota, cost=100)
        ids += [it["id"]["videoId"] for it in data.get("items", []) if it["id"].get("videoId")]
        token = data.get("nextPageToken")
        if not token:
            break
    return ids


def fetch_videos(ids, auth, quota):
    out = {}
    for batch in chunks(ids):
        data = api_get("videos", {"part": "snippet,statistics,contentDetails",
                                  "id": ",".join(batch)}, auth, quota, cost=1)
        for v in data.get("items", []):
            out[v["id"]] = v
    return out


def fetch_channels(ids, auth, quota):
    out = {}
    for batch in chunks(ids):
        data = api_get("channels", {"part": "snippet,statistics",
                                    "id": ",".join(batch)}, auth, quota, cost=1)
        for c in data.get("items", []):
            out[c["id"]] = c
    return out


def parse_duration(iso):
    """PT1H2M3S -> seconds"""
    total, num = 0, ""
    for ch in iso.replace("PT", "").replace("P", ""):
        if ch.isdigit():
            num += ch
        elif ch in "HMS" and num:
            total += int(num) * {"H": 3600, "M": 60, "S": 1}[ch]
            num = ""
    return total


def is_ai_related(title, description, tags):
    text = f" {title} {description[:500]} {' '.join(tags)} ".lower()
    for kw in AI_KEYWORDS:
        if kw in ("ai", "a.i.", "rag", "mcp", "gpt"):
            # match as whole word to avoid "said", "drag", etc.
            if any(f"{sep}{kw}{end}" in text for sep in " #(" for end in " .,:!?)-|"):
                return True
        elif kw in text:
            return True
    return False


def main():
    p = argparse.ArgumentParser(description="Find AI YouTube videos with high views-to-subscribers ratio.")
    p.add_argument("--queries", nargs="+", default=DEFAULT_QUERIES, help="search terms")
    p.add_argument("--queries-file", help="text file, one query per line (overrides --queries)")
    p.add_argument("--days", type=int, default=30, help="only videos published in the last N days")
    p.add_argument("--pages", type=int, default=2, help="search pages per query (50 results, 100 units each)")
    p.add_argument("--order", default="viewCount", choices=["viewCount", "relevance", "date", "rating"])
    p.add_argument("--min-ratio", type=float, default=10.0, help="minimum views/subs factor")
    p.add_argument("--min-views", type=int, default=5000, help="ignore videos below this view count")
    p.add_argument("--max-subs", type=int, default=500000, help="ignore channels above this many subs")
    p.add_argument("--min-subs", type=int, default=100, help="ignore tiny channels (ratio noise)")
    p.add_argument("--duration", default="any", choices=["any", "short", "medium", "long"],
                   help="short <4min, medium 4-20min, long >20min")
    p.add_argument("--exclude-shorts", action="store_true", help="drop videos of 60s or less")
    p.add_argument("--region", default="", help="e.g. GB, US")
    p.add_argument("--lang", default="en", help="relevance language, e.g. en, tr")
    p.add_argument("--strict", action="store_true", help="keep only videos whose text matches AI keywords")
    p.add_argument("--out", default="ai_outliers", help="output file prefix")
    args = p.parse_args()

    auth = resolve_auth()

    queries = args.queries
    if args.queries_file:
        with open(args.queries_file) as f:
            queries = [l.strip() for l in f if l.strip() and not l.startswith("#")]

    est = len(queries) * args.pages * 100
    print(f"[plan] {len(queries)} queries x {args.pages} pages ~ {est} search units (+ a few for details)")
    if est > 9000:
        print("[warn] this may exceed the default 10,000/day quota")

    quota = QuotaTracker()
    published_after = (datetime.now(timezone.utc) - timedelta(days=args.days)).strftime("%Y-%m-%dT%H:%M:%SZ")

    # 1. search
    video_query = {}
    for q in queries:
        ids = search_videos(q, auth, quota, published_after, args.pages,
                            args.region, args.lang, args.duration, args.order)
        for vid in ids:
            video_query.setdefault(vid, q)
        print(f"[search] {q!r}: {len(ids)} videos (quota used ~{quota.used})")

    # 2. video details
    videos = fetch_videos(list(video_query), auth, quota)
    print(f"[videos] {len(videos)} unique videos fetched")

    # 3. channel details
    channel_ids = list({v["snippet"]["channelId"] for v in videos.values()})
    channels = fetch_channels(channel_ids, auth, quota)
    print(f"[channels] {len(channels)} channels fetched")

    # 4. score
    now = datetime.now(timezone.utc)
    rows, skipped = [], {"hidden_subs": 0, "filters": 0, "not_ai": 0}
    for vid, v in videos.items():
        sn, st = v["snippet"], v.get("statistics", {})
        ch = channels.get(sn["channelId"])
        if not ch:
            continue
        cst = ch.get("statistics", {})
        if cst.get("hiddenSubscriberCount"):
            skipped["hidden_subs"] += 1
            continue

        views = int(st.get("viewCount", 0))
        subs = int(cst.get("subscriberCount", 0))
        dur = parse_duration(v.get("contentDetails", {}).get("duration", "PT0S"))

        if (views < args.min_views or subs < args.min_subs or subs > args.max_subs
                or (args.exclude_shorts and dur <= 60)):
            skipped["filters"] += 1
            continue
        if args.strict and not is_ai_related(sn["title"], sn.get("description", ""), sn.get("tags", [])):
            skipped["not_ai"] += 1
            continue

        ratio = views / subs
        if ratio < args.min_ratio:
            skipped["filters"] += 1
            continue

        published = datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00"))
        age_days = max((now - published).total_seconds() / 86400, 0.1)
        ch_views = int(cst.get("viewCount", 0))
        ch_videos = max(int(cst.get("videoCount", 1)), 1)
        avg_views = ch_views / ch_videos
        likes = int(st.get("likeCount", 0))

        rows.append({
            "outlier_factor": round(ratio, 2),
            "views": views,
            "subscribers": subs,
            "views_per_day": round(views / age_days),
            "vs_channel_avg": round(views / avg_views, 2) if avg_views else None,
            "likes": likes,
            "comments": int(st.get("commentCount", 0)),
            "like_rate_pct": round(likes / views * 100, 2) if views else 0,
            "duration_sec": dur,
            "is_short": dur <= 60,
            "age_days": round(age_days, 1),
            "published_at": sn["publishedAt"],
            "title": sn["title"],
            "channel": sn["channelTitle"],
            "channel_videos": ch_videos,
            "matched_query": video_query[vid],
            "video_url": f"https://www.youtube.com/watch?v={vid}",
            "channel_url": f"https://www.youtube.com/channel/{sn['channelId']}",
            "tags": "|".join(sn.get("tags", [])[:15]),
            "collected_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        })

    rows.sort(key=lambda r: r["outlier_factor"], reverse=True)

    # 5. save
    stamp = now.strftime("%Y%m%d_%H%M")
    csv_path, json_path = f"{args.out}_{stamp}.csv", f"{args.out}_{stamp}.json"
    if rows:
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump({"params": vars(args) | {"queries": queries}, "quota_used": quota.used,
                   "skipped": skipped, "results": rows}, f, indent=2, ensure_ascii=False)

    print(f"\n[done] {len(rows)} outliers (factor >= {args.min_ratio}) | skipped {skipped} | quota ~{quota.used}")
    for r in rows[:15]:
        print(f"  x{r['outlier_factor']:>7}  {r['views']:>9,} views / {r['subscribers']:>7,} subs  "
              f"{r['channel'][:22]:<22}  {r['title'][:60]}")
    if rows:
        print(f"\nSaved: {csv_path}  and  {json_path}")


if __name__ == "__main__":
    main()
