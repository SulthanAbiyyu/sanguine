---
schema: sanguine-bench/v1
case: RepeatedStratifiedKFold
module: model_selection
features: model_selection.RepeatedStratifiedKFold
workload: 20000 rows, 5 splits, 10 times
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1982
heap_bytes_per_run: 18666434
---

# RepeatedStratifiedKFold

20000 rows, 5 splits, 10 times

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 93 | 3.223 | 3.1885 | 3.27904 | 3.21987 | 99.7714 | 71.488 | 13.0065 | 7.71875 | 1.21875 |
| sklearn | 18 | 17.1829 | 16.8105 | 17.9214 | 16.7126 | 96.7483 | 194.437 | 66.2374 | 140.516 | 0 |
| sklearn_1t | 18 | 16.7093 | 16.3952 | 17.1932 | 13.8567 | 82.6337 | 193.216 | 60.9302 | 140.719 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.33134 | 5.18438 |
| cpu_ms | 5.19045 | 4.30351 |
| minstructions | 2.71985 | 2.70278 |
| peak_rss_mib | 18.2045 | 18.2308 |
| work_rss_mib | 0 | 0 |
