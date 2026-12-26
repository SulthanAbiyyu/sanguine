---
schema: sanguine-bench/v1
case: adjusted_mutual_info_score
module: metrics
features: metrics.adjusted_mutual_info_score
workload: 20000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 1.02e-14
max_rel_error: 1.02e-14
heap_allocs_per_run: 68
heap_bytes_per_run: 291136
---

# adjusted_mutual_info_score

20000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1880 | 0.158292 | 0.1575 | 0.16425 | 0.15871 | 99.4556 | 3.17393 | 0.641815 | 3.0625 | 0.46875 |
| sklearn | 54 | 5.29181 | 5.08071 | 7.14654 | 1.10724 | 19.8441 | 127.881 | 10.8853 | 135.609 | 0 |
| sklearn_1t | 58 | 5.12127 | 5.07696 | 5.39783 | 1.12327 | 21.7159 | 130.625 | 11.0443 | 135.547 | 0.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 33.4307 | 32.3533 |
| cpu_ms | 6.97646 | 7.0775 |
| minstructions | 40.291 | 41.1554 |
| peak_rss_mib | 44.2806 | 44.2602 |
| work_rss_mib | 0 | 0.266667 |
