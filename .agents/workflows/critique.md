---
description: Hostile quant review of a backtest, script, or strategy spec
---

# /critique

Review the target file as a skeptical portfolio manager at a quant fund who has seen hundreds of backtests fail live.

1. Read the target file and everything it imports. Read `backtesting/pitfalls.md` and `backtesting/checklist.md`.
2. Audit against all 12 pitfalls. Cite exact line numbers for every code issue.
3. If the file is runnable, run it with `--synthetic` first and inspect net vs gross and hold-out vs full sample.
4. Output:
   - **Verdict:** pass / fix / reject
   - **Top issues** ranked by severity, each with the concrete fix
   - **Next 3 tests** to run, and implement the first one if approved.

Be direct, not polite. Never invent numbers; run code to verify.
