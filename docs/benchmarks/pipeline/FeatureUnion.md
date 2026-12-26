---
schema: sanguine-bench/v1
case: FeatureUnion
module: pipeline
features: pipeline.FeatureUnion
workload: 50000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 9.99e-15
max_rel_error: 5.68e-15
heap_allocs_per_run: 25
heap_bytes_per_run: 16002024
---

# FeatureUnion

50000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 215 | 1.39613 | 1.38871 | 1.40917 | 1.40293 | 100.224 | 47.7508 | 5.66645 | 33.1094 | 23.1562 |
| sklearn | 72 | 4.15879 | 4.05246 | 4.27417 | 3.31299 | 79.3448 | 97.078 | 14.5007 | 166.812 | 22.6875 |
| sklearn_1t | 72 | 4.14585 | 4.0505 | 4.68579 | 3.39488 | 80.5952 | 97.4924 | 14.7858 | 167.359 | 23.2812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.97881 | 2.96954 |
| cpu_ms | 2.36148 | 2.41985 |
| minstructions | 2.03301 | 2.04169 |
| peak_rss_mib | 5.03823 | 5.05474 |
| work_rss_mib | 0.979757 | 1.0054 |
