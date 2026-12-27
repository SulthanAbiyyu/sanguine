---
schema: sanguine-bench/v1
case: fetch_kddcup99
module: datasets
features: datasets.fetch_kddcup99
workload: 494021 rows, 41 columns, downloaded before; scikit-learn reads its own cache
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1903
heap_bytes_per_run: 381669192
---

# fetch_kddcup99

494021 rows, 41 columns, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 11 | 28.947 | 28.8363 | 29.3197 | 174.005 | 599.619 | 2797.23 | 577.421 | 316.016 | 309.547 |
| sklearn | 5 | 3652.1 | 3636.83 | 3680.66 | 3622.79 | 99.1562 | 85982.6 | 14701.5 | 1834.03 | 540.734 |
| sklearn_1t | 5 | 3628.23 | 3614.29 | 3647.52 | 3591.52 | 98.9034 | 85766.1 | 14586.2 | 1851.3 | 558.078 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 126.165 | 125.34 |
| cpu_ms | 20.82 | 20.6403 |
| minstructions | 30.7385 | 30.6611 |
| peak_rss_mib | 5.80361 | 5.85824 |
| work_rss_mib | 1.74686 | 1.80289 |
