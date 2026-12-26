---
schema: sanguine-bench/v1
case: d2_brier_score
module: metrics
features: metrics.d2_brier_score
workload: 20000 samples, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.11e-15
max_rel_error: 2.11e-15
heap_allocs_per_run: 8
heap_bytes_per_run: 84412
---

# d2_brier_score

20000 samples, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1237 | 0.235 | 0.217125 | 0.278791 | 0.237897 | 98.0654 | 3.56594 | 0.944311 | 3.01562 | 0.21875 |
| sklearn | 209 | 1.40867 | 1.33596 | 1.70213 | 1.20737 | 83.7447 | 28.3063 | 5.06988 | 136.016 | 1 |
| sklearn_1t | 210 | 1.39992 | 1.33512 | 1.52208 | 1.38047 | 96.6108 | 28.575 | 5.57328 | 135.922 | 0.75 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.99433 | 5.95709 |
| cpu_ms | 5.07517 | 5.80283 |
| minstructions | 7.93796 | 8.01332 |
| peak_rss_mib | 45.1036 | 45.0725 |
| work_rss_mib | 4.57143 | 3.42857 |
