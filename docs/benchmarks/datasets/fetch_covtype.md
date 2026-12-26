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
heap_allocs_per_run: 58
heap_bytes_per_run: 468691996
---

# fetch_covtype

581012 rows, 54 columns, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 7 | 47.1966 | 46.9638 | 51.4659 | 196.428 | 411.307 | 3088.72 | 666.268 | 398.406 | 392.062 |
| sklearn | 5 | 81.9613 | 81.8738 | 82.3213 | 70.7372 | 86.2016 | 999.57 | 301.33 | 380.438 | 0 |
| sklearn_1t | 5 | 82.1909 | 81.8222 | 82.673 | 70.1683 | 85.2869 | 971.376 | 301.284 | 380.484 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.73659 | 1.74146 |
| cpu_ms | 0.360117 | 0.357221 |
| minstructions | 0.32362 | 0.314492 |
| peak_rss_mib | 0.954898 | 0.955016 |
| work_rss_mib | 0 | 0 |
