---
schema: sanguine-bench/v1
case: laplacian_kernel
module: metrics
features: metrics.pairwise.laplacian_kernel
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.67e-16
max_rel_error: 1.67e-16
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# laplacian_kernel

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 551 | 0.536167 | 0.518542 | 0.587208 | 4.45606 | 818.279 | 59.3992 | 14.0554 | 18.4531 | 16.2344 |
| sklearn | 59 | 4.82617 | 4.76438 | 7.01592 | 4.23142 | 82.8629 | 141.997 | 17.2689 | 149.188 | 15.2812 |
| sklearn_1t | 63 | 4.78058 | 4.75329 | 4.86871 | 4.28939 | 89.3461 | 143.058 | 18.1819 | 149.438 | 15.4531 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.00124 | 8.91622 |
| cpu_ms | 0.949588 | 0.962598 |
| minstructions | 2.39055 | 2.40841 |
| peak_rss_mib | 8.08467 | 8.09822 |
| work_rss_mib | 0.94129 | 0.951877 |
