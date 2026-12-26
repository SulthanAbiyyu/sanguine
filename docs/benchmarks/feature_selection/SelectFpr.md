---
schema: sanguine-bench/v1
case: SelectFpr
module: feature_selection
features: feature_selection.SelectFpr
workload: 20000 rows, 100 columns, 4 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 43
heap_bytes_per_run: 100496
---

# SelectFpr

20000 rows, 100 columns, 4 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 461 | 0.653708 | 0.601333 | 0.664666 | 1.36479 | 209.573 | 36.9645 | 4.49167 | 22.9062 | 1.04688 |
| sklearn | 69 | 4.32429 | 4.20362 | 4.54704 | 3.79446 | 87.1231 | 56.1959 | 14.6176 | 200.719 | 34.6406 |
| sklearn_1t | 69 | 4.33971 | 4.20533 | 4.5145 | 3.16829 | 72.7383 | 54.4968 | 14.3276 | 200.781 | 34.6406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.61502 | 6.6386 |
| cpu_ms | 2.78026 | 2.32145 |
| minstructions | 1.52027 | 1.4743 |
| peak_rss_mib | 8.76262 | 8.76535 |
| work_rss_mib | 33.0896 | 33.0896 |
