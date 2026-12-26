---
schema: sanguine-bench/v1
case: MeanShift
module: cluster
features: cluster.MeanShift
workload: 3000 rows, 3 columns, bandwidth 2
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.13e-14
max_rel_error: 1.19e-15
heap_allocs_per_run: 9927
heap_bytes_per_run: 6864784
---

# MeanShift

3000 rows, 3 columns, bandwidth 2

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 33 | 9.28238 | 9.13579 | 9.50113 | 64.015 | 685.868 | 1020.54 | 216.121 | 11.25 | 4.98438 |
| sklearn | 5 | 2369.77 | 2354.59 | 2420.49 | 2366.13 | 99.3776 | 31995.5 | 9522.42 | 152.391 | 2.4375 |
| sklearn_1t | 5 | 2338.15 | 2318.08 | 2366.46 | 2333.67 | 99.7479 | 31922.9 | 9422.43 | 152.312 | 2.51562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 255.298 | 251.892 |
| cpu_ms | 36.9622 | 36.4551 |
| minstructions | 31.3516 | 31.2805 |
| peak_rss_mib | 13.5458 | 13.5389 |
| work_rss_mib | 0.489028 | 0.504702 |
