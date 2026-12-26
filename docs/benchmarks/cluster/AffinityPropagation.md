---
schema: sanguine-bench/v1
case: AffinityPropagation
module: cluster
features: cluster.AffinityPropagation
workload: 1500 rows, 3 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1451
heap_bytes_per_run: 124938308
---

# AffinityPropagation

1500 rows, 3 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 90.9846 | 90.1541 | 93.0425 | 638.002 | 699.51 | 6184.04 | 2100.28 | 94.0938 | 87.8594 |
| sklearn | 5 | 680.817 | 680.174 | 682.651 | 669.9 | 98.3719 | 10326.6 | 2717.46 | 274.453 | 124.203 |
| sklearn_1t | 5 | 682.929 | 680.572 | 708.694 | 674.981 | 98.0724 | 10315.6 | 2731.44 | 273.75 | 123.562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.48277 | 7.50598 |
| cpu_ms | 1.05 | 1.05796 |
| minstructions | 1.66988 | 1.6681 |
| peak_rss_mib | 2.91681 | 2.90933 |
| work_rss_mib | 1.41366 | 1.40637 |
