---
schema: sanguine-bench/v1
case: sparse_ExtraTreeRegressor
module: tree
features: tree.ExtraTreeRegressor
workload: 20000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 187
heap_bytes_per_run: 39133088
---

# sparse_ExtraTreeRegressor

20000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 6 | 52.2189 | 51.924 | 59.3838 | 56.1631 | 105.051 | 755.687 | 220.894 | 63.7656 | 25.5938 |
| sklearn | 5 | 91.036 | 89.129 | 93.4584 | 82.3922 | 90.6357 | 1096.09 | 341.326 | 173.703 | 0.28125 |
| sklearn_1t | 5 | 89.6943 | 88.561 | 91.0962 | 81.9305 | 91.3064 | 1092.78 | 339.973 | 173.797 | 0.34375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.74335 | 1.71766 |
| cpu_ms | 1.46701 | 1.45879 |
| minstructions | 1.45046 | 1.44608 |
| peak_rss_mib | 2.72409 | 2.72556 |
| work_rss_mib | 0.010989 | 0.013431 |
