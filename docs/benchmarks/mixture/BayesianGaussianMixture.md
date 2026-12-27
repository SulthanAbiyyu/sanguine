---
schema: sanguine-bench/v1
case: BayesianGaussianMixture
module: mixture
features: mixture.BayesianGaussianMixture
workload: 10000 rows, 10 columns, at most 4 clouds and 20 rounds, fit and score
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.14e-13
max_rel_error: 6.85e-15
heap_allocs_per_run: 23100
heap_bytes_per_run: 36855296
---

# BayesianGaussianMixture

10000 rows, 10 columns, at most 4 clouds and 20 rounds, fit and score

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 30 | 10.347 | 9.56679 | 10.9577 | 30.6495 | 296.855 | 468.25 | 100.972 | 13.5469 | 6.23438 |
| sklearn | 11 | 27.2724 | 27.0666 | 28.0545 | 290.164 | 1057.77 | 4092.47 | 943.558 | 144.578 | 6.42188 |
| sklearn_1t | 12 | 25.9442 | 25.8805 | 26.118 | 20.7532 | 79.9387 | 535.223 | 88.9165 | 142.094 | 4 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.63578 | 2.50741 |
| cpu_ms | 9.46717 | 0.677116 |
| minstructions | 8.73992 | 1.14303 |
| peak_rss_mib | 10.6724 | 10.489 |
| work_rss_mib | 1.03008 | 0.641604 |
