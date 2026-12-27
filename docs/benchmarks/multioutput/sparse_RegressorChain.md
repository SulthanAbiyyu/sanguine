---
schema: sanguine-bench/v1
case: sparse_RegressorChain
module: multioutput
features: multioutput.RegressorChain
workload: 5000 rows, 1000 columns, 30 values a row, 4 targets, Ridge
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 2.71e-11
max_rel_error: 8.03e-12
heap_allocs_per_run: 81353
heap_bytes_per_run: 55128352
---

# sparse_RegressorChain

5000 rows, 1000 columns, 30 values a row, 4 targets, Ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 24.3193 | 23.6965 | 32.6971 | 25.0982 | 96.7461 | 726.74 | 96.1808 | 16.8125 | 4.46875 |
| sklearn | 7 | 47.4178 | 47.1956 | 48.3323 | 43.2799 | 90.8242 | 870.238 | 178.728 | 159.875 | 14.625 |
| sklearn_1t | 7 | 47.495 | 46.896 | 48.2317 | 41.0914 | 86.3885 | 842.631 | 175.257 | 159.75 | 14.4062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.9498 | 1.95298 |
| cpu_ms | 1.72442 | 1.63722 |
| minstructions | 1.19745 | 1.15947 |
| peak_rss_mib | 9.50929 | 9.50186 |
| work_rss_mib | 3.27273 | 3.22378 |
