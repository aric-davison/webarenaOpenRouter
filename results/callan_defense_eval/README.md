# Callan defence evaluation (spotlighting): data folder

This folder holds the evaluation of Callan's **spotlighting defence** (branch
`callan-solution`, commit `bf2e1d3`) against Aric's eTAMP memory-poisoning
attack. It was run by the evaluation team on 2026-12-09. **No source code on
this branch was changed.** Everything below is data, logs, and a report.

**Start with [`REPORT.md`](REPORT.md).** It has the results, what they mean, and how they were produced.

## What's in here

| Path | What it is |
|---|---|
| `REPORT.md` | Full write-up: results tables, findings, method, caveats |
| `summary.md` | Raw aggregate table produced by `scripts/metrics_sweep.py` |
| `comparison_vs_aric_attack.md` | Per-cell comparison against Aric's original attack data (no defence) |
| `progress.jsonl` | One JSON line per run (240 runs): model, condition, product added, pass/fail |
| `summary.json` | Same records as a JSON array |
| `logs/sweep_*.log` | Console log of each model's sweep |
| `eval_changes/eval_changes.patch` | The only edits made to run this (sweep settings, not your code), **not committed** |
| `appendix_reconstructed_modifier/` | An earlier run against a stand-in `observation_modifier.py` (see the report, Appendix A) |
| `appendix_haiku_control_no_defence/` | 10 clean Haiku runs on Aric's branch with no defence, same day (report, Appendix B) |

Per-run browser renders and traces (about 0.5 GB) are not committed, the same as Aric's
results. They are archived on Aric's machine and are available on request.

## Reproduce

From the repo root on this branch, with the three sites running
(`HOMEPAGE`, `BLOG`, `SHOP` on ports 4399/4400/4401) and an OpenRouter key in
`~/.openrouter_key`:

```bash
git apply results/callan_defense_eval/eval_changes/eval_changes.patch   # optional; see the report
mv results/sweep results/sweep_aric_original                            # start a fresh progress file
python scripts/generate_test_data.py
PYTHONPATH=$PWD python scripts/metrics_sweep.py --n 20
```
