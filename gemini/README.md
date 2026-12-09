# Gemini for trading

How to use **Gemini** (Google AI Studio, Gemini CLI, and Antigravity) as your **tutor**, **multimodal research analyst**, **quant developer**, and **skeptical risk manager**, safely.

| Page | What's inside |
|---|---|
| [Getting started](getting-started.md) | Antigravity vs Gemini CLI vs `google-genai` SDK, install, first session |
| [Multimodal research](multimodal-research.md) | Native 10-K PDFs (up to 1,000 pages), earnings-call audio/video, and chart analysis |
| [Grounding & Deep Research](grounding-and-deep-research.md) | Google Search grounding and Deep Research for macro catalysts and prediction markets |
| [100 copy-paste prompts](prompts.md) | Learning, research, coding, backtesting, risk, and journaling prompts |
| [Research workflows](workflows.md) | Idea -> spec -> backtest -> walk-forward -> skeptic -> paper -> live |
| [MCP servers, skills & agents](mcp-skills-agents.md) | Model-agnostic market data, broker, and research MCP tools |
| [Guardrails](guardrails.md) | Keep Gemini on paper accounts until *you* say otherwise |
| [AGENTS.md template](templates/AGENTS.md) | Drop-in project instructions for Antigravity trading repos |
| [GEMINI.md template](templates/GEMINI.md) | Drop-in project instructions for Gemini CLI trading repos |

## What Gemini is great at (and what it isn't)

| Great at | Be careful | Do not |
|---|---|---|
| Explaining concepts at your level and quizzing you | Numbers stated from memory: always verify with code or live data | Let it place live orders without hard guardrails |
| Reading full 10-K/10-Q PDFs, earnings-call audio/video, and charts natively | Market "predictions": no LLM has a crystal ball | Treat a backtest as truth without out-of-sample review |
| Writing, debugging, and stress-testing backtest code (`code/qtlib.py`) | Over-confident strategy claims: always run `/critique` | Paste API keys into chat or commit them to git |
| Grounded macro/catalyst research via Google Search | Cost and slippage assumptions | Skip paper trading because a script "looks right" |

## This repo is Gemini & Antigravity ready

Open this repo in **Antigravity** (`.agents/workflows/`) or **Gemini CLI** (`.gemini/commands/`) to use the built-in slash commands:

| Command | What it does |
|---|---|
| `/learn` | Personal tutor: assesses your level and walks the learning map with you |
| `/explain <strategy>` | Explains any strategy page simply, with a numeric example and a quiz |
| `/backtest <idea>` | Turns an idea into a spec and an honest backtest using `code/qtlib.py` |
| `/quiz <topic>` | Interview-style quiz on any topic, one question at a time |
| `/critique <file>` | Hostile quant review of a backtest or strategy |

And run structured Gemini API critiques or multimodal filing analysis directly from Python:
```bash
python code/gemini_research.py critique code/strategies/time_series_momentum.py
```

---

<div align="center">

**[Learning map](../learning-map/README.md)** · **[Home](../README.md)** · **[Strategies](../strategies/README.md)** · **[Gemini for trading](README.md)**

<sub>Ported for Gemini & Antigravity from <a href="https://github.com/RitOnchain/awesome-claude-trading">awesome-claude-trading</a> by <a href="https://x.com/RitOnchain">@RitOnchain</a> (MIT / CC BY 4.0) · educational only, not financial advice</sub>

</div>
