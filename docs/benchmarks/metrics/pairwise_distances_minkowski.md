---
schema: sanguine-bench/v1
case: pairwise_distances_minkowski
module: metrics
features: metrics.pairwise_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.78e-15
max_rel_error: 4.34e-16
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# pairwise_distances_minkowski

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 93.2437 | 91.9308 | 107.785 | 95.0213 | 98.9634 | 1720.4 | 377.437 | 17.5312 | 15.5469 |
| sklearn | 5 | 103.289 | 103.101 | 104.293 | 79.0838 | 76.3906 | 2980.86 | 349.304 | 149.266 | 14.7344 |
| sklearn_1t | 5 | 103.405 | 103.173 | 103.679 | 78.2108 | 75.64 | 2981.4 | 345.695 | 148.859 | 13.8281 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.10773 | 1.10898 |
| cpu_ms | 0.832275 | 0.823087 |
| minstructions | 1.73265 | 1.73296 |
| peak_rss_mib | 8.51426 | 8.49109 |
| work_rss_mib | 0.947739 | 0.889447 |
