---
schema: sanguine-bench/v1
case: sparse_safe_sqr
module: utils
features: utils.safe_sqr
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 3
heap_bytes_per_run: 40400032
---

# sparse_safe_sqr

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 240 | 1.22369 | 1.05092 | 1.50358 | 1.21995 | 97.5903 | 18.3125 | 4.88335 | 133.375 | 19.1719 |
| sklearn | 204 | 1.43652 | 1.32442 | 1.69938 | 1.33691 | 90.8997 | 20.874 | 5.54578 | 252.812 | 0.140625 |
| sklearn_1t | 189 | 1.55317 | 1.31654 | 1.95671 | 1.34849 | 84.9117 | 20.8075 | 5.64679 | 252.484 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.17393 | 1.26925 |
| cpu_ms | 1.09587 | 1.10536 |
| minstructions | 1.13988 | 1.13624 |
| peak_rss_mib | 1.8955 | 1.89304 |
| work_rss_mib | 0.00733496 | 0 |
