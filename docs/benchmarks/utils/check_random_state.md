---
schema: sanguine-bench/v1
case: check_random_state
module: utils
features: utils.check_random_state
workload: 1000 generators from a seed, one number of each
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 4009
heap_bytes_per_run: 5664448
---

# check_random_state

1000 generators from a seed, one number of each

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 230 | 1.3034 | 1.29671 | 1.33475 | 1.30247 | 99.6422 | 12.5272 | 5.26164 | 6.57812 | 0.28125 |
| sklearn | 7 | 49.8043 | 49.5186 | 49.9291 | 39.1814 | 78.7417 | 1235.64 | 170.923 | 154.531 | 0 |
| sklearn_1t | 6 | 50.3049 | 49.9001 | 50.4936 | 37.8593 | 75.3292 | 1216.37 | 167.489 | 154.578 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 38.2112 | 38.5952 |
| cpu_ms | 30.0823 | 29.0673 |
| minstructions | 98.6361 | 97.0983 |
| peak_rss_mib | 23.4917 | 23.4988 |
| work_rss_mib | 0 | 0 |
