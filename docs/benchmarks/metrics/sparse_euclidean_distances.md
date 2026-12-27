---
schema: sanguine-bench/v1
case: sparse_euclidean_distances
module: metrics
features: metrics.pairwise.euclidean_distances
workload: 2000 by 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 32
heap_bytes_per_run: 36977936
---

# sparse_euclidean_distances

2000 by 2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 78 | 3.83485 | 3.30092 | 4.50367 | 18.7817 | 485.004 | 142.331 | 42.5203 | 81.25 | 66.9062 |
| sklearn | 21 | 13.988 | 12.7687 | 19.2946 | 0.207727 | 1.40645 | 117.421 | 15.3608 | 208.562 | 61 |
| sklearn_1t | 23 | 13.2723 | 12.3257 | 14.0724 | 0 | 0 | 113.866 | 16.7202 | 208.609 | 60.7344 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.6476 | 3.46096 |
| cpu_ms | 0.0110601 | 0 |
| minstructions | 0.824984 | 0.800011 |
| peak_rss_mib | 2.56692 | 2.5675 |
| work_rss_mib | 0.911723 | 0.907753 |
