---
schema: sanguine-bench/v1
case: cross_val_predict
module: model_selection
features: model_selection.cross_val_predict
workload: 20000 rows, 20 columns, 5 splits, ridge
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.85e-13
max_rel_error: 9.53e-14
heap_allocs_per_run: 152
heap_bytes_per_run: 18256736
---

# cross_val_predict

20000 rows, 20 columns, 5 splits, ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 131 | 2.29821 | 2.28392 | 2.3245 | 2.30017 | 99.9278 | 52.2095 | 8.23574 | 13.25 | 3.73438 |
| sklearn | 64 | 4.7034 | 4.63983 | 4.90937 | 3.93306 | 83.0506 | 88.8643 | 16.7288 | 148.656 | 5.32812 |
| sklearn_1t | 64 | 4.72948 | 4.63908 | 4.92742 | 3.92343 | 82.6212 | 88.5179 | 16.6439 | 148.781 | 5.5625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.04655 | 2.0579 |
| cpu_ms | 1.7099 | 1.70571 |
| minstructions | 1.70207 | 1.69543 |
| peak_rss_mib | 11.2193 | 11.2288 |
| work_rss_mib | 1.42678 | 1.48954 |
