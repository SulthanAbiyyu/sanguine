---
schema: sanguine-bench/v1
case: sparse_RobustScaler
module: preprocessing
features: preprocessing.RobustScaler
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 51460
heap_bytes_per_run: 154051184
---

# sparse_RobustScaler

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 9 | 34.4255 | 33.3798 | 54.018 | 35.019 | 95.9668 | 612.44 | 137.175 | 133.688 | 19.5469 |
| sklearn | 5 | 784.781 | 773.401 | 802.143 | 770.2 | 98.1607 | 18238.2 | 3071.91 | 271.297 | 20.3281 |
| sklearn_1t | 5 | 787.568 | 773.817 | 827.642 | 792.225 | 99.6077 | 18243.2 | 3114.22 | 271.391 | 20.3906 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 22.7965 | 22.8775 |
| cpu_ms | 21.9938 | 22.6227 |
| minstructions | 29.7796 | 29.7878 |
| peak_rss_mib | 2.02934 | 2.03004 |
| work_rss_mib | 1.03997 | 1.04317 |
