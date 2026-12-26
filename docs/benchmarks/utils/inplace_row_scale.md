---
schema: sanguine-bench/v1
case: inplace_row_scale
module: utils
features: utils.sparsefuncs.inplace_row_scale
workload: 100000 rows with 20 values each, 1000 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 14
heap_bytes_per_run: 524392
---

# inplace_row_scale

100000 rows with 20 values each, 1000 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1491 | 0.203833 | 0.171292 | 0.208208 | 1.22059 | 606.857 | 22.6438 | 4.05728 | 54.1094 | 1.17188 |
| sklearn | 298 | 1.00767 | 0.972584 | 1.05708 | 0.782167 | 77.5361 | 14.3323 | 3.51169 | 225.547 | 0 |
| sklearn_1t | 299 | 1.009 | 0.96925 | 1.03804 | 0.76001 | 75.6454 | 14.1473 | 3.48055 | 225.672 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.94359 | 4.95013 |
| cpu_ms | 0.640811 | 0.622658 |
| minstructions | 0.632947 | 0.624777 |
| peak_rss_mib | 4.16835 | 4.17066 |
| work_rss_mib | 0 | 0 |
