---
schema: sanguine-bench/v1
case: sparse_NuSVC
module: svm
features: svm.NuSVC
workload: 1200 rows in 5 groups, 1000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.01
max_abs_error: 1.36e-05
max_rel_error: 5.8e-06
heap_allocs_per_run: 1610
heap_bytes_per_run: 17389600
---

# sparse_NuSVC

1200 rows in 5 groups, 1000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 23 | 12.7024 | 10.5415 | 16.7031 | 87.8068 | 665.824 | 707.437 | 187.71 | 53.2969 | 44.7188 |
| sklearn | 5 | 768.517 | 767.984 | 960.616 | 898.56 | 111.341 | 5038.39 | 3097.79 | 142.484 | 3.79688 |
| sklearn_1t | 5 | 769.102 | 767.548 | 772.977 | 685.813 | 89.1261 | 5006.11 | 3076.3 | 142.453 | 3.90625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 60.5016 | 60.5477 |
| cpu_ms | 10.2334 | 7.81048 |
| minstructions | 7.12204 | 7.07641 |
| peak_rss_mib | 2.67341 | 2.67282 |
| work_rss_mib | 0.0849057 | 0.0873515 |
