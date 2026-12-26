---
schema: sanguine-bench/v1
case: randomized_range_finder
module: utils
features: utils.extmath.randomized_range_finder
workload: 2000 rows, 200 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4.83e-13
max_rel_error: 3.28e-15
heap_allocs_per_run: 181
heap_bytes_per_run: 7309992
---

# randomized_range_finder

2000 rows, 200 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 314 | 0.954 | 0.9455 | 0.972291 | 0.955165 | 99.8465 | 12.6547 | 3.54387 | 10.8906 | 1.70312 |
| sklearn | 176 | 1.70158 | 1.66813 | 1.75517 | 1.50671 | 88.2554 | 22.6805 | 5.6465 | 137.484 | 0.59375 |
| sklearn_1t | 185 | 1.62275 | 1.60721 | 1.65996 | 1.32397 | 81.3996 | 21.1448 | 5.04473 | 137.234 | 0.796875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.78363 | 1.701 |
| cpu_ms | 1.57743 | 1.38612 |
| minstructions | 1.79226 | 1.6709 |
| peak_rss_mib | 12.6241 | 12.6011 |
| work_rss_mib | 0.348624 | 0.46789 |
