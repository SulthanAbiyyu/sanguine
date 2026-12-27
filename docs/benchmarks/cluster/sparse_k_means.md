---
schema: sanguine-bench/v1
case: sparse_k_means
module: cluster
features: cluster.k_means
workload: 10000 rows, 2000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 9.31e-10
max_rel_error: 2.33e-16
heap_allocs_per_run: 627
heap_bytes_per_run: 21882040
---

# sparse_k_means

10000 rows, 2000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 8 | 35.982 | 31.9921 | 100.185 | 121.198 | 257.574 | 828.155 | 258.11 | 50.6719 | 25.6562 |
| sklearn | 5 | 57.1964 | 54.4105 | 89.0808 | 571.122 | 836.684 | 3775.72 | 1414.22 | 172.047 | 10.4219 |
| sklearn_1t | 5 | 117.899 | 103.733 | 126.605 | 114.889 | 99.9246 | 1302.46 | 366.183 | 166.562 | 4.57812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.58958 | 3.27662 |
| cpu_ms | 4.71231 | 0.947945 |
| minstructions | 4.5592 | 1.57273 |
| peak_rss_mib | 3.39531 | 3.28708 |
| work_rss_mib | 0.406212 | 0.178441 |
