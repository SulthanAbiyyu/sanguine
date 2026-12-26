---
schema: sanguine-bench/v1
case: normalize
module: preprocessing
features: preprocessing.normalize
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 3200008
---

# normalize

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1317 | 0.227625 | 0.222583 | 0.236083 | 0.227406 | 99.88 | 8.90649 | 0.918282 | 15.5781 | 6.42188 |
| sklearn | 872 | 0.341625 | 0.331958 | 0.357542 | 0.279324 | 81.2397 | 6.62036 | 1.20603 | 144.219 | 6.35938 |
| sklearn_1t | 874 | 0.341208 | 0.331708 | 0.357666 | 0.307465 | 89.5575 | 6.7286 | 1.27218 | 144.047 | 5.90625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.50082 | 1.49899 |
| cpu_ms | 1.22831 | 1.35205 |
| minstructions | 0.743319 | 0.755472 |
| peak_rss_mib | 9.25777 | 9.24674 |
| work_rss_mib | 0.990268 | 0.919708 |
