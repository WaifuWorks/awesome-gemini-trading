<sub>[Backtesting](README.md)</sub>

# ✅ Backtest pre-flight checklist

Copy this into your project and tick it honestly before you believe a result.

### Hypothesis
- [ ] I wrote the idea and its economic reason **before** running any test
- [ ] I can name who is on the other side of the trade and why they accept losing
- [ ] Parameters are round/default numbers, or chosen on training data only

### Data
- [ ] Prices are adjusted for splits and dividends
- [ ] Universe is point-in-time (includes delisted/dead assets) or the bias is noted
- [ ] Fundamentals/events are used from their **publication** date
- [ ] I plotted the raw data and checked for bad ticks and gaps
- [ ] Timestamps of all assets are aligned (time zones, market closes)

### Simulation
- [ ] Signals use only past data (rolling/expanding windows)
- [ ] Trades execute on the **next** bar after the signal
- [ ] Every trade pays commission + spread + slippage
- [ ] Shorts pay borrow; leverage/perps pay funding
- [ ] Position sizes are realistic vs daily volume
- [ ] Limit orders fill only when price trades through

### Evaluation
- [ ] I report net **and** gross results
- [ ] I have an untouched hold-out and looked at it once
- [ ] t-stat ≥ 2 (≥ 3 if I tried many variants), and I counted the variants
- [ ] Results hold across sub-periods and neighbouring parameters (a plateau, not a spike)
- [ ] I checked beta/factor exposure, so the “alpha” isn't just market exposure
- [ ] Max drawdown and time under water are ones I'd actually sit through
- [ ] Doubling costs doesn't kill the edge
- [ ] The strategy does **not** look great on random data (`--synthetic`)

### Before paper trading
- [ ] Written kill-switch rules (max drawdown, max daily loss, what proves me wrong)
- [ ] Position-sizing rule decided ([sizing guide](../risk/position-sizing.md))
- [ ] Guardrails installed if Claude can reach a broker ([guardrails](../gemini/guardrails.md))

[![Run in Antigravity](https://img.shields.io/badge/Run_in_Antigravity-→-191919?style=for-the-badge&logo=googlegemini&logoColor=4285F4)](../gemini/getting-started.md)

```bash
agy "Read backtesting/checklist.md. Then audit code/strategies/momentum_cross_sectional.py against every item in the checklist, mark each as pass / fail / not applicable with a one-line reason, and propose concrete code changes for every fail."
```

> [!TIP]
> **Enjoying this?** I post a new free quant / Claude trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 Gemini for trading](../gemini/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · Claude Code trading tools at <a href="https://quants.md">quants.md</a> · educational only, not financial advice</sub>

</div>
