---
schema: sanguine-bench/v1
case: scale
module: preprocessing
features: preprocessing.scale
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.69e-14
max_rel_error: 6.85e-15
heap_allocs_per_run: 13
heap_bytes_per_run: 3202056
---

# scale

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 535 | 0.56 | 0.55625 | 0.570541 | 0.561675 | 100.006 | 17.0083 | 2.26659 | 15.625 | 6.39062 |
| sklearn | 103 | 2.92879 | 2.91342 | 2.98371 | 2.35665 | 80.1986 | 62.9283 | 10.2712 | 152.422 | 9.34375 |
| sklearn_1t | 96 | 2.95221 | 2.91696 | 3.87817 | 2.43818 | 77.8684 | 63.003 | 10.3335 | 152.516 | 9.26562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.22999 | 5.2718 |
| cpu_ms | 4.19576 | 4.3409 |
| minstructions | 3.69987 | 3.70426 |
| peak_rss_mib | 9.755 | 9.761 |
| work_rss_mib | 1.4621 | 1.44988 |
