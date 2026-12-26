---
schema: sanguine-bench/v1
case: d2_tweedie_score
module: metrics
features: metrics.d2_tweedie_score
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2
heap_bytes_per_run: 800072
---

# d2_tweedie_score

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 140 | 2.14248 | 2.12746 | 2.15854 | 2.13665 | 99.6769 | 20.849 | 8.64942 | 5.04688 | 0 |
| sklearn | 264 | 1.12935 | 1.11529 | 1.18633 | 1.19662 | 105.126 | 23.0816 | 4.80917 | 135.281 | 0.203125 |
| sklearn_1t | 264 | 1.12925 | 1.11642 | 1.18071 | 1.28838 | 113.266 | 23.4708 | 5.1138 | 135.375 | 0.421875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.527125 | 0.527076 |
| cpu_ms | 0.560044 | 0.602991 |
| minstructions | 1.10709 | 1.12575 |
| peak_rss_mib | 26.805 | 26.8235 |
| work_rss_mib | n/a | n/a |
