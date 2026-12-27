---
schema: sanguine-bench/v1
case: sparse_HalvingRandomSearchCV
module: model_selection
features: model_selection.HalvingRandomSearchCV
workload: 5000 rows, 500 columns, 20 values a row, Ridge, 3 penalties
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 12697
heap_bytes_per_run: 13234248
---

# sparse_HalvingRandomSearchCV

5000 rows, 500 columns, 20 values a row, Ridge, 3 penalties

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 20.3852 | 20.2444 | 23.1665 | 20.6859 | 99.5538 | 676.182 | 82.2139 | 11.0469 | 1.20312 |
| sklearn | 5 | 93.6455 | 93.3167 | 94.2706 | 88.2245 | 94.1664 | 1568.81 | 357.686 | 141.656 | 0.9375 |
| sklearn_1t | 5 | 92.411 | 90.7255 | 92.845 | 86.9095 | 94.2649 | 1592.02 | 352.683 | 141.531 | 0.796875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.59379 | 4.53323 |
| cpu_ms | 4.26495 | 4.20138 |
| minstructions | 2.32009 | 2.35443 |
| peak_rss_mib | 12.8232 | 12.8119 |
| work_rss_mib | 0.779221 | 0.662338 |
