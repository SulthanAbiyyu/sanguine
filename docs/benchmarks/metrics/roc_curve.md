---
schema: sanguine-bench/v1
case: roc_curve
module: metrics
features: metrics.roc_curve
workload: 50000 binary labels and distinct scores
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 80
heap_bytes_per_run: 6594928
---

# roc_curve

50000 binary labels and distinct scores

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 267 | 1.11583 | 1.09104 | 1.171 | 1.12402 | 99.9658 | 23.2207 | 4.5351 | 6.04688 | 3.07812 |
| sklearn | 59 | 4.64067 | 4.54063 | 8.84621 | 4.5081 | 88.5629 | 42.1618 | 18.329 | 139.922 | 4.45312 |
| sklearn_1t | 65 | 4.58121 | 4.48471 | 5.01321 | 3.48283 | 74.3583 | 40.2017 | 15.8299 | 136 | 0.71875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.15893 | 4.10564 |
| cpu_ms | 4.01069 | 3.09854 |
| minstructions | 1.8157 | 1.73129 |
| peak_rss_mib | 23.1395 | 22.491 |
| work_rss_mib | 1.4467 | 0.233503 |
