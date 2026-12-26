---
schema: sanguine-bench/v1
case: manhattan_distances
module: metrics
features: metrics.pairwise.manhattan_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 7.11e-15
max_rel_error: 3.51e-16
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# manhattan_distances

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 216 | 1.38331 | 1.37967 | 1.41554 | 1.38948 | 99.9717 | 30.4266 | 5.61701 | 17.5938 | 15.625 |
| sklearn | 114 | 2.64331 | 2.61367 | 2.69092 | 1.94432 | 73.3223 | 86.6887 | 8.56321 | 148.766 | 14.7969 |
| sklearn_1t | 113 | 2.66087 | 2.63108 | 2.7155 | 2.15089 | 80.401 | 86.836 | 9.35275 | 149.453 | 15.0469 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.91086 | 1.92355 |
| cpu_ms | 1.39931 | 1.54797 |
| minstructions | 2.84911 | 2.85395 |
| peak_rss_mib | 8.4556 | 8.49467 |
| work_rss_mib | 0.947 | 0.963 |
