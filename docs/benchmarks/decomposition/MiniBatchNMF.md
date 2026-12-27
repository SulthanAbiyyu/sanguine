---
schema: sanguine-bench/v1
case: MiniBatchNMF
module: decomposition
features: decomposition.MiniBatchNMF
workload: 10000 rows, 200 columns, 10 parts, up to 10 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 3.64e-12
max_rel_error: 1.69e-15
heap_allocs_per_run: 2696
heap_bytes_per_run: 275441104
---

# MiniBatchNMF

10000 rows, 200 columns, 10 parts, up to 10 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 27.1647 | 26.7509 | 27.7214 | 29.1415 | 107.103 | 404.173 | 108.557 | 62.8281 | 9.75 |
| sklearn | 9 | 36.0335 | 35.6515 | 36.9015 | 35.6365 | 98.528 | 434.587 | 132.457 | 191.688 | 7.57812 |
| sklearn_1t | 9 | 36.4911 | 35.9934 | 37.9298 | 30.7838 | 84.0302 | 406.819 | 120.522 | 190.906 | 6.84375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.32648 | 1.34333 |
| cpu_ms | 1.22288 | 1.05636 |
| minstructions | 1.07525 | 1.00655 |
| peak_rss_mib | 3.05098 | 3.03855 |
| work_rss_mib | 0.777244 | 0.701923 |
