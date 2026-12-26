---
schema: sanguine-bench/v1
case: make_regression
module: datasets
features: datasets.make_regression
workload: 100000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.42e-13
max_rel_error: 7.35e-15
heap_allocs_per_run: 48
heap_bytes_per_run: 37801504
---

# make_regression

100000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 21 | 14.4236 | 14.1897 | 14.9563 | 14.541 | 100.317 | 237.883 | 58.6262 | 40.3438 | 34.2188 |
| sklearn | 12 | 25.7115 | 25.2785 | 26.598 | 20.3985 | 79.0404 | 317.088 | 90.0603 | 174.109 | 28.9219 |
| sklearn_1t | 12 | 25.813 | 25.2868 | 26.9155 | 20.2168 | 78.1203 | 311.701 | 88.6809 | 174.281 | 29.25 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.7826 | 1.78964 |
| cpu_ms | 1.40282 | 1.39032 |
| minstructions | 1.33296 | 1.31031 |
| peak_rss_mib | 4.31565 | 4.31991 |
| work_rss_mib | 0.845205 | 0.854795 |
