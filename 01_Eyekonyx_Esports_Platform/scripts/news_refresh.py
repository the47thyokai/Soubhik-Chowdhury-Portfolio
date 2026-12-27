"""Eyekonyx news + live refresh — runs on a schedule (or locally) from the repo root.

Regenerates data/news.json (headline + snippet + link-back only, copyright-safe:
never article bodies) and data/live.status.json (approved streamers via the
official Twitch API). Stdlib only, so the GitHub Action needs no pip installs.
"""
import hashlib, html, json, re, sys, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "data" / "site.config.json"
NEWS = ROOT / "data" / "news.json"
LIVE = ROOT / "data" / "live.status.json"

# source -> feed URL (all public RSS; only headline + description + link are used)
FEEDS = {
    "VLR": "https://www.vlr.gg/rss",
    "DOTCOMX": "https://www.dotcomx.com/feed/",
}
TAGS = {"VLR": "LEAGUE WATCH", "DOTCOMX": "SCENE"}


def http_get(url, timeout=25, headers=None):
    hdrs = {"User-Agent": "eyekonyx-news-bot/1.0 (front-end curation; links back to source)"}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, headers=hdrs)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def parse_feed(xml_bytes):
    root = ET.fromstring(xml_bytes)
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    items = root.findall(".//item")
    out = []
    if items:  # RSS 2.0
        for it in items:
            out.append({
                "title": html.unescape((it.findtext("title") or "").strip()),
                "snippet": clean_snippet(it.findtext("description") or ""),
                "url": (it.findtext("link") or "").strip(),
                "published": it.findtext("pubDate") or "",
            })
    else:  # Atom
        for it in root.findall("atom:entry", ns):
            link = it.find("atom:link", ns)
            out.append({
                "title": html.unescape((it.findtext("atom:title", namespaces=ns) or "").strip()),
                "snippet": clean_snippet(it.findtext("atom:summary", namespaces=ns) or ""),
                "url": link.get("href") if link is not None else "",
                "published": it.findtext("atom:published", default="", namespaces=ns),
            })
    return out


def clean_snippet(raw):
    text = re.sub(r"<[^>]+>", " ", raw)
    text = html.unescape(re.sub(r"\s+", " ", text)).strip()
    return text[:220] + ("…" if len(text) > 220 else "")


def parse_dt(s):
    from email.utils import parsedate_to_datetime
    try:  # RFC 2822, e.g. "Fri, 25 Dec 2026 19:49:22 IST"
        return parsedate_to_datetime(s.strip()).astimezone(timezone.utc)
    except Exception:
        pass
    try:  # ISO, e.g. "2026-12-25T14:49:22Z"
        return datetime.fromisoformat(s.strip().replace("Z", "+00:00")).astimezone(timezone.utc)
    except Exception:
        return None


def generate_ai_image_url(title, tag, source):
    """Generate a copyright-free AI news graphic and save it locally to assets/img/news/.
    Returns the relative site path (e.g. assets/img/news/xyz.jpg) for the JSON."""
    clean_title = re.sub(r"[^\w\s]", " ", title).strip()
    words = [w for w in clean_title.split() if len(w) > 3][:6]
    topic = " ".join(words) or "esports championship"
    prompt = f"hyperrealistic esports gaming arena, {tag}, {topic}, dark navy and neon ice blue lighting, 8k cinematic studio photograph"
    prompt_encoded = urllib.parse.quote(prompt)
    seed = int(hashlib.md5(title.encode("utf-8")).hexdigest()[:8], 16) % 1000000
    remote = f"https://image.pollinations.ai/prompt/{prompt_encoded}?width=1280&height=720&nologo=true&seed={seed}"
    out_dir = ROOT / "assets" / "img" / "news"
    out_dir.mkdir(parents=True, exist_ok=True)
    safe_name = re.sub(r"[^A-Za-z0-9_-]", "_", title)[:48] + ".jpg"
    out_path = out_dir / safe_name
    if out_path.exists():
        return f"assets/img/news/{safe_name}"
    last_err = None
    for attempt in range(3):
        try:
            raw = http_get(remote, timeout=90)
            if len(raw) < 10_000:  # guard against 404/HTML error pages saved as .jpg
                raise RuntimeError(f"unexpected payload ({len(raw)} bytes)")
            out_path.write_bytes(raw)
            print(f"[ai] generated {safe_name}")
            last_err = None
            break
        except Exception as ex:
            last_err = ex
            time.sleep(8)  # pollinations free tier rate-limits; back off and retry
    if last_err:
        print(f"[warn] AI image for '{title[:30]}' failed: {last_err}", file=sys.stderr)
        return ""
    time.sleep(3)  # stay under the free-tier rate limit
    return f"assets/img/news/{safe_name}"


