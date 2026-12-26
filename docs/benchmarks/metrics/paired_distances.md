---
schema: sanguine-bench/v1
case: paired_distances
module: metrics
features: metrics.pairwise.paired_distances
workload: 20000 row pairs, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.78e-15
max_rel_error: 2.94e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 160008
---

# paired_distances

20000 row pairs, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 322 | 0.939458 | 0.815417 | 1.01208 | 1.19067 | 127.685 | 13.671 | 4.1531 | 8.84375 | 0.828125 |
| sklearn | 891 | 0.307916 | 0.289375 | 0.450334 | 0.263479 | 78.2701 | 6.48778 | 1.07484 | 144.453 | 4.01562 |
| sklearn_1t | 975 | 0.306875 | 0.299083 | 0.315125 | 0.226307 | 73.5483 | 6.42676 | 1.01877 | 143.969 | 3.48438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.327759 | 0.326651 |
| cpu_ms | 0.221286 | 0.190067 |
| minstructions | 0.474565 | 0.470101 |
| peak_rss_mib | 16.3339 | 16.2792 |
| work_rss_mib | 4.84906 | 4.20755 |
