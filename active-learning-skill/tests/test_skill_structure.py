"""Structural, privacy, and progressive-disclosure tests for the active-learning skill."""

from __future__ import annotations

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = REPO_ROOT / "skills" / "active-learning"
REFS_DIR = SKILL_DIR / "references"

EXPECTED_REFS = (
    "cognitive-science-playbook.md",
    "fde-ai-interview-pack.md",
    "stem-networking-eli5-pack.md",
    "interactive-html-studios.md",
    "scheduling-and-automation.md",
)


def test_all_five_reference_packs_exist_and_are_non_empty():
    for filename in EXPECTED_REFS:
        path = REFS_DIR / filename
        assert path.exists(), f"Missing reference pack: {filename}"
        assert len(path.read_text(encoding="utf-8").strip()) >= 300, f"Reference pack too thin: {filename}"


def test_long_reference_packs_have_contents_toc():
    for filename in EXPECTED_REFS:
        path = REFS_DIR / filename
        lines = path.read_text(encoding="utf-8").splitlines()
        if len(lines) > 100:
            head = "\n".join(lines[:25])
            assert "## Contents" in head, f"{filename} exceeds 100 lines ({len(lines)}) without '## Contents' TOC"


def test_references_are_strictly_one_level_deep():
    md_link_re = re.compile(r"\]\(([^)]+\.md(?:#[^)]*)?)\)")
    for filename in EXPECTED_REFS:
        text = (REFS_DIR / filename).read_text(encoding="utf-8")
        for match in md_link_re.finditer(text):
            target = match.group(1)
            if target.startswith(("http://", "https://")):
                continue
            assert False, f"Nested markdown reference '{target}' inside {filename} violates 1-level depth"


def test_zero_personal_identifiers_in_public_repo():
    forbidden = re.compile(
        r"(/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/|C:\\Users\\[A-Za-z0-9._-]+\\)",
        re.IGNORECASE,
    )
    for path in REPO_ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts or ".pytest_cache" in path.parts:
            continue
        if path.name == "test_skill_structure.py":
            continue
        content = path.read_text(encoding="utf-8", errors="ignore")
        assert not forbidden.search(content), f"Personal home path leaked into public repo file: {path}"


def test_scheduling_pack_pins_short_schedules_cron_tz_and_weak_spots_backup():
    sched_text = (REFS_DIR / "scheduling-and-automation.md").read_text(encoding="utf-8")
    for required_token in ("5m", "15m", "30m", "60m", "CRON_TZ=", "weak-spots.json", ".bak"):
        assert required_token in sched_text, f"Missing '{required_token}' in scheduling-and-automation.md"


def test_html_studios_pack_pins_safe_textcontent_and_confidence_lock():
    html_spec = (REFS_DIR / "interactive-html-studios.md").read_text(encoding="utf-8")
    for required_token in ("textContent", "Guessing", "Unsure", "Solid", "Copy Weak-Spots Summary"):
        assert required_token in html_spec, f"Missing '{required_token}' in interactive-html-studios.md"


def test_skill_md_frontmatter_word_budget_and_one_level_links():
    skill_md = SKILL_DIR / "SKILL.md"
    assert skill_md.exists(), "Missing skills/active-learning/SKILL.md"
    raw = skill_md.read_text(encoding="utf-8")
    assert raw.startswith("---\n"), "SKILL.md must open with YAML frontmatter"
    parts = raw.split("---\n", 2)
    assert len(parts) == 3, "Malformed YAML frontmatter in SKILL.md"
    frontmatter, body = parts[1], parts[2]
    assert len(frontmatter) <= 1024, f"Frontmatter exceeds 1024 chars ({len(frontmatter)})"
    assert "name: active-learning" in frontmatter

    desc_match = re.search(r"description:\s*>?-?\s*\n?([\s\S]+)$", frontmatter.strip())
    assert desc_match, "Missing description in SKILL.md frontmatter"
    desc = " ".join(desc_match.group(1).split())
    assert desc.startswith("Use when"), f"Description must start with 'Use when...': {desc!r}"
    assert len(desc) <= 500, f"Description exceeds 500 chars ({len(desc)})"

    body_words = body.split()
    assert len(body_words) < 350, f"SKILL.md body exceeds 350-word budget ({len(body_words)} words)"

    for ref_name in EXPECTED_REFS:
        assert f"references/{ref_name}" in body, f"SKILL.md must link directly to references/{ref_name}"
    assert "scripts/fetch_youtube_transcript.py" in body, "SKILL.md must link to fetch_youtube_transcript.py"
    assert "examples/sample-hook-quiz-studio.html" in body, "SKILL.md must link to sample-hook-quiz-studio.html"


def test_skill_md_pins_bak_recovery_portable_uv_and_coding_exclusion():
    raw = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    assert ".bak" in raw, "SKILL.md must state .bak preservation rule for malformed weak-spots.json"
    assert "--no-managed-python" in raw, "SKILL.md must use portable --no-managed-python instead of hardcoded 3.13"
    assert "writing, editing, reviewing, or debugging code" in raw, "Negative trigger must exclude greenfield/review code tasks"
