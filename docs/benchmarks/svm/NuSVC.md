---
schema: sanguine-bench/v1
case: NuSVC
module: svm
features: svm.NuSVC
workload: 4000 rows, 10 columns, three classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2562
heap_bytes_per_run: 60089985
---

# NuSVC

4000 rows, 10 columns, three classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10 | 32.7066 | 31.9157 | 34.8222 | 128.131 | 387.798 | 2164.79 | 446.737 | 157.094 | 150.109 |
| sklearn | 5 | 420.331 | 415.255 | 425.393 | 415.63 | 99.0139 | 11873.6 | 1642.01 | 180.547 | 42.8281 |
| sklearn_1t | 5 | 441.417 | 429.737 | 451.675 | 434.614 | 98.4652 | 12657.6 | 1721.45 | 180.672 | 43.0781 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 12.8516 | 13.4962 |
| cpu_ms | 3.24379 | 3.39194 |
| minstructions | 5.48489 | 5.84704 |
| peak_rss_mib | 1.14929 | 1.15009 |
| work_rss_mib | 0.285313 | 0.286978 |
