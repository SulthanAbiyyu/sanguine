---
schema: sanguine-bench/v1
case: roc_auc_score
module: metrics
features: metrics.roc_auc_score
workload: 50000 binary labels and distinct scores
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 52
heap_bytes_per_run: 4350328
---

# roc_auc_score

50000 binary labels and distinct scores

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 309 | 0.971667 | 0.953917 | 0.988667 | 0.967577 | 99.6184 | 21.7772 | 3.92297 | 5.3125 | 2.34375 |
| sklearn | 49 | 6.16254 | 6.03338 | 6.26579 | 4.87464 | 79.0571 | 72.9159 | 21.5254 | 136 | 0.9375 |
| sklearn_1t | 49 | 6.16317 | 6.01021 | 6.42 | 4.99096 | 80.612 | 75.0012 | 21.9944 | 136.031 | 0.890625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.34224 | 6.34288 |
| cpu_ms | 5.03798 | 5.1582 |
| minstructions | 3.34827 | 3.44403 |
| peak_rss_mib | 25.6 | 25.6059 |
| work_rss_mib | 0.4 | 0.38 |
