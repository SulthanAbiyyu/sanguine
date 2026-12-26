---
schema: sanguine-bench/v1
case: rbf_kernel
module: metrics
features: metrics.pairwise.rbf_kernel
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.67e-16
max_rel_error: 1.67e-16
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# rbf_kernel

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 548 | 0.539791 | 0.526209 | 0.58675 | 4.48738 | 819.036 | 59.5516 | 14.1649 | 18.2656 | 16.0469 |
| sklearn | 92 | 3.25569 | 3.18458 | 3.30317 | 2.99965 | 91.8864 | 72.8198 | 12.1589 | 149.422 | 15.5781 |
| sklearn_1t | 92 | 3.27427 | 3.22538 | 3.33787 | 2.81215 | 85.7165 | 73.811 | 12.1364 | 149.141 | 15.3906 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.03138 | 6.06581 |
| cpu_ms | 0.668462 | 0.626679 |
| minstructions | 1.2228 | 1.23945 |
| peak_rss_mib | 8.1805 | 8.1651 |
| work_rss_mib | 0.970789 | 0.959104 |
