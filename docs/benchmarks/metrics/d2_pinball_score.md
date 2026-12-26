---
schema: sanguine-bench/v1
case: d2_pinball_score
module: metrics
features: metrics.d2_pinball_score
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 3.33e-16
max_rel_error: 3.33e-16
heap_allocs_per_run: 3
heap_bytes_per_run: 1600080
---

# d2_pinball_score

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1368 | 0.218 | 0.212791 | 0.227375 | 0.217319 | 99.0688 | 4.76854 | 0.881518 | 4.10938 | 0.125 |
| sklearn | 45 | 6.78087 | 6.6175 | 6.97288 | 5.63285 | 82.8009 | 42.3015 | 24.2858 | 137 | 1.82812 |
| sklearn_1t | 44 | 6.84921 | 6.61729 | 7.14867 | 6.88451 | 99.9911 | 41.653 | 28.6378 | 137.297 | 2.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 31.1049 | 31.4184 |
| cpu_ms | 25.9197 | 31.6793 |
| minstructions | 8.87096 | 8.73496 |
| peak_rss_mib | 33.3384 | 33.4106 |
| work_rss_mib | 14.625 | 16.5 |
