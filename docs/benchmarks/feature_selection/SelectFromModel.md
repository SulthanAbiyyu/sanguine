---
schema: sanguine-bench/v1
case: SelectFromModel
module: feature_selection
features: feature_selection.SelectFromModel
workload: 5000 rows, 30 columns, Ridge
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 64
heap_bytes_per_run: 1477768
---

# SelectFromModel

5000 rows, 30 columns, Ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2389 | 0.125125 | 0.120333 | 0.128958 | 0.125212 | 99.7083 | 2.28153 | 0.427839 | 9.35938 | 1.89062 |
| sklearn | 695 | 0.426958 | 0.414334 | 0.4695 | 0.356948 | 82.6583 | 6.91066 | 1.51939 | 151.234 | 0 |
| sklearn_1t | 699 | 0.425708 | 0.408042 | 0.46075 | 0.400554 | 93.3484 | 6.90767 | 1.58187 | 151.391 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.41225 | 3.40226 |
| cpu_ms | 2.85076 | 3.19902 |
| minstructions | 3.02896 | 3.02765 |
| peak_rss_mib | 16.1586 | 16.1753 |
| work_rss_mib | 0 | 0 |
