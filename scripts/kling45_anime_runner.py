#!/usr/bin/env python3
"""Zero-dependency Kling 4.5 2D Anime & 2-Stage Manga-to-Anime CLI runner.

Supports:
  1. Optional Step 0 B&W Manga -> Clean-Plate 16:9 Cel Keyframe via Nano Banana 3 (~$0.042)
  2. Stage 1 Kling 4.5 480p Draft ($0.04165/s promo through Dec 21, 2026) w/ 12fps on-twos prefix
  3. Automatic CONTENT_MODERATION -> wan-3.0-spicy battle-scene rescue ($0 billed on rejection)
  4. Stage 2 14-day draft_task_id -> 1080p frame-locked master promotion ($0.16745/s promo)
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API_BASE = "https://api.apimodels.app/v1"


def api_request(method: str, path: str, token: str, payload: dict | None = None, params: dict | None = None) -> dict:
    url = f"{API_BASE}{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "kling-4-5-anime-skill/1.0.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="ignore")
        try:
            return json.loads(body)
        except Exception:
            return {"code": exc.code, "msg": body}


def colorize_manga_clean_plate(manga_url: str, token: str) -> str:
    print("[Step 0] Colorizing B&W manga panel via Nano Banana 3 (~$0.042)...")
    res = api_request(
        "POST",
        "/images/generations",
        token,
        payload={
            "model": "nano-banana-3",
            "image_urls": [manga_url],
            "aspect_ratio": "16:9",
            "prompt": (
                "Convert this B&W manga panel into a clean 16:9 2D anime production keyframe. "
                "Completely remove all speech bubbles, text, and SFX lettering, reconstructing covered background art. "
                "Preserve original black ink lineart weight; apply flat 1-shadow cel color (no 3D airbrush or rim light)."
            ),
        },
    )
    items = res.get("data") or []
    if not items or not items[0].get("url"):
        raise RuntimeError(f"Manga clean-plate failed ($0 billed): {res.get('msg') or res}")
    url = items[0]["url"]
    print(f"[Step 0] Clean cel keyframe ready: {url}")
    return url


def poll_video(task_id: str, token: str) -> dict:
    while True:
        res = api_request("GET", "/video/generations", token, params={"task_id": task_id})
        data = res.get("data") or {}
        state = data.get("state")
        if state == "completed":
            return data
        if state == "failed":
            raise RuntimeError(f"Task {task_id} failed ($0 billed): {data.get('failMsg') or res}")
        print(f"  polling {task_id}: state={state}...")
        time.sleep(10)


def main() -> int:
    parser = argparse.ArgumentParser(description="Kling 4.5 2D Anime & Manga-to-Anime Runner")
    parser.add_argument("--prompt", help="Anime sakuga prompt or 52K JSON director string")
    parser.add_argument("--image-url", help="Public HTTPS URL of first keyframe or B&W manga panel")
    parser.add_argument("--last-frame-url", help="Optional public HTTPS URL of last keyframe")
    parser.add_argument("--bw-manga", action="store_true", help="Run Step 0 Nano Banana 3 clean-plate cel pass")
    parser.add_argument("--duration", type=int, default=4, help="Whole seconds 3..45 (default: 4)")
    parser.add_argument("--resolution", choices=["480p", "1080p"], default="480p")
    parser.add_argument("--aspect-ratio", default="16:9")
    parser.add_argument("--upgrade-draft", help="Promote an existing 480p draft_task_id to 1080p (within 14 days)")
    parser.add_argument("--no-spicy-fallback", action="store_true", help="Disable automatic wan-3.0-spicy moderation rescue")
    args = parser.parse_args()

    token = os.environ.get("APIMODELS_API_KEY", "").strip()
    if not token:
        print("Error: set APIMODELS_API_KEY (get a key with $0.20 free trial at https://apimodels.app)", file=sys.stderr)
        return 1

    if args.upgrade_draft:
        res = api_request("POST", "/video/generations", token, payload={"model": "kling-4.5", "draft_task_id": args.upgrade_draft})
        if res.get("code") != 200:
            raise RuntimeError(f"1080p upgrade rejected ($0 billed): {res.get('msg')}")
        task_id = res["data"]["taskId"]
        print(f"[Stage 2] Submitted 1080p upgrade taskId={task_id}")
        done = poll_video(task_id, token)
        print(json.dumps({"taskId": task_id, "videoUrl": done["resultUrls"][0]}, indent=2))
        return 0

    if not args.prompt:
        parser.error("--prompt is required unless --upgrade-draft is set")

    first_frame = args.image_url
    if args.bw_manga:
        if not first_frame:
            parser.error("--bw-manga requires --image-url")
        first_frame = colorize_manga_clean_plate(first_frame, token)

    sakuga_prompt = f"[2D hand-drawn cel anime, 12fps on-twos timing, crisp ink lineart, 1-shadow cel shading, zero 3D CGI] {args.prompt}"
    payload = {
        "model": "kling-4.5",
        "resolution": args.resolution,
        "duration": max(3, min(45, args.duration)),
        "aspect_ratio": args.aspect_ratio,
        "prompt": sakuga_prompt,
    }
    if first_frame:
        payload["first_frame_url"] = first_frame
    if args.last_frame_url:
        payload["last_frame_url"] = args.last_frame_url

    res = api_request("POST", "/video/generations", token, payload=payload)
    routed_model = "kling-4.5"
    if res.get("code") != 200 and not args.no_spicy_fallback and any(k in str(res.get("msg", "")).lower() for k in ("moderation", "safety", "content")):
        print("[Rescue] Kling 4.5 triggered CONTENT_MODERATION ($0 billed) -> auto-routing to wan-3.0-spicy...")
        routed_model = "wan-3.0-spicy"
        spicy_payload = {
            "model": "wan-3.0-spicy",
            "resolution": args.resolution,
            "duration": min(15, payload["duration"]),
            "prompt": sakuga_prompt,
        }
        if first_frame:
            spicy_payload["first_frame_url"] = first_frame
        res = api_request("POST", "/video/generations", token, payload=spicy_payload)

    if res.get("code") != 200:
        raise RuntimeError(f"Video generation rejected ($0 billed): {res.get('msg') or res}")

    task_id = res["data"]["taskId"]
    print(f"[Stage 1] Submitted {routed_model} taskId={task_id}")
    done = poll_video(task_id, token)
    print(json.dumps({"model": routed_model, "taskId": task_id, "cleanKeyframeUrl": first_frame, "videoUrl": done["resultUrls"][0]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
