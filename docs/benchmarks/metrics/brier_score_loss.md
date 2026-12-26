---
schema: sanguine-bench/v1
case: brier_score_loss
module: metrics
features: metrics.brier_score_loss
workload: 20000 samples, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.72e-15
max_rel_error: 1.72e-15
heap_allocs_per_run: 6
heap_bytes_per_run: 84300
---

# brier_score_loss

20000 samples, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1566 | 0.192667 | 0.171541 | 0.205208 | 0.19144 | 99.9323 | 3.07549 | 0.770592 | 2.98438 | 0.1875 |
| sklearn | 286 | 1.04281 | 1.03054 | 1.08288 | 0.953693 | 90.7419 | 21.2353 | 3.95067 | 135.266 | 0.34375 |
| sklearn_1t | 284 | 1.05169 | 1.02563 | 1.08283 | 0.921084 | 87.0991 | 21.3352 | 3.9634 | 135.188 | 0.078125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.41253 | 5.45859 |
| cpu_ms | 4.98167 | 4.81134 |
| minstructions | 6.90469 | 6.93719 |
| peak_rss_mib | 45.3246 | 45.2984 |
| work_rss_mib | 1.83333 | 0.416667 |
