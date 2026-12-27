---
schema: sanguine-bench/v1
case: angles_GraphicalLasso
module: covariance
features: covariance.GraphicalLasso
workload: 1000 rows, 100 columns in a chain, alpha 0.2, by least angles, gap below 1e-8
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 3.11e-15
max_rel_error: 2.72e-15
heap_allocs_per_run: 29002
heap_bytes_per_run: 132724920
---

# angles_GraphicalLasso

1000 rows, 100 columns in a chain, alpha 0.2, by least angles, gap below 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 49 | 5.93396 | 4.568 | 8.05596 | 6.16236 | 99.1239 | 94.4715 | 24.3147 | 8.92188 | 1.64062 |
| sklearn | 7 | 44.0489 | 42.9039 | 45.1046 | 34.0737 | 77.669 | 677.2 | 137.904 | 138.422 | 0.53125 |
| sklearn_1t | 7 | 44.6238 | 43.9451 | 53.236 | 34.9018 | 74.4457 | 688.241 | 138.677 | 138.688 | 0.640625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.42319 | 7.52006 |
| cpu_ms | 5.52933 | 5.6637 |
| minstructions | 7.1683 | 7.28517 |
| peak_rss_mib | 15.5149 | 15.5447 |
| work_rss_mib | 0.32381 | 0.390476 |
