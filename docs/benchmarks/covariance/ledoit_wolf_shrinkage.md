---
schema: sanguine-bench/v1
case: ledoit_wolf_shrinkage
module: covariance
features: covariance.ledoit_wolf_shrinkage
workload: 20000 rows, 60 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.73e-18
max_rel_error: 1.73e-18
heap_allocs_per_run: 31
heap_bytes_per_run: 98896
---

# ledoit_wolf_shrinkage

20000 rows, 60 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 449 | 0.672833 | 0.588292 | 0.704291 | 1.21268 | 181.133 | 22.8295 | 3.98529 | 17.1562 | 1.8125 |
| sklearn | 141 | 2.11762 | 2.04542 | 2.22221 | 2.02494 | 95.0479 | 29.595 | 7.78141 | 177.719 | 18.0469 |
| sklearn_1t | 141 | 2.12667 | 2.07421 | 2.19592 | 1.59523 | 74.7849 | 29.3413 | 7.02307 | 177.453 | 17.8125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.14733 | 3.16077 |
| cpu_ms | 1.66981 | 1.31546 |
| minstructions | 1.29635 | 1.28524 |
| peak_rss_mib | 10.3588 | 10.3434 |
| work_rss_mib | 9.9569 | 9.82759 |
