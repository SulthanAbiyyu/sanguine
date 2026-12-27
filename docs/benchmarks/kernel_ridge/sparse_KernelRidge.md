---
schema: sanguine-bench/v1
case: sparse_KernelRidge
module: kernel_ridge
features: kernel_ridge.KernelRidge
workload: 3000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 1.24e-14
max_rel_error: 8.99e-15
heap_allocs_per_run: 1206
heap_bytes_per_run: 183374528
---

# sparse_KernelRidge

3000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 83.4636 | 82.7578 | 87.0189 | 184.292 | 219.079 | 1998.45 | 646.975 | 91 | 78.7188 |
| sklearn | 5 | 142.616 | 141.979 | 143.109 | 135.59 | 95.0309 | 2014.5 | 537.133 | 358.969 | 215.062 |
| sklearn_1t | 5 | 143.107 | 142.514 | 151.524 | 137.434 | 94.7626 | 2015.3 | 538.851 | 358.906 | 215.203 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.70872 | 1.7146 |
| cpu_ms | 0.735736 | 0.74574 |
| minstructions | 1.00803 | 1.00843 |
| peak_rss_mib | 3.94471 | 3.94402 |
| work_rss_mib | 2.73204 | 2.73382 |
