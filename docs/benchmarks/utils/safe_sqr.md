---
schema: sanguine-bench/v1
case: safe_sqr
module: utils
features: utils.safe_sqr
workload: 20000 rows, 10 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.78e-15
max_rel_error: 7.54e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 1600008
---

# safe_sqr

20000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 6887 | 0.043375 | 0.041208 | 0.045208 | 0.0435749 | 100.216 | 1.12815 | 0.175792 | 11.6562 | 3.625 |
| sklearn | 4512 | 0.065666 | 0.064375 | 0.069459 | 0.055446 | 83.6459 | 1.43095 | 0.234916 | 142.375 | 3.0625 |
| sklearn_1t | 4631 | 0.063958 | 0.05925 | 0.070417 | 0.0599836 | 92.8981 | 1.43038 | 0.245801 | 144 | 4.64062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.51391 | 1.47454 |
| cpu_ms | 1.27243 | 1.37656 |
| minstructions | 1.26841 | 1.2679 |
| peak_rss_mib | 12.2145 | 12.3539 |
| work_rss_mib | 0.844828 | 1.28017 |
