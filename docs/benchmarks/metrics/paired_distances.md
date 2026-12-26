---
schema: sanguine-bench/v1
case: paired_distances
module: metrics
features: metrics.pairwise.paired_distances
workload: 20000 row pairs, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.78e-15
max_rel_error: 2.94e-16
heap_allocs_per_run: 14
heap_bytes_per_run: 524392
---

# paired_distances

20000 row pairs, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 847 | 0.351834 | 0.3465 | 0.365917 | 0.352946 | 99.5949 | 10.2247 | 1.42453 | 8.5 | 0.703125 |
| sklearn | 976 | 0.304979 | 0.298167 | 0.320584 | 0.250536 | 81.523 | 6.53558 | 1.10133 | 143.047 | 3.10938 |
| sklearn_1t | 981 | 0.304459 | 0.296791 | 0.315041 | 0.219063 | 71.6285 | 6.4325 | 1.00129 | 142.906 | 2.9375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.866826 | 0.865348 |
| cpu_ms | 0.709844 | 0.620671 |
| minstructions | 0.639193 | 0.629111 |
| peak_rss_mib | 16.829 | 16.8125 |
| work_rss_mib | 4.42222 | 4.17778 |
