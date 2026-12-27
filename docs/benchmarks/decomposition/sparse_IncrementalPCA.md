---
schema: sanguine-bench/v1
case: sparse_IncrementalPCA
module: decomposition
features: decomposition.IncrementalPCA
workload: 5000 rows, 500 columns, 25 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 1.37e-14
max_rel_error: 1.37e-14
heap_allocs_per_run: 6597
heap_bytes_per_run: 94443552
---

# sparse_IncrementalPCA

5000 rows, 500 columns, 25 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 21.2205 | 21.0426 | 21.8669 | 31.7217 | 148.886 | 387.178 | 107.176 | 27.7188 | 17.2344 |
| sklearn | 5 | 145.434 | 144.967 | 145.951 | 147.692 | 101.597 | 1524.98 | 534.314 | 195.562 | 53.8906 |
| sklearn_1t | 5 | 144.269 | 142.383 | 145.795 | 147.567 | 102.478 | 1489.43 | 524.52 | 197.406 | 55.7188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.85346 | 6.79855 |
| cpu_ms | 4.65586 | 4.65194 |
| minstructions | 3.93872 | 3.84688 |
| peak_rss_mib | 7.05524 | 7.12176 |
| work_rss_mib | 3.12693 | 3.233 |
