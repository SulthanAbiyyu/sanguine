---
schema: sanguine-bench/v1
case: cosine_distances
module: metrics
features: metrics.pairwise.cosine_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 4
heap_bytes_per_run: 8481312
---

# cosine_distances

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 262 | 1.13706 | 1.10217 | 1.22767 | 1.15584 | 100.583 | 24.4007 | 4.60864 | 17.8125 | 15.8281 |
| sklearn | 395 | 0.741916 | 0.717792 | 0.852875 | 0.482225 | 63.5054 | 15.842 | 2.30267 | 156.625 | 22.0938 |
| sklearn_1t | 302 | 0.89475 | 0.766834 | 1.55221 | 0.81831 | 82.3395 | 15.9129 | 3.40399 | 157 | 21.9688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.652485 | 0.786896 |
| cpu_ms | 0.417206 | 0.707976 |
| minstructions | 0.649243 | 0.652147 |
| peak_rss_mib | 8.79298 | 8.81404 |
| work_rss_mib | 1.39585 | 1.38796 |
