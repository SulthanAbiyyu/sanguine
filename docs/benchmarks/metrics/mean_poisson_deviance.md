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
| sanguine | 1132 | 0.259792 | 0.256708 | 0.27425 | 0.264287 | 99.6888 | 5.72943 | 1.05703 | 5.14062 | 0.0625 |
| sklearn | 572 | 0.517625 | 0.510542 | 0.545458 | 0.487997 | 93.0272 | 12.0753 | 2.05308 | 136.062 | 1.5 |
| sklearn_1t | 579 | 0.516417 | 0.50825 | 0.528417 | 0.470952 | 90.9221 | 12.3138 | 1.97764 | 135.406 | 0.953125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.99246 | 1.98781 |
| cpu_ms | 1.84647 | 1.78197 |
| minstructions | 2.1076 | 2.14922 |
| peak_rss_mib | 26.4681 | 26.3404 |
| work_rss_mib | 24 | 15.25 |
