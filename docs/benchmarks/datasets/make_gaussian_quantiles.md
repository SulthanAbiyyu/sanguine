---
schema: sanguine-bench/v1
case: make_gaussian_quantiles
module: datasets
features: datasets.make_gaussian_quantiles
workload: 100000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 9.85e-16
max_rel_error: 9.85e-16
heap_allocs_per_run: 91
heap_bytes_per_run: 44990400
---

# make_gaussian_quantiles

100000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 32 | 9.29902 | 8.99608 | 10.0572 | 9.43767 | 100.496 | 186.135 | 38.1172 | 33.4531 | 27.3281 |
| sklearn | 15 | 20.3295 | 20.0715 | 21.8536 | 18.6348 | 90.8466 | 234.928 | 79.2338 | 166.625 | 22.0469 |
| sklearn_1t | 15 | 20.3974 | 19.6416 | 23.4187 | 19.1214 | 90.9201 | 231.987 | 79.1974 | 166.656 | 22.0312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.18619 | 2.1935 |
| cpu_ms | 1.97451 | 2.02607 |
| minstructions | 1.26214 | 1.24634 |
| peak_rss_mib | 4.98085 | 4.98178 |
| work_rss_mib | 0.806747 | 0.806175 |
