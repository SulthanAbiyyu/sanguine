---
schema: sanguine-bench/v1
case: sparse_VarianceThreshold
module: feature_selection
features: feature_selection.VarianceThreshold
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.39e-16
max_rel_error: 1.39e-16
heap_allocs_per_run: 86
heap_bytes_per_run: 102309936
---

# sparse_VarianceThreshold

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 39 | 7.671 | 7.55971 | 8.48508 | 7.80057 | 99.5859 | 141.597 | 30.8536 | 153.156 | 39.0312 |
| sklearn | 32 | 9.49879 | 9.04696 | 9.95267 | 8.38324 | 88.6065 | 193.716 | 34.4455 | 289.031 | 38.5156 |
| sklearn_1t | 30 | 9.71356 | 9.18946 | 13.436 | 9.00861 | 88.4717 | 195.156 | 35.9397 | 289.125 | 38.4531 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.23827 | 1.26627 |
| cpu_ms | 1.0747 | 1.15487 |
| minstructions | 1.36808 | 1.37825 |
| peak_rss_mib | 1.88717 | 1.88778 |
| work_rss_mib | 0.986789 | 0.985188 |
