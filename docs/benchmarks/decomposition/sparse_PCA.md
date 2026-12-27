---
schema: sanguine-bench/v1
case: sparse_PCA
module: decomposition
features: decomposition.PCA
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 3.89e-16
max_rel_error: 3.89e-16
heap_allocs_per_run: 6983
heap_bytes_per_run: 174617416
---

# sparse_PCA

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 147.782 | 147.151 | 149.95 | 690.034 | 465.971 | 5731.56 | 2346.29 | 71.5625 | 27.2344 |
| sklearn | 5 | 361.159 | 360.557 | 361.685 | 352.985 | 97.7476 | 6932.43 | 1416.99 | 191.469 | 7.70312 |
| sklearn_1t | 5 | 360.937 | 360.571 | 361.566 | 350.742 | 97.1592 | 6906.14 | 1408.72 | 191.125 | 7.29688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.44387 | 2.44237 |
| cpu_ms | 0.511548 | 0.508298 |
| minstructions | 1.20952 | 1.20493 |
| peak_rss_mib | 2.67555 | 2.67074 |
| work_rss_mib | 0.282846 | 0.267929 |
