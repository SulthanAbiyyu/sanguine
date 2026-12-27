---
schema: sanguine-bench/v1
case: sparse_VotingClassifier
module: ensemble
features: ensemble.VotingClassifier
workload: 5000 rows, 2000 columns, 40 values a row, trees of depth 3 and 6
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 940
heap_bytes_per_run: 27417660
---

# sparse_VotingClassifier

5000 rows, 2000 columns, 40 values a row, trees of depth 3 and 6

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 47 | 6.24854 | 6.14513 | 7.31013 | 33.1826 | 517.386 | 407.886 | 109.704 | 25.0312 | 10.7031 |
| sklearn | 9 | 34.0144 | 33.8908 | 34.7034 | 29.3212 | 85.891 | 298.539 | 124.601 | 148.328 | 0.671875 |
| sklearn_1t | 9 | 34.1955 | 33.881 | 37.0365 | 29.3137 | 84.9306 | 294.145 | 124.092 | 148.484 | 0.9375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.44358 | 5.47256 |
| cpu_ms | 0.883631 | 0.883405 |
| minstructions | 0.731918 | 0.721144 |
| peak_rss_mib | 5.92572 | 5.93196 |
| work_rss_mib | 0.0627737 | 0.0875912 |
