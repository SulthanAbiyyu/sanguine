---
schema: sanguine-bench/v1
case: sparse_SparseRandomProjection
module: random_projection
features: random_projection.SparseRandomProjection
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 4.44e-16
max_rel_error: 2.36e-16
heap_allocs_per_run: 6056
heap_bytes_per_run: 226419648
---

# sparse_SparseRandomProjection

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 14 | 21.1712 | 20.5928 | 23.468 | 43.4437 | 201.124 | 370.084 | 154.602 | 275.5 | 231.219 |
| sklearn | 9 | 33.9536 | 33.7273 | 39.0703 | 30.3376 | 87.0344 | 374.502 | 127.999 | 357.781 | 175.703 |
| sklearn_1t | 9 | 33.859 | 33.6544 | 36.9427 | 29.7361 | 86.7718 | 372.293 | 124.854 | 357.938 | 175.766 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.60377 | 1.5993 |
| cpu_ms | 0.698319 | 0.684474 |
| minstructions | 1.01194 | 1.00597 |
| peak_rss_mib | 1.29866 | 1.29923 |
| work_rss_mib | 0.7599 | 0.76017 |
