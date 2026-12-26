---
schema: sanguine-bench/v1
case: distance_metrics
module: metrics
features: metrics.pairwise.distance_metrics
workload: Five metrics looked up by name, 300 by 300 rows, 2 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 1.16e-10
max_rel_error: 9.68e-16
heap_allocs_per_run: 21
heap_bytes_per_run: 3887936
---

# distance_metrics

Five metrics looked up by name, 300 by 300 rows, 2 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 374 | 0.800354 | 0.784917 | 0.8185 | 1.34962 | 168.232 | 17.9046 | 5.11317 | 3.6875 | 1.79688 |
| sklearn | 106 | 2.84054 | 2.817 | 2.89046 | 2.06031 | 72.2255 | 45.2686 | 9.06142 | 135.281 | 0.171875 |
| sklearn_1t | 107 | 2.81579 | 2.79179 | 2.8745 | 1.99568 | 70.5744 | 44.9057 | 8.80332 | 135.406 | 0.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.54911 | 3.51818 |
| cpu_ms | 1.52658 | 1.47869 |
| minstructions | 2.52832 | 2.50805 |
| peak_rss_mib | 36.6864 | 36.7203 |
| work_rss_mib | 0.0956522 | 0.0347826 |
