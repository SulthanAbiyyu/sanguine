---
schema: sanguine-bench/v1
case: sparse_DummyRegressor
module: dummy
features: dummy.DummyRegressor
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2
heap_bytes_per_run: 320016
---

# sparse_DummyRegressor

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5873 | 0.050042 | 0.048 | 0.057166 | 0.0508148 | 99.5918 | 0.957857 | 0.201836 | 44.5156 | 0.15625 |
| sklearn | 3161 | 0.094208 | 0.0895 | 0.098334 | 0.0824972 | 87.1668 | 1.43397 | 0.34951 | 183.828 | 0.09375 |
| sklearn_1t | 3217 | 0.092125 | 0.089417 | 0.097458 | 0.0850547 | 91.4313 | 1.49765 | 0.352795 | 183.734 | 0.046875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.88258 | 1.84095 |
| cpu_ms | 1.62349 | 1.67382 |
| minstructions | 1.49706 | 1.56354 |
| peak_rss_mib | 4.12952 | 4.12741 |
| work_rss_mib | 0.6 | 0.3 |
