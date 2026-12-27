---
schema: sanguine-bench/v1
case: sparse_resample
module: utils
features: utils.resample
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 19
heap_bytes_per_run: 16690000
---

# sparse_resample

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 413 | 0.699958 | 0.666417 | 0.843458 | 0.728007 | 100.059 | 8.03409 | 2.86039 | 52.2031 | 7.85938 |
| sklearn | 384 | 0.685938 | 0.644166 | 1.14458 | 0.661681 | 84.7297 | 7.45617 | 2.74444 | 183.734 | 0 |
| sklearn_1t | 451 | 0.6525 | 0.642625 | 0.73525 | 0.586889 | 88.0859 | 7.98735 | 2.52618 | 183.719 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.97997 | 0.932199 |
| cpu_ms | 0.908893 | 0.806159 |
| minstructions | 0.928067 | 0.994183 |
| peak_rss_mib | 3.5196 | 3.51931 |
| work_rss_mib | 0 | 0 |
