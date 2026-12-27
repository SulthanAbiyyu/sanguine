---
schema: sanguine-bench/v1
case: sparse_Lasso
module: linear_model
features: linear_model.Lasso
workload: 10000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 3.64e-07
max_rel_error: 1.95e-07
heap_allocs_per_run: 73
heap_bytes_per_run: 7290312
---

# sparse_Lasso

10000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10 | 31.6259 | 31.3855 | 35.5777 | 31.9492 | 99.3814 | 907.683 | 126.951 | 22.3594 | 0.359375 |
| sklearn | 6 | 56.1334 | 55.9789 | 56.4401 | 48.5811 | 86.5052 | 877.226 | 205.523 | 158.094 | 1.6875 |
| sklearn_1t | 6 | 56.2328 | 56.0967 | 56.33 | 49.507 | 88.0766 | 875.2 | 210.169 | 158.312 | 1.98438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.77492 | 1.77806 |
| cpu_ms | 1.52058 | 1.54955 |
| minstructions | 0.966445 | 0.964213 |
| peak_rss_mib | 7.07058 | 7.08036 |
| work_rss_mib | 4.69565 | 5.52174 |
