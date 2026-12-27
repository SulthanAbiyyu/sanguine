---
schema: sanguine-bench/v1
case: sparse_TSNE
module: manifold
features: manifold.TSNE
workload: 2000 rows in 5 groups, 1000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.05
max_abs_error: 0.00221
max_rel_error: 0.00221
heap_allocs_per_run: 105593
heap_bytes_per_run: 540923040
---

# sparse_TSNE

2000 rows in 5 groups, 1000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 592.647 | 544.085 | 608.321 | 2360.5 | 403.312 | 28274.2 | 5906.02 | 33.8594 | 24.1094 |
| sklearn | 5 | 3469.52 | 3393.45 | 3588.74 | 31581.6 | 909.641 | 270171 | 71316.7 | 249.875 | 109.531 |
| sklearn_1t | 5 | 5683.75 | 5472.8 | 6058.31 | 5665.08 | 98.9408 | 109168 | 21953 | 249.016 | 108.797 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.85428 | 9.59046 |
| cpu_ms | 13.3792 | 2.39995 |
| minstructions | 9.55539 | 3.86106 |
| peak_rss_mib | 7.37979 | 7.35441 |
| work_rss_mib | 4.5431 | 4.51264 |
