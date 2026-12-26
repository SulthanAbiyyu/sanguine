---
schema: sanguine-bench/v1
case: KernelDensity
module: neighbors
features: neighbors.KernelDensity
workload: 5000 rows, 3 columns, Gaussian
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 3.14e-13
max_rel_error: 5.48e-14
heap_allocs_per_run: 278
heap_bytes_per_run: 22282416
---

# KernelDensity

5000 rows, 3 columns, Gaussian

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 25 | 12.2977 | 10.4268 | 14.1412 | 93.3729 | 748.515 | 1389.77 | 293.501 | 8.51562 | 2.21875 |
| sklearn | 5 | 625.384 | 616.761 | 630.601 | 589.984 | 94.5172 | 6694.74 | 2403.7 | 145.906 | 0 |
| sklearn_1t | 5 | 615.873 | 615.168 | 634.108 | 586.05 | 94.1619 | 6713.85 | 2392.53 | 145.906 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 50.8538 | 50.0805 |
| cpu_ms | 6.31858 | 6.27645 |
| minstructions | 4.81716 | 4.83091 |
| peak_rss_mib | 17.1339 | 17.1339 |
| work_rss_mib | 0 | 0 |
