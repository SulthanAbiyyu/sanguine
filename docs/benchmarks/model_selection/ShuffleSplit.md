---
schema: sanguine-bench/v1
case: ShuffleSplit
module: model_selection
features: model_selection.ShuffleSplit
workload: 200000 rows, 10 splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 220
heap_bytes_per_run: 73952648
---

# ShuffleSplit

200000 rows, 10 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 25 | 12.2337 | 12.0533 | 12.5586 | 12.291 | 100.161 | 157.452 | 48.858 | 29.375 | 23.3125 |
| sklearn | 21 | 14.4348 | 14.2253 | 14.5857 | 12.1815 | 84.4523 | 171.451 | 52.0173 | 141.969 | 0.15625 |
| sklearn_1t | 21 | 14.282 | 14.1886 | 14.5528 | 9.60036 | 67.0875 | 168.398 | 44.6127 | 141.5 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.17992 | 1.16743 |
| cpu_ms | 0.991091 | 0.781089 |
| minstructions | 1.08891 | 1.06952 |
| peak_rss_mib | 4.83298 | 4.81702 |
| work_rss_mib | 0.00670241 | 0 |
