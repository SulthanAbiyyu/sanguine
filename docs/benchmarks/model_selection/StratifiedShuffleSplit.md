---
schema: sanguine-bench/v1
case: StratifiedShuffleSplit
module: model_selection
features: model_selection.StratifiedShuffleSplit
workload: 200000 rows, 5 classes, 10 splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1563
heap_bytes_per_run: 181232156
---

# StratifiedShuffleSplit

200000 rows, 5 classes, 10 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 27.0536 | 26.9676 | 27.1832 | 27.1133 | 100.166 | 376.954 | 109.432 | 31.4531 | 21.1406 |
| sklearn | 5 | 170.215 | 169.522 | 171.428 | 161.153 | 94.6881 | 4181.05 | 664.066 | 155.734 | 14.0781 |
| sklearn_1t | 5 | 171.053 | 170.123 | 171.216 | 164.906 | 96.5627 | 4189.03 | 673.074 | 155.719 | 14.0938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.29175 | 6.32275 |
| cpu_ms | 5.94367 | 6.08209 |
| minstructions | 11.0917 | 11.1128 |
| peak_rss_mib | 4.95132 | 4.95082 |
| work_rss_mib | 0.665928 | 0.666667 |
