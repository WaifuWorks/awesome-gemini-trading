<sub>[Gemini for trading](README.md)</sub>

# Getting started with Gemini for trading

## Antigravity vs Gemini CLI vs Python SDK

| | **Google AI Studio** (web) | **Antigravity / Gemini CLI** (agentic) | **`google-genai` SDK** (Python) |
|---|---|---|---|
| Best for | Quick PDF/chart exploration, prompt prototyping | Building, running, and auditing backtest repos | Automated scanners, daily briefs, research pipelines |
| Reads your files | Drag-and-drop uploads (PDF, MP4, MP3, PNG) | Your entire repository | Programmatic via File API (up to 2GB free / 20GB paid) |
| Connects to tools | Google Search grounding | MCP servers, skills, workflows, slash commands | Function calling, Search grounding, structured JSON |
| In this repo | Copy prompts from [prompts.md](prompts.md) | `/learn`, `/explain`, `/backtest`, `/quiz`, `/critique` | `code/gemini_research.py` |

## Step 1: Get your Gemini API key (1 minute)

1. Open [Google AI Studio API Keys](https://aistudio.google.com/apikey) and sign in.
2. Click **Create API key** and copy your `AIza...` key.
3. Set it in your environment (never commit it to git):
   ```bash
   export GEMINI_API_KEY="your_key_here"
   ```
   On Windows PowerShell:
   ```powershell
   $env:GEMINI_API_KEY = "your_key_here"
   ```

## Step 2: Clone and install dependencies

```bash
git clone <your-repo-url>/awesome-gemini-trading
cd awesome-gemini-trading
pip install -r code/requirements.txt
```

Test an offline strategy backtest right away (no API key or internet required):
```bash
python code/strategies/time_series_momentum.py --synthetic
```

## Step 3: Open in Antigravity or Gemini CLI

- **Antigravity:** Open this folder as a workspace. `AGENTS.md` and `.agents/workflows/` load automatically. Run `/learn` or `/backtest`.
- **Gemini CLI:** Run `gemini` inside this folder. `GEMINI.md` and `.gemini/commands/` load automatically.
- **Python SDK:** Run a structured hostile critique on any strategy script:
  ```bash
  python code/gemini_research.py critique code/strategies/time_series_momentum.py
  ```

## Step 4: Start your own research repo

1. Create a fresh project folder outside this repo.
2. Copy [templates/AGENTS.md](templates/AGENTS.md) (for Antigravity) or [templates/GEMINI.md](templates/GEMINI.md) (for Gemini CLI).
3. Copy `code/qtlib.py` and `code/gemini_research.py` as your baseline engine.
4. Set up [guardrails.md](guardrails.md) **before** connecting any brokerage MCP server.

---

<sub>Ported from <a href="https://github.com/RitOnchain/awesome-claude-trading">awesome-claude-trading</a> by <a href="https://x.com/RitOnchain">@RitOnchain</a> (MIT / CC BY 4.0) · educational only, not financial advice</sub>
