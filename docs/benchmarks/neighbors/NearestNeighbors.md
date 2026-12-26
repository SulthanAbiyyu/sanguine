---
schema: sanguine-bench/v1
case: NearestNeighbors
module: neighbors
features: neighbors.NearestNeighbors
workload: 10000 rows, 50 columns, 5 neighbours of each
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 3.55e-15
max_rel_error: 4.77e-16
heap_allocs_per_run: 3551
heap_bytes_per_run: 14600720
---

# NearestNeighbors

10000 rows, 50 columns, 5 neighbours of each

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 6 | 51.7463 | 51.1636 | 52.3576 | 176.476 | 341.146 | 1141.55 | 590.993 | 25.0312 | 14.9844 |
| sklearn | 5 | 69.8633 | 67.5925 | 71.9412 | 712.988 | 1025.44 | 6522.56 | 2314.42 | 161.031 | 12.375 |
| sklearn_1t | 5 | 133.745 | 133.274 | 152.074 | 125.23 | 91.0754 | 2123.19 | 492.071 | 149.453 | 0.734375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.35011 | 2.58463 |
| cpu_ms | 4.04015 | 0.709616 |
| minstructions | 5.71377 | 1.85991 |
| peak_rss_mib | 6.43321 | 5.97066 |
| work_rss_mib | 0.82586 | 0.0490094 |
