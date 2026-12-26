---
schema: sanguine-bench/v1
case: RegressorChain
module: multioutput
features: multioutput.RegressorChain
workload: 20000 rows, 20 columns, 8 targets, Ridge
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4.54e-14
max_rel_error: 4.54e-14
heap_allocs_per_run: 343
heap_bytes_per_run: 79399144
---

# RegressorChain

20000 rows, 20 columns, 8 targets, Ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 48 | 6.23588 | 6.15971 | 6.59783 | 6.29416 | 100.206 | 131.723 | 23.4761 | 47.0625 | 36.2812 |
| sklearn | 24 | 12.7721 | 12.3879 | 13.0989 | 10.5996 | 82.9935 | 232.202 | 45.4122 | 193.203 | 35.2188 |
| sklearn_1t | 24 | 12.5657 | 12.4149 | 12.6832 | 10.2652 | 81.561 | 227.27 | 44.3961 | 193.344 | 35.4531 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.04816 | 2.01506 |
| cpu_ms | 1.68404 | 1.6309 |
| minstructions | 1.76281 | 1.72537 |
| peak_rss_mib | 4.10525 | 4.10823 |
| work_rss_mib | 0.970715 | 0.977175 |
