---
schema: sanguine-bench/v1
case: ElasticNet
module: linear_model
features: linear_model.ElasticNet
workload: 20000 rows, 100 columns, tolerance 1e-10
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 8.91e-12
max_rel_error: 6.32e-12
heap_allocs_per_run: 37
heap_bytes_per_run: 991096
---

# ElasticNet

20000 rows, 100 columns, tolerance 1e-10

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 195 | 1.52862 | 1.50742 | 1.62858 | 1.54296 | 99.9877 | 23.818 | 5.771 | 23.2344 | 1.23438 |
| sklearn | 55 | 5.4465 | 5.35717 | 5.64683 | 4.85346 | 88.6975 | 46.5559 | 20.2238 | 166.453 | 15.5156 |
| sklearn_1t | 57 | 5.30117 | 5.21408 | 5.47225 | 4.52897 | 85.0786 | 46.4062 | 19.013 | 166.281 | 15.3125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.56301 | 3.46793 |
| cpu_ms | 3.14556 | 2.93525 |
| minstructions | 1.95466 | 1.94837 |
| peak_rss_mib | 7.16409 | 7.15669 |
| work_rss_mib | 12.5696 | 12.4051 |
