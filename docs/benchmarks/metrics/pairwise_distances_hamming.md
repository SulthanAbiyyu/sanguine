---
schema: sanguine-bench/v1
case: pairwise_distances_hamming
module: metrics
features: metrics.pairwise_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# pairwise_distances_hamming

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 146 | 2.04581 | 2.04121 | 2.08521 | 2.05739 | 100.122 | 41.0497 | 8.30566 | 17.5781 | 15.5938 |
| sklearn | 55 | 5.40504 | 5.34971 | 5.86446 | 4.69684 | 85.8524 | 150 | 19.9891 | 148.891 | 14.625 |
| sklearn_1t | 56 | 5.38206 | 5.35483 | 5.52033 | 4.86172 | 89.9046 | 150.417 | 20.3838 | 148.969 | 15.2031 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.642 | 2.63077 |
| cpu_ms | 2.28291 | 2.36305 |
| minstructions | 3.65411 | 3.66426 |
| peak_rss_mib | 8.47022 | 8.47467 |
| work_rss_mib | 0.937876 | 0.97495 |
