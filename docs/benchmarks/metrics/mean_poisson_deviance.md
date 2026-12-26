---
schema: sanguine-bench/v1
case: mean_poisson_deviance
module: metrics
features: metrics.mean_poisson_deviance
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# mean_poisson_deviance

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1140 | 0.262542 | 0.261541 | 0.266917 | 0.262744 | 99.7752 | 5.7753 | 1.06227 | 5.125 | 0.0625 |
| sklearn | 576 | 0.51927 | 0.510167 | 0.535 | 0.427747 | 82.0865 | 11.932 | 1.85472 | 134.922 | 0 |
| sklearn_1t | 572 | 0.519146 | 0.511125 | 0.566625 | 0.480825 | 91.6493 | 11.9858 | 2.00556 | 136.094 | 1.07812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.97786 | 1.97738 |
| cpu_ms | 1.628 | 1.83001 |
| minstructions | 2.06605 | 2.07536 |
| peak_rss_mib | 26.3262 | 26.5549 |
| work_rss_mib | 0 | 17.25 |
