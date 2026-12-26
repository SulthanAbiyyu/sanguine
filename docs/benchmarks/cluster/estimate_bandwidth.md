---
schema: sanguine-bench/v1
case: estimate_bandwidth
module: cluster
features: cluster.estimate_bandwidth
workload: 3000 rows, 3 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 87
heap_bytes_per_run: 1895320
---

# estimate_bandwidth

3000 rows, 3 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 91 | 3.26887 | 3.17075 | 3.84112 | 25.7076 | 772.97 | 356.62 | 84.56 | 7.42188 | 1.14062 |
| sklearn | 5 | 165.041 | 164.349 | 165.096 | 154.348 | 93.627 | 1434.52 | 636.395 | 169.641 | 19.7969 |
| sklearn_1t | 5 | 165.322 | 164.819 | 165.693 | 155.34 | 94.0157 | 1431.91 | 641.782 | 169.766 | 19.8125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 50.4886 | 50.5746 |
| cpu_ms | 6.004 | 6.04259 |
| minstructions | 4.02254 | 4.01523 |
| peak_rss_mib | 22.8568 | 22.8737 |
| work_rss_mib | 17.3562 | 17.3699 |
