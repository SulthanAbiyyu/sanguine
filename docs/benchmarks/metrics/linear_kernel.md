---
schema: sanguine-bench/v1
case: linear_kernel
module: metrics
features: metrics.pairwise.linear_kernel
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 3.55e-15
max_rel_error: 1.44e-15
heap_allocs_per_run: 1
heap_bytes_per_run: 8000008
---

# linear_kernel

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2275 | 0.131916 | 0.127875 | 0.1355 | 0.132083 | 100.205 | 1.9365 | 0.513149 | 22.1094 | 15.7031 |
| sklearn | 1951 | 0.1525 | 0.147458 | 0.159166 | 0.127065 | 82.7286 | 2.22033 | 0.530075 | 150.172 | 14.9844 |
| sklearn_1t | 1959 | 0.152 | 0.14725 | 0.157291 | 0.123026 | 80.447 | 2.1744 | 0.514114 | 150.062 | 14.9531 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.15604 | 1.15225 |
| cpu_ms | 0.962012 | 0.931432 |
| minstructions | 1.14657 | 1.12286 |
| peak_rss_mib | 6.79223 | 6.78728 |
| work_rss_mib | 0.954229 | 0.952239 |
