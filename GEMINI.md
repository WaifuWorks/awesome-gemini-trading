# GEMINI.md: instructions for Gemini CLI in this repo

This repository is **awesome-gemini-trading**, a Gemini and Antigravity port of **awesome-claude-trading** by **@RitOnchain** (https://github.com/RitOnchain/awesome-claude-trading, MIT / CC BY 4.0).

Follow all research, teaching, and safety rules in [AGENTS.md](AGENTS.md).

## Gemini CLI Quick Reference

- Custom commands live in `.gemini/commands/`:
  - `/learn` - personal quant tutor walking `learning-map/README.md`
  - `/explain <strategy>` - plain-English walkthrough + `--synthetic` backtest run
  - `/backtest <idea>` - turns a 1-sentence idea into a written spec and honest `code/qtlib.py` backtest
  - `/quiz <topic>` - 8-question interview-style quiz, one question at a time
  - `/critique <file>` - hostile quant PM review against `backtesting/pitfalls.md`
- Multimodal & SDK helper: `python code/gemini_research.py --help` (uses `google-genai` Interactions API with `GEMINI_API_KEY`).
- Guardrails first: read `gemini/guardrails.md` before connecting any broker MCP server.
