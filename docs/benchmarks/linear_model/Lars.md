---
schema: sanguine-bench/v1
case: Lars
module: linear_model
features: linear_model.Lars
workload: 20000 rows, 100 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 3.6e-14
max_rel_error: 1.55e-14
heap_allocs_per_run: 566
heap_bytes_per_run: 1561608
---

# Lars

20000 rows, 100 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 135 | 2.22083 | 2.20138 | 2.32467 | 2.22597 | 99.5921 | 52.1753 | 8.52321 | 22.7969 | 1.04688 |
| sklearn | 47 | 6.503 | 6.37771 | 6.62379 | 5.58119 | 85.6908 | 97.8072 | 22.1795 | 171.156 | 16.7344 |
| sklearn_1t | 47 | 6.44546 | 6.35417 | 6.581 | 5.66613 | 87.814 | 96.8304 | 22.0793 | 171.172 | 16.7344 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.92818 | 2.90227 |
| cpu_ms | 2.50731 | 2.54546 |
| minstructions | 1.87459 | 1.85587 |
| peak_rss_mib | 7.50788 | 7.50857 |
| work_rss_mib | 15.9851 | 15.9851 |
