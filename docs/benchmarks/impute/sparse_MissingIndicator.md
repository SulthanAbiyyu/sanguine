---
schema: sanguine-bench/v1
case: sparse_MissingIndicator
module: impute
features: impute.MissingIndicator
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 143
heap_bytes_per_run: 9414976
---

# sparse_MissingIndicator

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 314 | 0.954562 | 0.858667 | 1.05158 | 2.43165 | 254.245 | 30.1788 | 8.62198 | 52.5469 | 8.23438 |
| sklearn | 179 | 1.32471 | 1.23192 | 4.26671 | 1.38247 | 82.2368 | 23.8515 | 5.36789 | 186 | 3.84375 |
| sklearn_1t | 232 | 1.30415 | 1.22167 | 1.374 | 1.09138 | 84.2803 | 23.8622 | 4.636 | 183.328 | 1.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.38776 | 1.36622 |
| cpu_ms | 0.568532 | 0.448823 |
| minstructions | 0.790338 | 0.790693 |
| peak_rss_mib | 3.5397 | 3.48885 |
| work_rss_mib | 0.466793 | 0.129032 |
