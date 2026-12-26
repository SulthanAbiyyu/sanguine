---
schema: sanguine-bench/v1
case: fetch_lfw_people
module: datasets
features: datasets.fetch_lfw_people
workload: 13233 faces of 62 by 47, gray, downloaded before; scikit-learn reads its own cache
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 22150
heap_bytes_per_run: 431205832
---

# fetch_lfw_people

13233 faces of 62 by 47, gray, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 6 | 58.787 | 58.7201 | 59.0571 | 128.436 | 218.32 | 1497.86 | 461.43 | 415.922 | 409.484 |
| sklearn | 5 | 226.615 | 225.848 | 243.505 | 220.994 | 96.0858 | 2943.28 | 899.543 | 580.047 | 294.391 |
| sklearn_1t | 5 | 225.822 | 225.343 | 226.068 | 218.741 | 96.8961 | 2970.46 | 898.859 | 580.109 | 294.422 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.85485 | 3.84136 |
| cpu_ms | 1.72065 | 1.70311 |
| minstructions | 1.96499 | 1.98313 |
| peak_rss_mib | 1.39461 | 1.39476 |
| work_rss_mib | 0.71893 | 0.719006 |
