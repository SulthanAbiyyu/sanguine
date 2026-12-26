---
schema: sanguine-bench/v1
case: SelectorMixin
module: feature_selection
features: feature_selection.SelectorMixin
workload: Takes 34 of 100 columns out of 20000 rows and puts them back
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-14
max_abs_error: 4.44e-16
max_rel_error: 3.33e-16
heap_allocs_per_run: 16
heap_bytes_per_run: 21442432
---

# SelectorMixin

Takes 34 of 100 columns out of 20000 rows and puts them back

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 214 | 1.39475 | 1.36525 | 1.47125 | 1.41215 | 100.419 | 32.187 | 5.69851 | 57.7969 | 35.9531 |
| sklearn | 148 | 2.01533 | 1.96263 | 2.15762 | 1.73513 | 85.2376 | 20.9225 | 7.35778 | 201.719 | 35.7031 |
| sklearn_1t | 148 | 2.00342 | 1.95979 | 2.14958 | 1.62899 | 80.168 | 21.6454 | 7.1659 | 202 | 35.9062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.44494 | 1.4364 |
| cpu_ms | 1.22872 | 1.15355 |
| minstructions | 0.650027 | 0.672488 |
| peak_rss_mib | 3.49013 | 3.495 |
| work_rss_mib | 0.993047 | 0.998696 |
