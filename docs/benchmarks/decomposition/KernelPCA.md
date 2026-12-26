---
schema: sanguine-bench/v1
case: KernelPCA
module: decomposition
features: decomposition.KernelPCA
workload: 1500 rows, 10 columns, 5 directions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 3.83e-15
max_rel_error: 3.83e-15
heap_allocs_per_run: 560
heap_bytes_per_run: 22457520
---

# KernelPCA

1500 rows, 10 columns, 5 directions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 38 | 7.93767 | 7.238 | 8.97646 | 34.4597 | 432.172 | 301.255 | 118.296 | 25.7188 | 19.2969 |
| sklearn | 15 | 20.5709 | 20.02 | 20.8875 | 15.1712 | 73.7248 | 262.915 | 65.1471 | 169.219 | 17.7969 |
| sklearn_1t | 16 | 19.6564 | 19.3436 | 20.611 | 13.3298 | 67.5043 | 267.681 | 59.1211 | 168.172 | 16.9062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.59156 | 2.47634 |
| cpu_ms | 0.440259 | 0.386822 |
| minstructions | 0.872732 | 0.888552 |
| peak_rss_mib | 6.57959 | 6.53888 |
| work_rss_mib | 0.922267 | 0.876113 |
