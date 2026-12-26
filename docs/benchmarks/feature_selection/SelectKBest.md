---
schema: sanguine-bench/v1
case: SelectKBest
module: feature_selection
features: feature_selection.SelectKBest
workload: 20000 rows, 100 columns, 4 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 45
heap_bytes_per_run: 102892
---

# SelectKBest

20000 rows, 100 columns, 4 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 461 | 0.653458 | 0.593209 | 0.662792 | 1.36115 | 209.118 | 36.9882 | 4.47752 | 23 | 1.125 |
| sklearn | 69 | 4.35354 | 4.24154 | 4.55454 | 3.54314 | 80.8121 | 55.9317 | 14.1178 | 200.75 | 34.5 |
| sklearn_1t | 68 | 4.38027 | 4.22446 | 4.82075 | 3.23548 | 73.0657 | 56.0566 | 14.6451 | 200.859 | 34.7031 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.66231 | 6.70322 |
| cpu_ms | 2.60305 | 2.37702 |
| minstructions | 1.51215 | 1.51553 |
| peak_rss_mib | 8.72826 | 8.73302 |
| work_rss_mib | 30.6667 | 30.8472 |
