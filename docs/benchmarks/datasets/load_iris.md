---
schema: sanguine-bench/v1
case: load_iris
module: datasets
features: datasets.load_iris
workload: 150 rows, 4 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 20
heap_bytes_per_run: 30416
---

# load_iris

150 rows, 4 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.00325 | 0.003125 | 0.003292 | 0.00323378 | 99.7601 | 0.0809493 | 0.0129956 | 6.89062 | 0.75 |
| sklearn | 1701 | 0.17325 | 0.167667 | 0.187583 | 0.135385 | 76.8318 | 3.57859 | 0.615463 | 149.969 | 0 |
| sklearn_1t | 1690 | 0.175895 | 0.170875 | 0.186958 | 0.139256 | 78.5251 | 3.58992 | 0.629056 | 149.906 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 53.3077 | 54.1217 |
| cpu_ms | 41.866 | 43.063 |
| minstructions | 44.2077 | 44.3477 |
| peak_rss_mib | 21.7642 | 21.7551 |
| work_rss_mib | 0 | 0 |
