---
schema: sanguine-bench/v1
case: sparse_RandomTreesEmbedding
module: ensemble
features: ensemble.RandomTreesEmbedding
workload: 20000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2355
heap_bytes_per_run: 181514444
---

# sparse_RandomTreesEmbedding

20000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 9 | 36.1467 | 35.1481 | 41.6063 | 214.974 | 580.206 | 2513.85 | 717.615 | 125.141 | 86.9219 |
| sklearn | 5 | 164.411 | 163.196 | 176.462 | 159.335 | 95.2714 | 3736.92 | 655.167 | 274.688 | 101.188 |
| sklearn_1t | 5 | 163.239 | 161.462 | 173.537 | 156.063 | 94.6611 | 3713.08 | 640.587 | 274.625 | 100.953 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.54844 | 4.51601 |
| cpu_ms | 0.741186 | 0.725964 |
| minstructions | 1.48653 | 1.47705 |
| peak_rss_mib | 2.19503 | 2.19453 |
| work_rss_mib | 1.16412 | 1.16142 |
