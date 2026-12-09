"""Gemini Interactions API quant research helper (structured critique, multimodal, grounding)."""

from __future__ import annotations

import argparse
import mimetypes
import os
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, Field


class CritiqueReport(BaseModel):
    verdict: Literal["pass", "fix", "reject"] = Field(
        description="Overall verdict from a skeptical quant PM."
    )
    lookahead_risk: Literal["low", "medium", "high"]
    overfitting_risk: Literal["low", "medium", "high"]
    top_issues: list[str] = Field(description="Top concrete issues ranked by severity.")
    next_tests: list[str] = Field(description="Next 3 robustness tests to run.")


def _get_client(api_key: str | None = None) -> Any:
    from google import genai

    key = api_key or os.getenv("GEMINI_API_KEY")
    if not key:
        raise ValueError("Set GEMINI_API_KEY in your environment before calling Gemini.")
    return genai.Client(api_key=key)


def critique_strategy_file(
    file_path: Path,
    *,
    model: str = "gemini-4-hydrogen",
    api_key: str | None = None,
    client: Any | None = None,
) -> CritiqueReport:
    """Run a structured hostile quant PM critique on a strategy script or spec."""
    content = file_path.read_text(encoding="utf-8")
    genai_client = client if client is not None else _get_client(api_key)
    prompt = (
        "Act as a skeptical quant portfolio manager reviewing a strategy spec or backtest script.\n"
        "Audit for look-ahead bias, survivorship bias, missing transaction costs, overfitting, "
        "missing hold-out split, and unrealistic turnover.\n\n"
        f"File: {file_path.name}\n\n{content}"
    )
    interaction = genai_client.interactions.create(
        model=model,
        input=prompt,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": CritiqueReport.model_json_schema(),
        },
    )
    return CritiqueReport.model_validate_json(interaction.output_text)


def analyze_multimodal_file(
    file_path: Path,
    prompt: str,
    *,
    model: str = "gemini-4-hydrogen",
    api_key: str | None = None,
    client: Any | None = None,
) -> str:
    """Upload a PDF (10-K/10-Q), audio/video (earnings call), or image (chart) to Gemini."""
    genai_client = client if client is not None else _get_client(api_key)
    mime_type, _ = mimetypes.guess_type(str(file_path))
    mime_type = mime_type or "application/octet-stream"

    if mime_type.startswith("image/"):
        part_type = "image"
    elif mime_type.startswith("audio/"):
        part_type = "audio"
    elif mime_type.startswith("video/"):
        part_type = "video"
    else:
        part_type = "document"

    uploaded = genai_client.files.upload(file=str(file_path), config={"mime_type": mime_type})
    try:
        interaction = genai_client.interactions.create(
            model=model,
            input=[
                {"type": part_type, "uri": uploaded.uri, "mime_type": mime_type},
                {"type": "text", "text": prompt},
            ],
        )
        return interaction.output_text
    finally:
        try:
            genai_client.files.delete(name=uploaded.name)
        except Exception:
            pass


def grounded_research(
    query: str,
    *,
    model: str = "gemini-4-hydrogen",
    api_key: str | None = None,
    client: Any | None = None,
) -> str:
    """Run a Google Search grounded market/catalyst query."""
    genai_client = client if client is not None else _get_client(api_key)
    interaction = genai_client.interactions.create(
        model=model,
        input=query,
        tools=[{"type": "google_search"}],
    )
    return interaction.output_text


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Gemini quant research CLI (structured critique, multimodal analysis, Search grounding)."
    )
    parser.add_argument("--model", default=os.getenv("GEMINI_MODEL", "gemini-4-hydrogen"))
    sub = parser.add_subparsers(dest="command", required=True)

    p_crit = sub.add_parser("critique", help="Structured hostile quant review of a script or spec.")
    p_crit.add_argument("file", type=Path)

    p_ana = sub.add_parser("analyze", help="Analyze a 10-K PDF, earnings audio/video, or chart image.")
    p_ana.add_argument("file", type=Path)
    p_ana.add_argument("--prompt", required=True)

    p_gnd = sub.add_parser("research", help="Run a Google Search grounded macro/catalyst query.")
    p_gnd.add_argument("query")

    args = parser.parse_args()
    if args.command == "critique":
        report = critique_strategy_file(args.file, model=args.model)
        print(report.model_dump_json(indent=2))
    elif args.command == "analyze":
        print(analyze_multimodal_file(args.file, args.prompt, model=args.model))
    elif args.command == "research":
        print(grounded_research(args.query, model=args.model))


if __name__ == "__main__":
    main()
