#!/usr/bin/env python3
"""Publish an approved Instagram queue file through the Meta Graph API.

    python3 tools/instagram_publish.py marketing/instagram/queue/2027-01-06-teach-contrast.md [--dry-run]

Reads the file's front matter (format, asset_url, alt, hashtags) and caption,
creates a media container, waits for it to be ready, publishes it, then posts
the hashtags as the first comment. Prints the post ID and permalink.

Needs META_ACCESS_TOKEN and IG_USER_ID in the environment (GRAPH_API_VERSION optional). Refuses files whose
status is not `approved`. Stories cannot be published by API.
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

# Graph API version. v21.0 retires 21 January 2027; each version lives about two
# years from the next release. Override with GRAPH_API_VERSION; see
# research/2026-12-10-platform-changes.md.
GRAPH = "https://graph.facebook.com/" + os.environ.get("GRAPH_API_VERSION", "v25.0")


def read_queue_file(path):
    text = open(path, encoding="utf-8").read()
    if not text.startswith("---"):
        sys.exit("not a queue file (missing front matter)")
    _, front, body = text.split("---", 2)
    meta = {}
    for line in front.strip().splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, body.strip()


def api(method, path, params, token):
    params = dict(params, access_token=token)
    data = urllib.parse.urlencode(params).encode()
    url = f"{GRAPH}/{path}"
    req = urllib.request.Request(url, data=data if method == "POST" else None, method=method)
    if method == "GET":
        req = urllib.request.Request(f"{url}?{data.decode()}")
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def wait_ready(container_id, token, timeout=120):
    for _ in range(timeout // 5):
        status = api("GET", container_id, {"fields": "status_code"}, token)
        if status.get("status_code") == "FINISHED":
            return
        if status.get("status_code") == "ERROR":
            sys.exit(f"container error: {status}")
        time.sleep(5)
    sys.exit("container not ready in time")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path = sys.argv[1]
    dry = "--dry-run" in sys.argv
    meta, caption = read_queue_file(path)

    if meta.get("status") != "approved":
        sys.exit(f"refusing: status is '{meta.get('status')}', not 'approved'")
    fmt = meta.get("format", "single")
    if fmt == "story":
        sys.exit("stories cannot be published by API")
    urls = [u.strip() for u in meta.get("asset_url", "").strip("[]").split(",") if u.strip()]
    if not urls:
        sys.exit("asset_url is empty: upload the asset to a public URL first")

    token = os.environ.get("META_ACCESS_TOKEN")
    ig_user = os.environ.get("IG_USER_ID")
    if dry:
        print(f"[dry run] would publish {fmt} with {len(urls)} asset(s)\n\n{caption}\n\n{meta.get('hashtags', '')}")
        return
    if not token or not ig_user:
        sys.exit("META_ACCESS_TOKEN and IG_USER_ID must be set")

    # Meta's AI-content disclosure (changelog 2026): label posts whose artwork a model made.
    # Freeport posts say "Designed by a model" on the image, so the label goes on by default there.
    ai = meta.get("ai_generated", "true" if meta.get("account") == "freeport" else "false").lower() == "true"
    extra = {"is_ai_generated": "true"} if ai else {}

    if fmt == "single":
        c = api("POST", f"{ig_user}/media", {"image_url": urls[0], "caption": caption, "alt_text": meta.get("alt", ""), **extra}, token)
        container = c["id"]
    elif fmt == "reel":
        # a reel's asset_url is the video; a second URL, if given, is the cover image
        cover = {"cover_url": urls[1]} if len(urls) > 1 else {}
        c = api("POST", f"{ig_user}/media", {"media_type": "REELS", "video_url": urls[0], "caption": caption, **extra, **cover}, token)
        container = c["id"]
        wait_ready(container, token, timeout=600)
    elif fmt == "carousel":
        children = []
        for u in urls:
            child = api("POST", f"{ig_user}/media", {"image_url": u, "is_carousel_item": "true"}, token)
            children.append(child["id"])
        c = api("POST", f"{ig_user}/media", {"media_type": "CAROUSEL", "children": ",".join(children), "caption": caption, **extra}, token)
        container = c["id"]
    else:
        sys.exit(f"unknown format {fmt}")

    wait_ready(container, token)
    published = api("POST", f"{ig_user}/media_publish", {"creation_id": container}, token)
    post_id = published["id"]
    info = api("GET", post_id, {"fields": "permalink"}, token)
    if meta.get("hashtags"):
        api("POST", f"{post_id}/comments", {"message": meta["hashtags"]}, token)
    print(json.dumps({"id": post_id, "permalink": info.get("permalink")}))


if __name__ == "__main__":
    main()
