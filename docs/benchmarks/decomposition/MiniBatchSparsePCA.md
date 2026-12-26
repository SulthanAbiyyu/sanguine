---
schema: sanguine-bench/v1
case: MiniBatchSparsePCA
module: decomposition
features: decomposition.MiniBatchSparsePCA
workload: 500 rows, 300 columns, 5 directions, up to 10 rounds
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.01e-15
max_rel_error: 2.01e-15
heap_allocs_per_run: 20004
heap_bytes_per_run: 18495506
---

# MiniBatchSparsePCA

500 rows, 300 columns, 5 directions, up to 10 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 91 | 3.32858 | 3.26996 | 3.37221 | 3.78821 | 113.721 | 55.1586 | 12.764 | 14.5938 | 7.01562 |
| sklearn | 5 | 95.2462 | 94.4833 | 96.2752 | 81.7168 | 85.723 | 1488.45 | 340.491 | 154.531 | 2.01562 |
| sklearn_1t | 5 | 95.5825 | 94.9322 | 95.7681 | 80.8987 | 84.7788 | 1476.07 | 338.069 | 154.594 | 1.90625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 28.6146 | 28.7157 |
| cpu_ms | 21.5714 | 21.3554 |
| minstructions | 26.985 | 26.7604 |
| peak_rss_mib | 10.5889 | 10.5931 |
| work_rss_mib | 0.287305 | 0.271715 |
