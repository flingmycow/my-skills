#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "youtube-transcript-api>=1.0.0",
# ]
# ///
"""Extract timestamped YouTube transcript chunks for active-learning study sprints.

Usage:
  uv run --python 3.13 skills/active-learning/scripts/fetch_youtube_transcript.py "<url_or_id>" --format markdown
  uv run --python 3.13 skills/active-learning/scripts/fetch_youtube_transcript.py "<url_or_id>" --format json --chunk-seconds 180
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from typing import Any
from urllib.parse import parse_qs, urlparse

_VIDEO_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
_YOUTUBE_HOSTS = {
    "youtube.com",
    "www.youtube.com",
    "m.youtube.com",
    "music.youtube.com",
    "youtube-nocookie.com",
    "www.youtube-nocookie.com",
    "youtu.be",
    "www.youtu.be",
}


def extract_video_id(url_or_id: str) -> str:
    """Extract an 11-character YouTube video ID from a URL or bare ID."""
    candidate = (url_or_id or "").strip()
    if _VIDEO_ID_RE.match(candidate):
        return candidate

    if "://" not in candidate and ("/" in candidate or "." in candidate):
        candidate = f"https://{candidate}"

    parsed = urlparse(candidate)
    host = (parsed.hostname or "").lower()
    if host not in _YOUTUBE_HOSTS:
        raise ValueError(f"Unsupported or non-YouTube URL: {url_or_id!r}")

    video_id: str | None = None
    if host in {"youtu.be", "www.youtu.be"}:
        parts = [p for p in parsed.path.split("/") if p]
        if parts:
            video_id = parts[0]
    else:
        query_v = parse_qs(parsed.query).get("v")
        if query_v and query_v[0]:
            video_id = query_v[0]
        else:
            parts = [p for p in parsed.path.split("/") if p]
            if len(parts) >= 2 and parts[0] in {"shorts", "live", "embed", "v"}:
                video_id = parts[1]

    if not video_id or not _VIDEO_ID_RE.match(video_id):
        raise ValueError(f"Could not extract valid 11-char video ID from: {url_or_id!r}")
    return video_id


def _format_timestamp(seconds: int) -> str:
    hours, rem = divmod(max(0, int(seconds)), 3600)
    minutes, secs = divmod(rem, 60)
    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def _read_snippet(item: Any) -> tuple[float, str]:
    if isinstance(item, dict):
        start = float(item.get("start", 0.0))
        text = str(item.get("text", ""))
    else:
        start = float(getattr(item, "start", 0.0))
        text = str(getattr(item, "text", ""))
    cleaned = " ".join(text.split())
    return start, cleaned


def group_segments(segments: Any, chunk_seconds: int = 180) -> list[dict[str, Any]]:
    """Group raw caption snippets into readable timestamped windows."""
    window = max(15, int(chunk_seconds))
    chunks: list[dict[str, Any]] = []
    bucket_index: int | None = None
    bucket_start: int = 0
    bucket_texts: list[str] = []

    for item in segments:
        start, text = _read_snippet(item)
        if not text:
            continue
        idx = int(start // window)
        if bucket_index is None:
            bucket_index = idx
            bucket_start = int(start)
            bucket_texts = [text]
        elif idx == bucket_index:
            bucket_texts.append(text)
        else:
            chunks.append(
                {
                    "start_seconds": bucket_start,
                    "timestamp": _format_timestamp(bucket_start),
                    "text": " ".join(bucket_texts),
                }
            )
            bucket_index = idx
            bucket_start = int(start)
            bucket_texts = [text]

    if bucket_texts:
        chunks.append(
            {
                "start_seconds": bucket_start,
                "timestamp": _format_timestamp(bucket_start),
                "text": " ".join(bucket_texts),
            }
        )
    return chunks


def _select_best_transcript(transcript_list: Any) -> Any:
    entries = list(transcript_list)
    if not entries:
        return None

    def is_en(entry: Any) -> bool:
        code = str(getattr(entry, "language_code", "")).lower()
        return code == "en" or code.startswith("en-")

    manual_en = [e for e in entries if is_en(e) and not bool(getattr(e, "is_generated", False))]
    if manual_en:
        return manual_en[0]

    auto_en = [e for e in entries if is_en(e) and bool(getattr(e, "is_generated", False))]
    if auto_en:
        return auto_en[0]

    manual_any = [e for e in entries if not bool(getattr(e, "is_generated", False))]
    if manual_any:
        return manual_any[0]

    return entries[0]


def _classify_error(exc: Exception) -> str:
    name = exc.__class__.__name__.lower()
    msg = str(exc).lower()
    if "disabled" in name or "notranscript" in name or "disabled" in msg or "no transcript" in msg:
        return "CAPTIONS_DISABLED"
    if "unavailable" in name or "invalidvideoid" in name or "unavailable" in msg or "private" in msg:
        return "VIDEO_UNAVAILABLE"
    return "NETWORK_ERROR"


def fetch_transcript_payload(
    url_or_id: str,
    chunk_seconds: int = 180,
    api_client: Any | None = None,
) -> dict[str, Any]:
    """Fetch and chunk a YouTube transcript without raising unhandled exceptions."""
    try:
        video_id = extract_video_id(url_or_id)
    except ValueError as exc:
        return {
            "ok": False,
            "video_id": None,
            "error_code": "INVALID_URL",
            "message": str(exc),
        }

    watch_url = f"https://www.youtube.com/watch?v={video_id}"

    try:
        if api_client is None:
            from youtube_transcript_api import YouTubeTranscriptApi  # type: ignore

            api_client = YouTubeTranscriptApi()

        if hasattr(api_client, "list"):
            transcript_list = api_client.list(video_id)
        else:
            transcript_list = api_client.list_transcripts(video_id)

        chosen = _select_best_transcript(transcript_list)
        if chosen is None:
            return {
                "ok": False,
                "video_id": video_id,
                "watch_url": watch_url,
                "error_code": "CAPTIONS_DISABLED",
                "message": "No caption tracks were returned for this video.",
            }

        raw_snippets = chosen.fetch()
        chunks = group_segments(raw_snippets, chunk_seconds=chunk_seconds)
        if not chunks:
            return {
                "ok": False,
                "video_id": video_id,
                "watch_url": watch_url,
                "error_code": "CAPTIONS_DISABLED",
                "message": "Caption track was empty.",
            }

        return {
            "ok": True,
            "video_id": video_id,
            "watch_url": watch_url,
            "language_code": str(getattr(chosen, "language_code", "unknown")),
            "is_generated": bool(getattr(chosen, "is_generated", False)),
            "chunks": chunks,
        }
    except Exception as exc:
        return {
            "ok": False,
            "video_id": video_id,
            "watch_url": watch_url,
            "error_code": _classify_error(exc),
            "message": str(exc),
        }


def _format_markdown(payload: dict[str, Any]) -> str:
    if not payload.get("ok"):
        return (
            f"TRANSCRIPT_UNAVAILABLE ({payload.get('error_code')}): {payload.get('message')}\n"
            "Fallback: Check indexed web summaries for this video ID, or ask the learner to "
            "click '...more -> Show transcript' on YouTube and paste the text. Never guess from the title alone."
        )
    header = (
        f"# YouTube Transcript ({payload['video_id']})\n"
        f"- Source: {payload['watch_url']}\n"
        f"- Language: `{payload.get('language_code', 'unknown')}` "
        f"({'auto-generated' if payload.get('is_generated') else 'manual'})\n"
    )
    body = "\n".join(f"- **[{c['timestamp']}]** {c['text']}" for c in payload["chunks"])
    return f"{header}\n{body}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Fetch timestamped YouTube transcript chunks.")
    parser.add_argument("url_or_id", help="YouTube watch/share/shorts/live URL or 11-char video ID")
    parser.add_argument("--chunk-seconds", type=int, default=180, help="Seconds per grouped chunk (default: 180)")
    parser.add_argument("--format", choices=("json", "markdown"), default="json", help="Output format")
    args = parser.parse_args(argv)

    payload = fetch_transcript_payload(args.url_or_id, chunk_seconds=args.chunk_seconds)
    if args.format == "markdown":
        print(_format_markdown(payload))
    else:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
