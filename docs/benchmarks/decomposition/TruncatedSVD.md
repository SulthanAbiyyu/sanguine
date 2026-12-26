---
schema: sanguine-bench/v1
case: TruncatedSVD
module: decomposition
features: decomposition.TruncatedSVD
workload: 5000 rows, 200 columns, 5 vectors
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.8e-12
max_rel_error: 1.2e-12
heap_allocs_per_run: 448
heap_bytes_per_run: 26928576
---

# TruncatedSVD

5000 rows, 200 columns, 5 vectors

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 105 | 2.83475 | 2.76454 | 3.20558 | 3.13258 | 108.844 | 50.0104 | 11.8869 | 25.8906 | 11.8125 |
| sklearn | 61 | 4.62854 | 4.34442 | 6.77862 | 4.28418 | 86.9609 | 61.7045 | 16.5456 | 166.906 | 1.59375 |
| sklearn_1t | 70 | 4.27442 | 4.15371 | 4.47975 | 3.63966 | 84.6822 | 60.4469 | 14.6747 | 165.422 | 0.359375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.63279 | 1.50786 |
| cpu_ms | 1.36762 | 1.16188 |
| minstructions | 1.23383 | 1.20869 |
| peak_rss_mib | 6.44659 | 6.38926 |
| work_rss_mib | 0.134921 | 0.0304233 |
