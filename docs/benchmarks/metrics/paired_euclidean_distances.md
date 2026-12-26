---
schema: sanguine-bench/v1
case: paired_euclidean_distances
module: metrics
features: metrics.pairwise.paired_euclidean_distances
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

# paired_euclidean_distances

20000 row pairs, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 851 | 0.351584 | 0.348459 | 0.361167 | 0.351038 | 99.5497 | 11.0636 | 1.42161 | 8.53125 | 0.703125 |
| sklearn | 972 | 0.302375 | 0.294417 | 0.339708 | 0.280216 | 90.8387 | 6.51322 | 1.18181 | 142.859 | 3.14062 |
| sklearn_1t | 988 | 0.302583 | 0.295541 | 0.310167 | 0.254079 | 83.6979 | 6.48733 | 1.09516 | 142.844 | 3.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.860036 | 0.860628 |
| cpu_ms | 0.79825 | 0.723794 |
| minstructions | 0.588709 | 0.58637 |
| peak_rss_mib | 16.7454 | 16.7436 |
| work_rss_mib | 4.46667 | 4.44444 |
