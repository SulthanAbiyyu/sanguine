---
schema: sanguine-bench/v1
case: min_pos
module: utils
features: utils.arrayfuncs.min_pos
workload: 20000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# min_pos

20000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.0255 | 0.025333 | 0.025958 | 0.0255812 | 99.6629 | 0.788406 | 0.103453 | 7.89062 | 0.234375 |
| sklearn | 1002 | 0.297375 | 0.29725 | 0.307416 | 0.24635 | 82.3052 | 1.32594 | 1.06218 | 134.281 | 0.078125 |
| sklearn_1t | 1003 | 0.297375 | 0.27225 | 0.307875 | 0.243819 | 81.5526 | 1.35998 | 1.05385 | 134.391 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 11.6618 | 11.6618 |
| cpu_ms | 9.6301 | 9.53115 |
| minstructions | 1.68179 | 1.72498 |
| peak_rss_mib | 17.0178 | 17.0317 |
| work_rss_mib | 0.333333 | 0 |
