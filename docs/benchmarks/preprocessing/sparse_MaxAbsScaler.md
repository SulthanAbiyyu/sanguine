---
schema: sanguine-bench/v1
case: sparse_MaxAbsScaler
module: preprocessing
features: preprocessing.MaxAbsScaler
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 16
heap_bytes_per_run: 40571200
---

# sparse_MaxAbsScaler

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 37 | 8.20204 | 8.04004 | 9.03654 | 8.35405 | 100.57 | 143.301 | 21.9222 | 133.469 | 19.3594 |
| sklearn | 11 | 28.317 | 26.383 | 29.5326 | 63.4481 | 225.398 | 265.89 | 106.188 | 270.438 | 19.4219 |
| sklearn_1t | 9 | 35.3867 | 30.0016 | 44.3795 | 51.8169 | 147.26 | 265.579 | 97.0397 | 270.422 | 19.6406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.45243 | 4.31438 |
| cpu_ms | 7.59489 | 6.20261 |
| minstructions | 1.85546 | 1.8533 |
| peak_rss_mib | 2.02622 | 2.02611 |
| work_rss_mib | 1.00323 | 1.01453 |
