---
schema: sanguine-bench/v1
case: sparse_BernoulliRBM
module: neural_network
features: neural_network.BernoulliRBM
workload: 2000 rows, 2000 columns, 50 values a row, between 0 and 1
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 11627
heap_bytes_per_run: 672884096
---

# sparse_BernoulliRBM

2000 rows, 2000 columns, 50 values a row, between 0 and 1

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 80.7282 | 80.4048 | 81.486 | 81.6467 | 100.904 | 1530.41 | 308.595 | 12 | 2.3125 |
| sklearn | 5 | 199.273 | 196.674 | 203.986 | 193.605 | 96.9139 | 2723.25 | 776.038 | 141 | 0.640625 |
| sklearn_1t | 5 | 198.486 | 197.781 | 200.588 | 191.117 | 96.1355 | 2729.87 | 766.138 | 140.906 | 0.609375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.46844 | 2.4587 |
| cpu_ms | 2.37126 | 2.34078 |
| minstructions | 1.77942 | 1.78375 |
| peak_rss_mib | 11.75 | 11.7422 |
| work_rss_mib | 0.277027 | 0.263514 |
