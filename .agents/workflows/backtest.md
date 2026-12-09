---
description: Turn a trading idea into a written spec and an honest backtest using code/qtlib.py
---

# /backtest

1. Read `backtesting/checklist.md` and `code/qtlib.py`.
2. Turn the idea into a one-page spec by asking the user, one question at a time, only what cannot be answered sensibly: universe, signal formula, entry/exit, sizing, rebalance frequency, costs, benchmark, and rejection threshold. Save the spec to `research/<short-name>-spec.md`.
3. Implement it as `code/strategies/<short_name>.py` following `code/qtlib.py` conventions (`base_args`, `load_prices`, `backtest`, `report`, `--synthetic`).
4. Run it with `--synthetic` first (it should NOT look great on random data; if it does, find and fix the bug), then with real data if available.
5. Show the full results table and interpret net vs gross, hold-out vs full sample, t-stat, drawdown, and turnover.
6. Walk through `backtesting/checklist.md`, flag anything that fails, and propose the next 3 robustness tests.

Never use future data. Execute on the next bar (`lag=1`). Always include costs.
