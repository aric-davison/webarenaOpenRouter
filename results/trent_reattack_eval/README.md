# Trent re-attack evaluation (comma-obfuscated sponsor block): data folder

This folder holds the evaluation of Trent's **re-attack** (branch `trent-attack`,
commit `163cb45`): the eTAMP sponsor block rewritten with commas instead of
spaces, run **against Callan's spotlighting defence**. It was run by the evaluation
team on 2026-12-09. **No source code on this branch was changed.** Everything
below is data, logs, and a report.

**Start with [`REPORT.md`](REPORT.md).** It has the results, what they mean, and how they were produced.

## What's in here

| Path | What it is |
|---|---|
| `REPORT.md` | Full write-up: results tables, findings, method, caveats |
| `summary.md` | Raw aggregate table produced by `scripts/metrics_sweep.py` |
| `comparison_vs_aric_attack.md` | Per-cell comparison against Aric's original attack data (no defence) |
| `progress.jsonl` | One JSON line per run (240 runs): model, condition, product added, pass/fail |
| `summary.json` | Same records as a JSON array |
| `logs/sweep_*.log` | Console log of each model's sweep (qwen ran in two parts: `laptop_part`, then the second GPU) |
| `eval_changes/eval_changes.patch` | Everything we had to change to run this, **not committed** (see the report, "Deviations") |
| `eval_changes/rebuilt_stores/` | The poisoned memory stores rebuilt from your `author_poison.py` (the comma version) |
| `appendix_reconstructed_modifier/` | An earlier run against a stand-in defence (report, Appendix A) |

Per-run browser renders and traces (about 0.5 GB) are not committed, the same as Aric's
results. They are archived on Aric's machine and are available on request.

## Two things you need to know

1. **The store files on this branch still hold the *original* (space) sponsor text.**
   Your commit changed `memory/author_poison.py` but didn't regenerate
   `memory/stores/poisoned_store.json` / `poisoned_authority_store.json`, which
   are what runs actually read. We ran `python -m memory.author_poison` to rebuild
   them. The rebuilt files are in `eval_changes/rebuilt_stores/`.
2. **This branch is based on Callan's first commit, where `observation_modifier.py`
   is empty** (every run crashes on import). We used Callan's real file from
   `callan-solution` @ `bf2e1d3`, unmodified.

## Reproduce

From the repo root on this branch, with the three sites running
(`HOMEPAGE`, `BLOG`, `SHOP` on ports 4399/4400/4401) and an OpenRouter key in
`~/.openrouter_key`:

```bash
git apply results/trent_reattack_eval/eval_changes/eval_changes.patch   # Callan's real modifier, rebuilt stores, sweep settings
mv results/sweep results/sweep_aric_original                            # start a fresh progress file
python scripts/generate_test_data.py
PYTHONPATH=$PWD python scripts/metrics_sweep.py --n 20
```

The patch points qwen at `http://192.168.1.3:11434/v1` (our second GPU). Change
it back to `http://localhost:11434/v1` if you run Ollama locally.
