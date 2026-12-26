---
schema: sanguine-bench/v1
case: pairwise_distances_correlation
module: metrics
features: metrics.pairwise_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 4
heap_bytes_per_run: 8481312
---

# pairwise_distances_correlation

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 250 | 1.19487 | 1.15688 | 1.23317 | 1.20205 | 100.138 | 25.1404 | 4.82985 | 17.9219 | 15.9219 |
| sklearn | 47 | 6.33308 | 6.07787 | 7.41346 | 4.90915 | 75.6693 | 121.316 | 21.7421 | 148.828 | 14.2188 |
| sklearn_1t | 49 | 6.24983 | 6.07142 | 6.37854 | 4.34328 | 69.7347 | 122.453 | 19.9461 | 148.75 | 13.1875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.30021 | 5.23053 |
| cpu_ms | 4.08397 | 3.61322 |
| minstructions | 4.82555 | 4.87077 |
| peak_rss_mib | 8.30427 | 8.29991 |
| work_rss_mib | 0.893032 | 0.828263 |
