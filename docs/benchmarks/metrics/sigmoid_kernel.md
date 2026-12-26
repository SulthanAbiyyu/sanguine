---
schema: sanguine-bench/v1
case: sigmoid_kernel
module: metrics
features: metrics.pairwise.sigmoid_kernel
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# sigmoid_kernel

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 451 | 0.662 | 0.633959 | 0.6995 | 5.62616 | 844.596 | 66.2322 | 18.2045 | 18.2031 | 16 |
| sklearn | 112 | 2.67467 | 2.64558 | 2.71442 | 2.24812 | 83.7534 | 47.2974 | 9.66956 | 148.953 | 15.2031 |
| sklearn_1t | 112 | 2.67879 | 2.64754 | 2.72117 | 2.40288 | 89.3064 | 47.9459 | 9.98132 | 148.875 | 14.9844 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.04028 | 4.04651 |
| cpu_ms | 0.399583 | 0.42709 |
| minstructions | 0.714116 | 0.723906 |
| peak_rss_mib | 8.18283 | 8.17854 |
| work_rss_mib | 0.950195 | 0.936523 |
