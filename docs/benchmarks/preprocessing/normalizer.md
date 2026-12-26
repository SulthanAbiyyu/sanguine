---
schema: sanguine-bench/v1
case: normalizer
module: preprocessing
features: preprocessing.Normalizer
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 8.33e-17
max_rel_error: 8.33e-17
heap_allocs_per_run: 1
heap_bytes_per_run: 3200008
---

# normalizer

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1007 | 0.296916 | 0.286958 | 0.308375 | 0.297399 | 99.8711 | 11.3878 | 1.20041 | 15.5312 | 6.34375 |
| sklearn | 456 | 0.616312 | 0.597333 | 0.81325 | 0.532733 | 81.0053 | 13.5997 | 2.23222 | 147.391 | 9.40625 |
| sklearn_1t | 491 | 0.607709 | 0.596583 | 0.632583 | 0.501234 | 81.9362 | 13.8338 | 2.16795 | 147.234 | 9.15625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.07571 | 2.04674 |
| cpu_ms | 1.79131 | 1.68539 |
| minstructions | 1.19424 | 1.21479 |
| peak_rss_mib | 9.48994 | 9.47988 |
| work_rss_mib | 1.48276 | 1.44335 |
