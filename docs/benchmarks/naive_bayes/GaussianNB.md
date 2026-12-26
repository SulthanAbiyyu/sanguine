---
schema: sanguine-bench/v1
case: GaussianNB
module: naive_bayes
features: naive_bayes.GaussianNB
workload: 50000 rows, 20 columns, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 2.55e-15
max_rel_error: 2.55e-15
heap_allocs_per_run: 50028
heap_bytes_per_run: 8010556
---

# GaussianNB

50000 rows, 20 columns, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 69 | 4.392 | 4.11337 | 4.51821 | 12.7426 | 290.637 | 166.542 | 42.5693 | 20.6562 | 6.35938 |
| sklearn | 25 | 12.3675 | 12.0873 | 12.7263 | 9.49192 | 76.6828 | 255.75 | 41.5037 | 177.375 | 11.7969 |
| sklearn_1t | 25 | 12.2199 | 11.9815 | 12.601 | 11.496 | 93.5479 | 251.163 | 47.8916 | 177.734 | 12.0312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.81591 | 2.7823 |
| cpu_ms | 0.744895 | 0.902169 |
| minstructions | 1.53565 | 1.5081 |
| peak_rss_mib | 8.58699 | 8.60439 |
| work_rss_mib | 1.85504 | 1.89189 |
