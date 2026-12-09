"""Integrity and unit tests for awesome-gemini-trading."""

from __future__ import annotations

from pathlib import Path
import re
import sys
import tomllib
from types import SimpleNamespace

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "code"))

MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def test_gemini_and_antigravity_harness_files_exist() -> None:
    assert (REPO_ROOT / "AGENTS.md").exists()
    assert (REPO_ROOT / "GEMINI.md").exists()
    assert not (REPO_ROOT / "CLAUDE.md").exists()
    assert not (REPO_ROOT / ".claude").exists()
    assert not (REPO_ROOT / "claude").exists()

    expected_cmds = ["backtest", "critique", "explain", "learn", "quiz"]
    for name in expected_cmds:
        wf = REPO_ROOT / ".agents" / "workflows" / f"{name}.md"
        assert wf.exists(), f"Missing Antigravity workflow: {wf}"
        assert "description:" in wf.read_text(encoding="utf-8")

        toml_cmd = REPO_ROOT / ".gemini" / "commands" / f"{name}.toml"
        assert toml_cmd.exists(), f"Missing Gemini CLI command: {toml_cmd}"
        parsed = tomllib.loads(toml_cmd.read_text(encoding="utf-8"))
        assert "description" in parsed and "prompt" in parsed


def test_gemini_native_guides_exist() -> None:
    gemini_dir = REPO_ROOT / "gemini"
    for filename in [
        "README.md",
        "getting-started.md",
        "guardrails.md",
        "mcp-skills-agents.md",
        "prompts.md",
        "workflows.md",
        "multimodal-research.md",
        "grounding-and-deep-research.md",
        "templates/AGENTS.md",
        "templates/GEMINI.md",
    ]:
        assert (gemini_dir / filename).exists(), f"Missing gemini/{filename}"


def test_zero_broken_internal_markdown_links() -> None:
    broken: list[str] = []
    for md_file in REPO_ROOT.rglob("*.md"):
        if ".git" in md_file.parts:
            continue
        text = md_file.read_text(encoding="utf-8", errors="ignore")
        for match in MD_LINK_RE.finditer(text):
            target = match.group(1).strip()
            if (
                not target
                or target.startswith(("http://", "https://", "mailto:", "#"))
                or target.startswith("<")
            ):
                continue
            # Strip anchor and optional title
            clean_target = target.split("#", 1)[0].split(" ", 1)[0]
            if not clean_target:
                continue
            resolved = (md_file.parent / clean_target).resolve()
            if not resolved.exists():
                broken.append(f"{md_file.relative_to(REPO_ROOT)} -> {target}")

    assert not broken, f"Found {len(broken)} broken internal links:\n" + "\n".join(broken[:25])


def test_zero_claude_ai_links_or_buttons() -> None:
    offenders: list[str] = []
    for md_file in REPO_ROOT.rglob("*.md"):
        if ".git" in md_file.parts:
            continue
        text = md_file.read_text(encoding="utf-8", errors="ignore")
        for lineno, line in enumerate(text.splitlines(), start=1):
            if any(
                needle in line
                for needle in (
                    "claude.ai",
                    "Ask Claude",
                    "Ask_Claude",
                    "Open in Claude Code",
                    "Open_in_Claude_Code",
                )
            ):
                offenders.append(f"{md_file.relative_to(REPO_ROOT)}:{lineno}")

    assert not offenders, (
        f"Found {len(offenders)} legacy Claude links/buttons:\n" + "\n".join(offenders[:25])
    )


def test_gemini_research_module_structured_critique(tmp_path: Path) -> None:
    import gemini_research

    sample_spec = tmp_path / "spec.md"
    sample_spec.write_text("# Momentum Spec\nBuy 12-1 momentum monthly, 10bps cost.", encoding="utf-8")

    fake_payload = """
    {
      "verdict": "fix",
      "lookahead_risk": "low",
      "overfitting_risk": "medium",
      "top_issues": ["Missing out-of-sample hold-out split", "No survivorship bias note"],
      "next_tests": ["Run --synthetic sanity check", "Add 2x cost stress test", "Walk-forward 2018-2025"]
    }
    """

    class _FakeInteractions:
        def __init__(self) -> None:
            self.calls: list[dict] = []

        def create(self, **kwargs):
            self.calls.append(kwargs)
            return SimpleNamespace(output_text=fake_payload)

    fake_client = SimpleNamespace(interactions=_FakeInteractions())
    report = gemini_research.critique_strategy_file(
        sample_spec,
        model="gemini-4-hydrogen",
        client=fake_client,
    )
    assert report.verdict == "fix"
    assert len(report.top_issues) == 2
    assert len(report.next_tests) == 3
    assert fake_client.interactions.calls[0]["model"] == "gemini-4-hydrogen"
