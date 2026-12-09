<div align="center">

<a href="https://github.com/RitOnchain/awesome-claude-trading">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img alt="Awesome Claude Trading: learn quant trading from zero, with Claude as your tutor, coder and risk manager" src="assets/banner-light.png" width="100%">
  </picture>
</a>

<br/>

[![Awesome](https://awesome.re/badge-flat2.svg)](https://github.com/RitOnchain/awesome-claude-trading)
[![Stars](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&logo=github&color=D97757)](https://github.com/RitOnchain/awesome-claude-trading/stargazers)
[![Strategies](https://img.shields.io/badge/strategies-44-4285F4?style=flat-square)](strategies/README.md)
[![Backtests](https://img.shields.io/badge/runnable_backtests-13-4285F4?style=flat-square&logo=python&logoColor=white)](code/README.md)
[![Gemini](https://img.shields.io/badge/Gemini_+_Antigravity-ready-4285F4?style=flat-square&logo=googlegemini&logoColor=white)](gemini/README.md)
[![License](https://img.shields.io/badge/license-MIT_%2B_CC_BY_4.0-1F1E1D?style=flat-square)](LICENSE)

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)
[![Learn the maths](https://img.shields.io/badge/Learn_the_maths-hft.md-1f7a5a?style=for-the-badge)](https://hft.md)
[![Claude Code tools](https://img.shields.io/badge/Claude_Code_tools-quants.md-2b4c7e?style=for-the-badge)](https://quants.md)

**[🗺️ Learning map](learning-map/README.md)** &nbsp;·&nbsp;
**[📈 Strategies](strategies/README.md)** &nbsp;·&nbsp;
**[🧪 Code](code/README.md)** &nbsp;·&nbsp;
**[🤖 Gemini](gemini/README.md)** &nbsp;·&nbsp;
**[🧯 Backtesting](backtesting/README.md)** &nbsp;·&nbsp;
**[🪙 On-chain](onchain/README.md)** &nbsp;·&nbsp;
**[🎯 Interviews](interview-prep/README.md)**

<sub>⭐ If this helps you, star the repo so others can find it, and follow <a href="https://x.com/RitOnchain">@RitOnchain</a> for a new free resource almost every day.</sub>

</div>

---

## ⚡ What is this?

A free, open-source **course + toolkit** that takes you from "what is a Sharpe ratio?" to designing, testing, and safely running systematic trading strategies with **Gemini**, **Gemini CLI**, and **Antigravity**. Ported from [RitOnchain/awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) (MIT / CC BY 4.0) with Gemini-native multimodal research, Google Search grounding, and structured Python tooling.

- **A learning map** with 7 stages, a 30-day plan, and checkpoints
- **44 strategies** from published research rewritten in plain English: idea -> why -> rules -> how it fails -> original paper
- **13 runnable Python backtests** (`code/qtlib.py`) with no look-ahead, real costs, and hold-out splits (plus `--synthetic` offline mode)
- **Gemini & Antigravity for trading**: `AGENTS.md`, `GEMINI.md`, `.agents/workflows/`, `.gemini/commands/`, multimodal 10-K/earnings/chart research, Google Search grounding, MCP servers, and guardrails
- **Gemini research CLI**: `code/gemini_research.py` using the `google-genai` Interactions API for structured hostile critiques, multimodal filing analysis, and grounded catalyst briefs

> [!TIP]
> Every **Ask Claude** button opens [claude.ai](https://claude.ai) with a ready-made prompt. Read it, tweak it, press enter. Every **Open in Claude Code** button opens this repo in Claude Code with the task prefilled.

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20just%20found%20the%20GitHub%20repo%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-claude-trading%20.%20Read%20its%20README%20and%20learning%20map%2C%20then%20ask%20me%204%20quick%20questions%20%28my%20maths%20level%2C%20coding%20level%2C%20markets%20I%20care%20about%2C%20hours%20per%20week%29%20one%20at%20a%20time.%20Based%20on%20my%20answers%2C%20build%20me%20a%20personalised%20week-by-week%20learning%20plan%20that%20links%20to%20the%20exact%20pages%20of%20the%20repo%20and%20to%20hft.md%20lessons.)

---

## 🧭 Start here: pick your path

| I am… | Start with | Then |
|---|---|---|
| 🌱 **Total beginner** | [Learning map → Stage 0](learning-map/README.md#stage-0--orientation-day-1) | [30-day plan](learning-map/30-day-plan.md) |
| 🧑‍💻 **A coder new to markets** | [Foundations](foundations/README.md) | [Run your first backtest](code/README.md) |
| 📊 **A trader new to quant** | [Strategy library](strategies/README.md) | [Backtesting pitfalls](backtesting/pitfalls.md) |
| 🤖 **Here for Gemini + trading** | [Gemini for trading](gemini/README.md) | [Gemini & Antigravity setup](gemini/getting-started.md) |
| 🎯 **Preparing for quant interviews** | [Interview prep](interview-prep/README.md) | [hft.md question bank](https://hft.md/questions/) |
| 🪙 **Crypto / on-chain native** | [On-chain quant](onchain/README.md) | [Crypto strategies](strategies/crypto/README.md) |

[![Open in Claude Code](https://img.shields.io/badge/Open_in_Claude_Code-→-191919?style=for-the-badge&logo=claude&logoColor=D97757)](https://claude.ai/code/new?q=Read%20README.md%20and%20learning-map%2FREADME.md.%20Then%20run%20python%20code%2Fstrategies%2Ftime_series_momentum.py%20--synthetic%20and%20walk%20me%20through%20what%20the%20code%20does%20line%20by%20line%2C%20as%20my%20personal%20quant%20tutor.%20Keep%20explanations%20short%20and%20ask%20me%20a%20question%20after%20each%20step.&repo=RitOnchain%2Fawesome-claude-trading)

<sub>☝️ Opens this whole repo in Claude Code with a tutor prompt. Claude can read every page and run every script.</sub>

---

## 🗺️ The map

```mermaid
flowchart LR
    A[0 · Orientation] --> B[1 · Maths<br/>probability & stats]
    B --> C[2 · Markets<br/>& data]
    C --> D[3 · Strategies<br/>44 ideas]
    D --> E[4 · Backtesting<br/>without lying]
    E --> F[5 · Risk &<br/>position sizing]
    F --> G[6 · Gemini & Antigravity<br/>research desk]
    G --> H[7 · Paper → live<br/>with guardrails]
    B -.-> I[🎯 Interview prep]
    D -.-> J[🪙 On-chain quant]
```

Full details, checkpoints and links: **[🗺️ learning-map/README.md](learning-map/README.md)**

---

## 📚 Everything in this repo

### 🗺️ Learn
- [Learning map](learning-map/README.md): 7 stages, what to learn, where, and how to know you're done
- [30-day plan](learning-map/30-day-plan.md): one focused hour a day
- [Foundations](foundations/README.md): [probability](foundations/probability.md) · [statistics](foundations/statistics.md) · [time series](foundations/time-series.md) · [machine learning](foundations/machine-learning.md) · [options maths](foundations/options-math.md)
- [Glossary](glossary.md): 90+ terms in plain English, each linked to its formula on hft.md

### 📈 Strategies ([full library](strategies/README.md))
| | | |
|---|---|---|
| [📊 Equities](strategies/equities/README.md) (20) | [🌍 Multi-asset](strategies/multi-asset/README.md) (7) | [🛢️ Commodities](strategies/commodities/README.md) (3) |
| [💱 Currencies](strategies/currencies/README.md) (4) | [🎢 Options & volatility](strategies/options-volatility/README.md) (3) | [🪙 Crypto](strategies/crypto/README.md) (3) |
| [⚡ Microstructure & HFT](strategies/market-microstructure/README.md) (4) | [🧪 Runnable code](code/README.md) (13) | |

### 🧯 Don't fool yourself
- [Backtesting](backtesting/README.md): [the 12 pitfalls](backtesting/pitfalls.md) · [metrics that matter](backtesting/metrics.md) · [pre-flight checklist](backtesting/checklist.md)
- [Risk](risk/README.md): [position sizing](risk/position-sizing.md) · [Kelly criterion](risk/kelly.md) · [drawdowns & crashes](risk/drawdowns-and-crashes.md)

### 🤖 Gemini & Antigravity for trading
- [Overview](gemini/README.md) · [Getting started](gemini/getting-started.md) · [Multimodal research (10-K PDFs, audio, charts)](gemini/multimodal-research.md) · [Google Search grounding & Deep Research](gemini/grounding-and-deep-research.md)
- [100 copy-paste prompts](gemini/prompts.md) · [Research workflows](gemini/workflows.md) · [MCP servers, skills & agents](gemini/mcp-skills-agents.md) · [Safety guardrails](gemini/guardrails.md)
- Templates: [AGENTS.md](gemini/templates/AGENTS.md) · [GEMINI.md](gemini/templates/GEMINI.md) · CLI helper: [`code/gemini_research.py`](code/gemini_research.py)
- Built-in slash commands in Antigravity (`.agents/workflows/`) and Gemini CLI (`.gemini/commands/`): `/learn` `/explain` `/backtest` `/quiz` `/critique`

### 🪙 On-chain & crypto
- [On-chain quant overview](onchain/README.md) · [DeFi & AMMs](onchain/defi-and-amms.md) · [On-chain data](onchain/onchain-data.md) · [Prediction markets](onchain/prediction-markets.md)

### 🧰 Tools & resources
- [Open-source libraries](tools/README.md) · [Data sources](tools/data-sources.md) · [Brokers & APIs](tools/brokers-and-apis.md) · [Free alternatives to paid terminals](tools/free-alternatives.md)
- [Books](learn/books.md) · [Courses & videos](learn/courses-and-videos.md) · [Blogs, newsletters & podcasts](learn/blogs-and-podcasts.md)
- [🎯 Quant interview prep](interview-prep/README.md)

---

## 🌐 The companion sites

| | What it is | Best pages |
|---|---|---|
| **[hft.md](https://hft.md)** | Quant finance in interactive 3D: probability → HFT, 21 lessons, 94 formulas, interview bank | [Course](https://hft.md/learn/) · [Formulas](https://hft.md/formulas/) · [Questions](https://hft.md/questions/) · [Quant shelf (216 books)](https://hft.md/quant-books/) · [Quant Tube](https://hft.md/quant-tube/) · [1,569 AI trading prompts](https://hft.md/prompts/) |
| **[quants.md](https://quants.md)** | The library of Claude Code components for traders: MCP servers, skills, agents, hooks, commands, each tagged by whether it can touch real money | [MCP servers](https://quants.md/mcps/) · [Skills](https://quants.md/skills/) · [Agents](https://quants.md/agents/) · [Hooks](https://quants.md/hooks/) · [Starter stacks](https://quants.md/collections/) · [Brokers](https://quants.md/brokers/) |
| **[The Claude Quant Playbook](https://hft.md/claude-quant/)** | Ebook + code: build, test and run trading systems with Claude. 118 pages, a tested Python project, 150 prompts, 3 Claude Skills, a trade journal | [Get it](https://hft.md/claude-quant/) |

> [!TIP]
> **Enjoying this?** I post a new free quant / Claude trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

---

## 🙌 Contribute

Found a great paper, tool or mistake? See [CONTRIBUTING.md](CONTRIBUTING.md). PRs that add a strategy page, fix a fact or add a runnable example are very welcome.

## ⭐ Support

If this helped you, **star the repo** (it helps others find it) and **[follow @RitOnchain on 𝕏](https://x.com/intent/follow?screen_name=RitOnchain)** for a new free resource almost every day.

## ⚖️ License & disclaimer

Code: MIT. Written content: CC BY 4.0. Share it, remix it, just credit **@RitOnchain** with a link back. See [LICENSE](LICENSE) and [DISCLAIMER.md](DISCLAIMER.md). **Nothing here is financial advice.** Trading involves risk of loss; paper-trade first.

<sub>Unofficial community port of <a href="https://github.com/RitOnchain/awesome-claude-trading">RitOnchain/awesome-claude-trading</a> for Gemini and Antigravity. Not affiliated with or endorsed by Google or Anthropic.</sub>

---

<div align="center">

**[🗺️ Learning map](learning-map/README.md)** · **[🏠 Home](README.md)** · **[📈 Strategies](strategies/README.md)** · **[🤖 Gemini for trading](gemini/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
