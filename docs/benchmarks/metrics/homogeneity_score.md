---
schema: sanguine-bench/v1
case: homogeneity_score
module: metrics
features: metrics.homogeneity_score
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 5.55e-17
max_rel_error: 5.55e-17
heap_allocs_per_run: 58
heap_bytes_per_run: 1218296
---

# homogeneity_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 509 | 0.5885 | 0.584875 | 0.597333 | 0.589655 | 99.9808 | 10.303 | 2.3802 | 6.26562 | 0.109375 |
| sklearn | 47 | 6.54846 | 6.24887 | 6.62571 | 5.40285 | 82.9206 | 76.0617 | 23.264 | 138.031 | 4.29688 |
| sklearn_1t | 47 | 6.40133 | 6.21646 | 6.65362 | 5.28581 | 82.6054 | 74.8906 | 22.9449 | 138.062 | 4.15625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 11.1274 | 10.8774 |
| cpu_ms | 9.16274 | 8.96425 |
| minstructions | 7.38246 | 7.2688 |
| peak_rss_mib | 22.0299 | 22.0349 |
| work_rss_mib | 39.2857 | 38 |
