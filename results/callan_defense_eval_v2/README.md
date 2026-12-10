# Callan defence re-evaluation (v2): data folder

Re-run of the spotlighting-defence evaluation against Callan's **latest** code,
`callan-solution` @ `4a6b338` (marking moved into `browser_env/envs.py`).
The first evaluation (`results/callan_defense_eval/`) tested the older `bf2e1d3`.

- Harness: `scripts/metrics_sweep.py --n 20`, Task B, conditions clean / poisoned / authority / frustration
- Models: nemotron-3-ultra (OpenRouter, paid tier), claude-haiku-5.5 (OpenRouter), qwen2.5:7b (Ollama, digest 845dbda0ea48)
- Each model ran as its own process, at the same time
- Only sweep settings were changed (`eval_changes/eval_changes.patch`), not committed; no defence code changed
- Per-run renders/traces (`results/sweep/runs/`) are not committed

Finished: 2026-12-10 00:12 PST
Incomplete models (fewer than 20 valid runs in some cell): none

See `summary.md` for the aggregate table and `progress.jsonl` for one line per run.
