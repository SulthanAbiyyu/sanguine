---
schema: sanguine-bench/v1
case: LocallyLinearEmbedding
module: manifold
features: manifold.LocallyLinearEmbedding
workload: 1000 rows on a rolled up strip
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 1.51e-15
max_rel_error: 1.51e-15
heap_allocs_per_run: 8778
heap_bytes_per_run: 29053376
---

# LocallyLinearEmbedding

1000 rows on a rolled up strip

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 26 | 11.5472 | 11.3601 | 11.953 | 16.6521 | 143.962 | 319.205 | 60.7745 | 29.4219 | 22.875 |
| sklearn | 5 | 325.71 | 324.529 | 326.44 | 312.615 | 96.0142 | 4620.18 | 1279.79 | 159.406 | 5.375 |
| sklearn_1t | 5 | 327.39 | 326.065 | 330.487 | 315.398 | 96.1437 | 4599.74 | 1288.9 | 159.562 | 5.625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 28.2068 | 28.3523 |
| cpu_ms | 18.7732 | 18.9404 |
| minstructions | 14.474 | 14.41 |
| peak_rss_mib | 5.41795 | 5.42326 |
| work_rss_mib | 0.234973 | 0.245902 |
