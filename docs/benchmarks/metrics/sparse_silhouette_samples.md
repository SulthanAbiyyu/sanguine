---
schema: sanguine-bench/v1
case: sparse_silhouette_samples
module: metrics
features: metrics.silhouette_samples
workload: 5000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 4.04e-15
max_rel_error: 4.04e-15
heap_allocs_per_run: 1022
heap_bytes_per_run: 49369868
---

# sparse_silhouette_samples

5000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 28 | 10.923 | 9.14758 | 12.7128 | 87.2225 | 801.994 | 994.894 | 258.778 | 28.2969 | 14.0156 |
| sklearn | 5 | 80.6315 | 80.1228 | 83.4408 | 86.9745 | 107.255 | 1132.26 | 310.528 | 338.844 | 190.922 |
| sklearn_1t | 5 | 80.0107 | 79.5404 | 82.3053 | 73.3783 | 91.2867 | 1137.24 | 313.862 | 338.766 | 190.875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.38178 | 7.32494 |
| cpu_ms | 0.997157 | 0.841278 |
| minstructions | 1.13807 | 1.14307 |
| peak_rss_mib | 11.9746 | 11.9718 |
| work_rss_mib | 13.6221 | 13.6187 |
