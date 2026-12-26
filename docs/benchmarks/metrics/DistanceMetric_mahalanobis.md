---
schema: sanguine-bench/v1
case: DistanceMetric_mahalanobis
module: metrics
features: metrics.DistanceMetric
workload: 1000 x 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.78e-15
max_rel_error: 3.36e-16
heap_allocs_per_run: 7
heap_bytes_per_run: 8493624
---

# DistanceMetric_mahalanobis

1000 x 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 654 | 0.379542 | 0.35525 | 0.810375 | 2.70399 | 588.961 | 31.6876 | 8.44644 | 23.4375 | 17.0938 |
| sklearn | 11 | 27.4417 | 27.382 | 27.8552 | 18.041 | 65.6344 | 862.381 | 80.3011 | 167.188 | 13.8594 |
| sklearn_1t | 11 | 27.4823 | 27.388 | 27.8832 | 16.3503 | 59.4152 | 870.272 | 79.126 | 167.172 | 13.7969 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 72.3021 | 72.4091 |
| cpu_ms | 6.67198 | 6.04673 |
| minstructions | 27.2151 | 27.4641 |
| peak_rss_mib | 7.13333 | 7.13267 |
| work_rss_mib | 0.810786 | 0.80713 |
