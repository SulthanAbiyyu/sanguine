---
schema: sanguine-bench/v1
case: Product
module: gaussian_process
features: gaussian_process.kernels.Product
workload: 1000 rows, 5 columns, the kernel and its gradient summed with weights
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 3.24e-08
max_rel_error: 4.65e-14
heap_allocs_per_run: 322
heap_bytes_per_run: 34423560
---

# Product

1000 rows, 5 columns, the kernel and its gradient summed with weights

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 77 | 3.94062 | 3.60579 | 4.3895 | 21.8183 | 551.738 | 89.2139 | 41.1285 | 47.8281 | 33.7188 |
| sklearn | 24 | 12.844 | 10.8756 | 14.6742 | 0 | 0 | 117.858 | 0 | 243.781 | 78.625 |
| sklearn_1t | 20 | 14.7743 | 13.9466 | 19.1631 | 0 | 0 | 123.226 | 0 | 243.547 | 80.3906 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.25939 | 3.74921 |
| cpu_ms | 0 | 0 |
| minstructions | 1.32107 | 1.38124 |
| peak_rss_mib | 5.09703 | 5.09213 |
| work_rss_mib | 2.33179 | 2.38415 |