def build_news():
    cfg = json.loads(CONFIG.read_text(encoding="utf-8")) if CONFIG.exists() else {}
    max_age = timedelta(hours=cfg.get("news_max_age_hours", 48))
    now = datetime.now(timezone.utc)
    all_items = []
    for source, url in FEEDS.items():
        try:
            for e in parse_feed(http_get(url)):
                dt = parse_dt(e["published"])
                if not e["title"] or not e["url"]:
                    continue
                all_items.append({"source": source, "tag": TAGS.get(source, "SCENE"), "title": e["title"],
                                  "snippet": e["snippet"], "url": e["url"],
                                  "published": e["published"] or "now", "ts": dt.timestamp() if dt else 0})
        except Exception as ex:
            print(f"[warn] {source} feed failed: {ex}", file=sys.stderr)
    all_items.sort(key=lambda x: x.get("ts") or 0, reverse=True)
    cutoff = (now - max_age).timestamp()
    fresh = [it for it in all_items if it.get("ts") and it["ts"] >= cutoff]
    chosen = fresh or all_items  # never leave the page bare: fall back to the newest available
    for it in chosen[:24]:
        it["image_url"] = generate_ai_image_url(it["title"], it["tag"], it["source"])
    out = {"items": [{k: v for k, v in it.items() if k != "ts"} for it in chosen[:24]],
           "updated": now.isoformat(),
           "note": "Auto-refreshed every 30 min with AI-generated news graphics; items older than "
                   f"{int(max_age.total_seconds() / 3600)}h are pruned (falls back to newest available so the page is never empty)."}
    NEWS.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[ok] news.json: {len(out['items'])} items ({len(fresh)} fresh / {len(all_items)} total)")
    return out


def refresh_live(client_id, client_secret):
    """Live detections for approved streamers only (handles in live.status.json with
    approved:true — club streamers + externally-cleared creators, per the copyright rule)."""
    live = json.loads(LIVE.read_text(encoding="utf-8")) if LIVE.exists() else {"live_streams": [], "socials": []}
    if not client_id or not client_secret:
        print("[skip] Twitch refresh needs TWITCH_CLIENT_ID/SECRET secrets")
        return
    token = json.loads(http_get(f"https://id.twitch.tv/oauth2/token?client_id={client_id}"
                                f"&client_secret={client_secret}&grant_type=client_credentials"))["access_token"]
    auth = {"Authorization": f"OAuth {token}", "Client-Id": client_id}
    approved = [s["handle"] for s in live.get("socials", []) if s.get("approved")]
    streams, batch = [], list(approved)
    for i in range(0, len(batch), 100):  # Helix takes up to 100 user_logins
        r = json.loads(http_get(f"https://api.twitch.tv/helix/streams?first={len(batch) - i}"
                                f"&user_login={','.join(batch[i:i + 100])}", headers=auth))
        streams.extend(r.get("data", []))
    live["live_streams"] = [{
        "handle": s["user_login"], "display": s["user_name"], "viewers": s["viewer_count"],
        "title": s.get("title", ""), "platform": "twitch",
    } for s in streams]
    LIVE.write_text(json.dumps(live, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[ok] live.status.json: {len(live['live_streams'])} approved streamers live")


if __name__ == "__main__":
    build_news()
    import os
    refresh_live(os.environ.get("TWITCH_CLIENT_ID", ""), os.environ.get("TWITCH_CLIENT_SECRET", ""))
