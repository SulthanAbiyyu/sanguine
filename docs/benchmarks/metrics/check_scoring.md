---
schema: sanguine-bench/v1
case: check_scoring
module: metrics
features: metrics.check_scoring
workload: 4 scores of 100000 rows
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.33e-15
max_rel_error: 1.33e-15
heap_allocs_per_run: 122
heap_bytes_per_run: 18992656
---

# check_scoring

4 scores of 100000 rows

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 82 | 3.67342 | 3.61608 | 3.80892 | 3.69587 | 100.056 | 71.5207 | 14.9141 | 18.0312 | 9.25 |
| sklearn | 11 | 27.2402 | 27.0392 | 28.1182 | 21.3481 | 77.9581 | 274.104 | 93.7594 | 161.516 | 11.3438 |
| sklearn_1t | 11 | 27.3475 | 27.0691 | 28.1041 | 21.5723 | 78.6645 | 276.471 | 95.1573 | 161.609 | 11.7031 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.41551 | 7.44469 |
| cpu_ms | 5.7762 | 5.83688 |
| minstructions | 3.83252 | 3.86561 |
| peak_rss_mib | 8.95754 | 8.96274 |
| work_rss_mib | 1.22635 | 1.2652 |
