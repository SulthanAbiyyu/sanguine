---
schema: sanguine-bench/v1
case: sparse_NMF
module: decomposition
features: decomposition.NMF
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 3.64e-13
max_rel_error: 3.64e-13
heap_allocs_per_run: 2704
heap_bytes_per_run: 399270400
---

# sparse_NMF

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 249.199 | 202.404 | 266.41 | 1579.43 | 657.304 | 12063.4 | 3273.63 | 65.6719 | 21.3906 |
| sklearn | 5 | 495.548 | 487.124 | 516.98 | 511.829 | 102.78 | 7725.11 | 1923.78 | 199.781 | 17.5312 |
| sklearn_1t | 5 | 742.552 | 506.079 | 910.767 | 629.097 | 83.9241 | 7681.14 | 1916.26 | 200.359 | 18.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.98857 | 2.97976 |
| cpu_ms | 0.324058 | 0.398305 |
| minstructions | 0.640378 | 0.636733 |
| peak_rss_mib | 3.04211 | 3.05092 |
| work_rss_mib | 0.819576 | 0.847334 |
