---
schema: sanguine-bench/v1
case: dummy_regressor
module: dummy
features: dummy.DummyRegressor
workload: 100000 rows
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2
heap_bytes_per_run: 1600016
---

# dummy_regressor

100000 rows

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1056 | 0.284584 | 0.264708 | 0.294792 | 0.282977 | 99.6054 | 5.89068 | 1.14181 | 8.70312 | 1.79688 |
| sklearn | 394 | 0.753562 | 0.694625 | 0.835208 | 0.567438 | 74.4251 | 4.57199 | 2.5452 | 133.641 | 0 |
| sklearn_1t | 383 | 0.774291 | 0.744291 | 0.842334 | 0.561086 | 71.5765 | 4.24626 | 2.54342 | 133.766 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.64794 | 2.72078 |
| cpu_ms | 2.00524 | 1.98279 |
| minstructions | 0.77614 | 0.720843 |
| peak_rss_mib | 15.3555 | 15.3698 |
| work_rss_mib | 0 | 0 |
