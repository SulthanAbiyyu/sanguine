---
schema: sanguine-bench/v1
case: mean_variance_axis
module: utils
features: utils.sparsefuncs.mean_variance_axis
workload: 100000 rows with 20 values each, 1000 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 9.99e-16
max_rel_error: 9.99e-16
heap_allocs_per_run: 62
heap_bytes_per_run: 254952
---

# mean_variance_axis

100000 rows with 20 values each, 1000 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 328 | 0.910208 | 0.895959 | 0.95475 | 5.70471 | 622.915 | 112.435 | 18.0334 | 54.5625 | 1.625 |
| sklearn | 101 | 2.9865 | 2.95042 | 3.04533 | 2.84707 | 95.2143 | 80.1898 | 11.2944 | 225.766 | 0 |
| sklearn_1t | 94 | 3.18781 | 3.05112 | 3.36904 | 2.48978 | 77.5153 | 79.7007 | 11.2592 | 225.688 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.28112 | 3.50229 |
| cpu_ms | 0.499073 | 0.436442 |
| minstructions | 0.713212 | 0.708861 |
| peak_rss_mib | 4.13774 | 4.13631 |
| work_rss_mib | 0 | 0 |
