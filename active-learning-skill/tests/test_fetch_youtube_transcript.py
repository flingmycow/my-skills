"""Unit tests for skills/active-learning/scripts/fetch_youtube_transcript.py."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path
import pytest

SCRIPT_PATH = (
    Path(__file__).resolve().parents[1]
    / "skills"
    / "active-learning"
    / "scripts"
    / "fetch_youtube_transcript.py"
)


def _load_module():
    if not SCRIPT_PATH.exists():
        raise ModuleNotFoundError(f"Script not found at {SCRIPT_PATH}")
    spec = importlib.util.spec_from_file_location("fetch_youtube_transcript", SCRIPT_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules["fetch_youtube_transcript"] = module
    spec.loader.exec_module(module)
    return module


def test_extract_video_id_variants():
    mod = _load_module()
    assert mod.extract_video_id("https://www.youtube.com/watch?v=2X4EKHL5g1Y&t=90s") == "2X4EKHL5g1Y"
    assert mod.extract_video_id("https://youtu.be/1ps0SOVIX5M?si=xyz") == "1ps0SOVIX5M"
    assert mod.extract_video_id("https://www.youtube.com/shorts/abcdefghijk") == "abcdefghijk"
    assert mod.extract_video_id("https://m.youtube.com/live/abcdefghijk?feature=share") == "abcdefghijk"
    assert mod.extract_video_id("https://www.youtube.com/embed/abcdefghijk") == "abcdefghijk"
    assert mod.extract_video_id("2X4EKHL5g1Y") == "2X4EKHL5g1Y"


def test_extract_video_id_rejects_non_youtube_urls():
    mod = _load_module()
    with pytest.raises(ValueError):
        mod.extract_video_id("https://example.com/watch?v=2X4EKHL5g1Y")
    with pytest.raises(ValueError):
        mod.extract_video_id("not-a-valid-video-id-too-long")


def test_invalid_url_returns_structured_error():
    mod = _load_module()
    res = mod.fetch_transcript_payload("https://example.com/not-youtube")
    assert res["ok"] is False
    assert res["error_code"] == "INVALID_URL"
    assert res["video_id"] is None


def test_group_segments_into_timestamped_chunks():
    mod = _load_module()
    raw = [
        {"start": 0.0, "text": "Focused mode\n"},
        {"start": 45.2, "text": "vs   diffuse mode."},
        {"start": 195.0, "text": "Chunking builds hooks."},
        {"start": 3705.0, "text": "Over one hour mark."},
    ]
    chunks = mod.group_segments(raw, chunk_seconds=180)
    assert len(chunks) == 3
    assert chunks[0] == {
        "start_seconds": 0,
        "timestamp": "00:00",
        "text": "Focused mode vs diffuse mode.",
    }
    assert chunks[1] == {
        "start_seconds": 195,
        "timestamp": "03:15",
        "text": "Chunking builds hooks.",
    }
    assert chunks[2] == {
        "start_seconds": 3705,
        "timestamp": "01:01:45",
        "text": "Over one hour mark.",
    }


class _FakeTranscriptEntry:
    def __init__(self, language_code: str, is_generated: bool, snippets: list[dict]):
        self.language_code = language_code
        self.is_generated = is_generated
        self._snippets = snippets

    def fetch(self):
        return self._snippets


class _FakeTranscriptList:
    def __init__(self, entries: list[_FakeTranscriptEntry]):
        self._entries = entries

    def __iter__(self):
        return iter(self._entries)


def test_auto_generated_fallback_when_manual_english_missing():
    mod = _load_module()

    class FakeAutoOnlyClient:
        def list(self, video_id: str):
            assert video_id == "2X4EKHL5g1Y"
            return _FakeTranscriptList(
                [
                    _FakeTranscriptEntry(
                        "en-US",
                        is_generated=True,
                        snippets=[{"start": 12.0, "text": "Auto caption works."}],
                    )
                ]
            )

    res = mod.fetch_transcript_payload("https://youtu.be/2X4EKHL5g1Y", api_client=FakeAutoOnlyClient())
    assert res["ok"] is True
    assert res["video_id"] == "2X4EKHL5g1Y"
    assert res["is_generated"] is True
    assert res["chunks"] == [{"start_seconds": 12, "timestamp": "00:12", "text": "Auto caption works."}]


def test_disabled_captions_returns_structured_error_without_traceback():
    mod = _load_module()

    class TranscriptsDisabled(Exception):
        pass

    class FakeDisabledClient:
        def list(self, video_id: str):
            raise TranscriptsDisabled("Subtitles are disabled for this video")

    res = mod.fetch_transcript_payload("1ps0SOVIX5M", api_client=FakeDisabledClient())
    assert res["ok"] is False
    assert res["video_id"] == "1ps0SOVIX5M"
    assert res["error_code"] == "CAPTIONS_DISABLED"


def test_cli_json_error_exits_cleanly_without_traceback():
    proc = subprocess.run(
        [sys.executable, str(SCRIPT_PATH), "https://example.com/bad", "--format", "json"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0
    payload = json.loads(proc.stdout)
    assert payload["ok"] is False
    assert payload["error_code"] == "INVALID_URL"


def test_extract_video_id_schemeless_urls():
    mod = _load_module()
    assert mod.extract_video_id("youtu.be/2X4EKHL5g1Y?t=90") == "2X4EKHL5g1Y"
    assert mod.extract_video_id("youtube.com/shorts/abcdefghijk") == "abcdefghijk"
    assert mod.extract_video_id("www.youtube.com/live/abcdefghijk") == "abcdefghijk"
