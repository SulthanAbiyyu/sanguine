---
schema: sanguine-bench/v1
case: affinity_propagation
module: cluster
features: cluster.affinity_propagation
workload: 1500 rows, Manhattan distance
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1035
heap_bytes_per_run: 100397660
---

# affinity_propagation

1500 rows, Manhattan distance

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 63.5801 | 63.1042 | 63.8022 | 389.007 | 612.351 | 3747.58 | 1287.11 | 94.1094 | 70.125 |
| sklearn | 5 | 424.628 | 424.145 | 426.168 | 416.419 | 97.9537 | 6341.65 | 1693.12 | 394.234 | 125.266 |
| sklearn_1t | 5 | 425.204 | 424.405 | 451.329 | 420.566 | 97.6694 | 6374.48 | 1703.88 | 394.266 | 125.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.67862 | 6.68769 |
| cpu_ms | 1.07047 | 1.08113 |
| minstructions | 1.6922 | 1.70096 |
| peak_rss_mib | 4.18911 | 4.18944 |
| work_rss_mib | 1.78632 | 1.78431 |
