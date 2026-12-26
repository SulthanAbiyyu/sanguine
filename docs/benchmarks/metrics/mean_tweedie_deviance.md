---
schema: sanguine-bench/v1
case: mean_tweedie_deviance
module: metrics
features: metrics.mean_tweedie_deviance
workload: 100000 targets and predictions, power 1.7
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-11
max_abs_error: 6.94e-18
max_rel_error: 6.94e-18
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# mean_tweedie_deviance

100000 targets and predictions, power 1.7

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 324 | 0.912562 | 0.910375 | 0.999083 | 0.923723 | 99.5464 | 17.482 | 3.70606 | 5.10938 | 0.046875 |
| sklearn | 159 | 1.72229 | 1.66475 | 2.82163 | 1.08219 | 57.2149 | 50.8466 | 5.24332 | 136.656 | 0.75 |
| sklearn_1t | 177 | 1.68375 | 1.669 | 1.77967 | 1.40952 | 82.7507 | 50.3057 | 6.2165 | 135.328 | 0.078125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.88731 | 1.84508 |
| cpu_ms | 1.17156 | 1.52591 |
| minstructions | 2.90851 | 2.87757 |
| peak_rss_mib | 26.7462 | 26.4862 |
| work_rss_mib | 16 | 1.66667 |
