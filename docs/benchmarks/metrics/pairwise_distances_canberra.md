---
schema: sanguine-bench/v1
case: pairwise_distances_canberra
module: metrics
features: metrics.pairwise_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.24e-14
max_rel_error: 9.78e-16
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# pairwise_distances_canberra

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 39 | 7.69167 | 7.506 | 7.83496 | 7.6994 | 99.8763 | 79.9334 | 31.0281 | 17.5469 | 15.5625 |
| sklearn | 28 | 10.678 | 10.45 | 11.1414 | 10.0091 | 93.0175 | 198.823 | 41.0118 | 149.109 | 13.5312 |
| sklearn_1t | 28 | 10.6072 | 10.2024 | 13.4423 | 9.53538 | 87.6148 | 197.439 | 39.923 | 149.078 | 14.6719 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.38825 | 1.37905 |
| cpu_ms | 1.29998 | 1.23846 |
| minstructions | 2.48736 | 2.47004 |
| peak_rss_mib | 8.49777 | 8.49599 |
| work_rss_mib | 0.869478 | 0.942771 |
