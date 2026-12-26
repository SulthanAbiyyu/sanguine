---
schema: sanguine-bench/v1
case: ElasticNet
module: linear_model
features: linear_model.ElasticNet
workload: 20000 rows, 100 columns, tolerance 1e-10
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 8.91e-12
max_rel_error: 6.32e-12
heap_allocs_per_run: 34
heap_bytes_per_run: 822880
---

# ElasticNet

20000 rows, 100 columns, tolerance 1e-10

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 151 | 1.95771 | 1.94804 | 2.07329 | 1.98109 | 99.6932 | 46.1233 | 7.5318 | 22.5781 | 0.890625 |
| sklearn | 57 | 5.12071 | 5.05912 | 6.61192 | 4.78529 | 89.5608 | 46.7554 | 19.7863 | 170.141 | 15.5312 |
| sklearn_1t | 57 | 5.30233 | 5.23787 | 5.59408 | 4.53521 | 85.0324 | 47.925 | 19.4903 | 169.953 | 15.4375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.61567 | 2.70844 |
| cpu_ms | 2.41549 | 2.28925 |
| minstructions | 1.0137 | 1.03906 |
| peak_rss_mib | 7.53564 | 7.52734 |
| work_rss_mib | 17.4386 | 17.3333 |
