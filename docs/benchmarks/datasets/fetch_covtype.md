---
schema: sanguine-bench/v1
case: fetch_covtype
module: datasets
features: datasets.fetch_covtype
workload: 581012 rows, 54 columns, downloaded before; scikit-learn reads its own cache
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 60
heap_bytes_per_run: 470527788
---

# fetch_covtype

581012 rows, 54 columns, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 7 | 48.6304 | 48.4191 | 52.03 | 213.309 | 433.454 | 3737.86 | 721.497 | 401.344 | 394.922 |
| sklearn | 5 | 83.0647 | 82.4753 | 84.073 | 75.0248 | 90.3385 | 1010.57 | 316.279 | 380.656 | 0 |
| sklearn_1t | 5 | 83.1287 | 82.68 | 86.2462 | 74.1912 | 88.5252 | 976.162 | 312.099 | 380.672 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.70808 | 1.7094 |
| cpu_ms | 0.351719 | 0.347811 |
| minstructions | 0.27036 | 0.261155 |
| peak_rss_mib | 0.948454 | 0.948493 |
| work_rss_mib | 0 | 0 |
