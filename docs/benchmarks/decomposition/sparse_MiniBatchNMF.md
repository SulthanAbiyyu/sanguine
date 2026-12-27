---
schema: sanguine-bench/v1
case: sparse_MiniBatchNMF
module: decomposition
features: decomposition.MiniBatchNMF
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 8.29e-13
max_rel_error: 8.29e-13
heap_allocs_per_run: 4235
heap_bytes_per_run: 528054544
---

# sparse_MiniBatchNMF

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 139.747 | 138.826 | 155.15 | 391.19 | 273.676 | 3630.57 | 944.694 | 61.1719 | 16.8281 |
| sklearn | 5 | 244.011 | 223.541 | 256.915 | 288.947 | 120.217 | 3038.22 | 879.566 | 201.422 | 19.2031 |
| sklearn_1t | 5 | 199.762 | 197.654 | 205.983 | 144.444 | 71.8984 | 2960.1 | 752.558 | 199.25 | 17.0312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.74608 | 1.42945 |
| cpu_ms | 0.738635 | 0.369242 |
| minstructions | 0.836845 | 0.815326 |
| peak_rss_mib | 3.29272 | 3.25722 |
| work_rss_mib | 1.14113 | 1.01207 |
