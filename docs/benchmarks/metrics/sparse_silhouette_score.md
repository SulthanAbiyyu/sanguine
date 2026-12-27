---
schema: sanguine-bench/v1
case: sparse_silhouette_score
module: metrics
features: metrics.silhouette_score
workload: 5000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 2.06e-18
max_rel_error: 2.06e-18
heap_allocs_per_run: 924
heap_bytes_per_run: 45673140
---

# sparse_silhouette_score

5000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 31 | 9.35133 | 9.08383 | 12.8183 | 80.717 | 817.392 | 994.788 | 256.411 | 28.1562 | 13.8125 |
| sklearn | 5 | 81.0883 | 79.6664 | 84.3307 | 81.4135 | 99.8004 | 1135.48 | 313.589 | 339.062 | 191.078 |
| sklearn_1t | 5 | 79.9024 | 79.4784 | 81.3606 | 74.3505 | 92.7977 | 1137.45 | 309.642 | 339.078 | 191.016 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.67131 | 8.54449 |
| cpu_ms | 1.00863 | 0.921126 |
| minstructions | 1.14143 | 1.14341 |
| peak_rss_mib | 12.0422 | 12.0427 |
| work_rss_mib | 13.8337 | 13.8292 |
