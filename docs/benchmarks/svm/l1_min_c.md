---
schema: sanguine-bench/v1
case: l1_min_c
module: svm
features: svm.l1_min_c
workload: 20000 rows, 50 columns, three classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 8.81e-20
max_rel_error: 8.81e-20
heap_allocs_per_run: 51
heap_bytes_per_run: 1580192
---

# l1_min_c

20000 rows, 50 columns, three classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 715 | 0.418458 | 0.413916 | 0.437 | 0.419214 | 99.8238 | 12.678 | 1.69224 | 14.8438 | 0.453125 |
| sklearn | 254 | 1.17129 | 1.13496 | 1.28262 | 1.01968 | 86.0696 | 19.1869 | 4.28883 | 163.891 | 2.59375 |
| sklearn_1t | 253 | 1.17267 | 1.14767 | 1.26983 | 0.959772 | 80.822 | 19.3241 | 4.20751 | 163.672 | 2.5625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.79907 | 2.80235 |
| cpu_ms | 2.43237 | 2.28946 |
| minstructions | 1.5134 | 1.52422 |
| peak_rss_mib | 11.0411 | 11.0263 |
| work_rss_mib | 5.72414 | 5.65517 |
