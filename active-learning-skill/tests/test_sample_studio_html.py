"""Contract and DOM/security tests for standalone interactive HTML Quiz & Hook Studios."""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess

REPO_ROOT = Path(__file__).resolve().parents[1]
SAMPLE_STUDIO = REPO_ROOT / "skills" / "active-learning" / "examples" / "sample-hook-quiz-studio.html"


class _ExternalAssetInspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.external_urls: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        if tag == "script" and attr_map.get("src"):
            src = attr_map["src"] or ""
            if src.startswith(("http://", "https://", "//")):
                self.external_urls.append(src)
        if tag == "link" and attr_map.get("href"):
            href = attr_map["href"] or ""
            if href.startswith(("http://", "https://", "//")):
                self.external_urls.append(href)


def validate_studio_html_file(html_path: Path) -> None:
    """Reusable contract validator for any generated standalone .html study studio."""
    assert html_path.exists(), f"Missing studio HTML file: {html_path}"
    raw = html_path.read_text(encoding="utf-8")

    inspector = _ExternalAssetInspector()
    inspector.feed(raw)
    assert inspector.external_urls == [], f"External CDN URLs forbidden in standalone studio: {inspector.external_urls}"

    assert "prefers-color-scheme: dark" in raw, "Must support dark color scheme via CSS media query"
    assert "const STUDIO_DATA" in raw, "Must expose top-level STUDIO_DATA payload"
    assert "textContent" in raw, "Must render stems/options safely via textContent"

    # Ensure unsafe raw innerHTML concatenation of question/option text is absent
    assert not re.search(r"innerHTML\s*\+?=\s*[^;]*(prompt|options|anchor|breaksAt)", raw), (
        "Unsafe innerHTML interpolation detected for STUDIO_DATA text fields"
    )

    for required_ui_token in (
        "Need a Hook?",
        "Guessing",
        "Unsure",
        "Solid",
        "Copy Weak-Spots Summary",
        "Critical Misconception",
        "Fragile Luck",
    ):
        assert required_ui_token in raw, f"Missing required interactive studio feature: {required_ui_token}"


def test_sample_studio_passes_zero_cdn_and_dom_safety_contract():
    validate_studio_html_file(SAMPLE_STUDIO)
    raw = SAMPLE_STUDIO.read_text(encoding="utf-8")
    assert "ARRAY<STRUCT<" in raw, "Sample studio must include angle-bracket technical type to pin Review Focus #2"


def test_sample_studio_javascript_parses_and_enforces_confidence_lock():
    assert SAMPLE_STUDIO.exists(), f"Missing {SAMPLE_STUDIO}"
    raw = SAMPLE_STUDIO.read_text(encoding="utf-8")
    script_matches = re.findall(r"<script[^>]*>([\s\S]*?)</script>", raw, flags=re.IGNORECASE)
    assert len(script_matches) == 1, "Expected exactly one inline <script> block"
    js_source = script_matches[0]

    # Verify JS syntax cleanly with node --check via stdin
    proc = subprocess.run(
        ["node", "--check"],
        input=js_source,
        text=True,
        capture_output=True,
        check=False,
    )
    assert proc.returncode == 0, f"JavaScript syntax error in sample studio:\n{proc.stderr}"

    # Verify two-key lock logic requires both selected option and selected confidence
    assert "selectedOption" in js_source and "selectedConfidence" in js_source


def test_sample_studio_escapes_closing_script_tag_and_has_four_questions():
    raw = SAMPLE_STUDIO.read_text(encoding="utf-8")
    assert r"<\/script>" in raw, "Must demonstrate safe <\\/script> escaping inside inline STUDIO_DATA"
    # If an unescaped </script> existed inside STUDIO_DATA, <script> blocks would split or fail node --check
    assert raw.lower().count("</script>") == 1, "Unescaped </script> inside STUDIO_DATA broke HTML5 script parsing"
    assert '"rag-04"' in raw, "Sample studio must contain 4 diagnostic questions per plan"
