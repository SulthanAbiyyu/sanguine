---
schema: sanguine-bench/v1
case: BayesianGaussianMixture
module: mixture
features: mixture.BayesianGaussianMixture
workload: 10000 rows, 10 columns, at most 4 clouds and 20 rounds, fit and score
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.14e-13
max_rel_error: 6.85e-15
heap_allocs_per_run: 24070
heap_bytes_per_run: 36839584
---

# BayesianGaussianMixture

10000 rows, 10 columns, at most 4 clouds and 20 rounds, fit and score

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 30 | 10.4059 | 9.43879 | 10.665 | 29.9304 | 293.528 | 424.599 | 100.433 | 11.5625 | 4.59375 |
| sklearn | 11 | 27.85 | 26.6494 | 31.2954 | 311.178 | 1113.07 | 4623.23 | 1007.67 | 156.828 | 6.8125 |
| sklearn_1t | 12 | 25.949 | 25.8698 | 26.414 | 21.1732 | 81.3872 | 535.773 | 90.6554 | 152.094 | 2.34375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.67638 | 2.49369 |
| cpu_ms | 10.3967 | 0.707415 |
| minstructions | 10.8885 | 1.26183 |
| peak_rss_mib | 13.5635 | 13.1541 |
| work_rss_mib | 1.48299 | 0.510204 |
