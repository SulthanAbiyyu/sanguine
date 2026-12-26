---
schema: sanguine-bench/v1
case: ConstantKernel
module: gaussian_process
features: gaussian_process.kernels.ConstantKernel
workload: 1000 rows against 1000 rows
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2
heap_bytes_per_run: 8008016
---

# ConstantKernel

1000 rows against 1000 rows

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1282 | 0.232833 | 0.203166 | 0.260708 | 0.754639 | 322.462 | 1.37947 | 1.4337 | 14.9844 | 8.57812 |
| sklearn | 1393 | 0.174709 | 0.173792 | 0.411 | 0.38911 | 181.163 | 0.588667 | 0.749845 | 169.766 | 8.25 |
| sklearn_1t | 2647 | 0.116791 | 0.081 | 0.123083 | 0 | 0 | 0.559789 | 0.351041 | 168.984 | 7.53125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.750362 | 0.501608 |
| cpu_ms | 0.515624 | 0 |
| minstructions | 0.426733 | 0.405799 |
| peak_rss_mib | 11.3295 | 11.2774 |
| work_rss_mib | 0.961749 | 0.87796 |
