---
schema: sanguine-bench/v1
case: check_symmetric
module: utils
features: utils.validation.check_symmetric
workload: 1000 x 1000, not symmetric
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2
heap_bytes_per_run: 16000016
---

# check_symmetric

1000 x 1000, not symmetric

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 274 | 1.08965 | 1.07871 | 1.12217 | 1.09785 | 100.027 | 24.6949 | 4.44298 | 37.0781 | 23.0938 |
| sklearn | 92 | 3.25065 | 3.16392 | 3.52296 | 2.87481 | 87.2423 | 56.9202 | 12.5005 | 180.953 | 23.7969 |
| sklearn_1t | 94 | 3.20756 | 3.16504 | 3.26804 | 2.65063 | 82.3163 | 58.8204 | 11.803 | 180.859 | 23.875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.98321 | 2.94367 |
| cpu_ms | 2.61857 | 2.41437 |
| minstructions | 2.30494 | 2.38188 |
| peak_rss_mib | 4.88032 | 4.87779 |
| work_rss_mib | 1.03045 | 1.03383 |
