---
schema: sanguine-bench/v1
case: FeatureAgglomeration
module: cluster
features: cluster.FeatureAgglomeration
workload: 200 rows, 1500 columns to 20
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 3.55e-15
max_rel_error: 1.7e-16
heap_allocs_per_run: 320
heap_bytes_per_run: 23579024
---

# FeatureAgglomeration

200 rows, 1500 columns to 20

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 29 | 10.3515 | 10.0454 | 10.6277 | 53.113 | 511.303 | 694.599 | 170.362 | 31.6562 | 23.125 |
| sklearn | 7 | 49.1556 | 48.8838 | 49.2967 | 45.6748 | 92.9682 | 1018.54 | 187.718 | 176.094 | 20.4375 |
| sklearn_1t | 7 | 49.0571 | 48.7409 | 49.2671 | 47.5154 | 96.9085 | 1012.27 | 197.042 | 176.062 | 20.2969 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.74867 | 4.73915 |
| cpu_ms | 0.859955 | 0.89461 |
| minstructions | 1.46637 | 1.45734 |
| peak_rss_mib | 5.56269 | 5.5617 |
| work_rss_mib | 0.883784 | 0.877703 |
