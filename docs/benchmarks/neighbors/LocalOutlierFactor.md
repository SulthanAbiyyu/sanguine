---
schema: sanguine-bench/v1
case: LocalOutlierFactor
module: neighbors
features: neighbors.LocalOutlierFactor
workload: 20000 rows, 3 columns, 20 neighbours
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 1.11e-15
max_rel_error: 1.08e-15
heap_allocs_per_run: 10713
heap_bytes_per_run: 18804456
---

# LocalOutlierFactor

20000 rows, 3 columns, 20 neighbours

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 26 | 11.5263 | 11.2796 | 12.3647 | 71.1561 | 612.23 | 675.012 | 236.273 | 22.9688 | 16.3125 |
| sklearn | 6 | 50.1598 | 49.1035 | 52.1925 | 41.8424 | 82.9477 | 668.739 | 179.833 | 164.062 | 18.1875 |
| sklearn_1t | 6 | 50.544 | 49.3852 | 51.476 | 42.3256 | 83.8068 | 678.603 | 184.739 | 164.094 | 17.7969 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.35176 | 4.3851 |
| cpu_ms | 0.588037 | 0.594827 |
| minstructions | 0.990707 | 1.00532 |
| peak_rss_mib | 7.14286 | 7.14422 |
| work_rss_mib | 1.11494 | 1.091 |
