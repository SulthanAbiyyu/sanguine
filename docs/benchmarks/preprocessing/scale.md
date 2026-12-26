---
schema: sanguine-bench/v1
case: scale
module: preprocessing
features: preprocessing.scale
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 4.44e-16
max_rel_error: 4.44e-16
heap_allocs_per_run: 10
heap_bytes_per_run: 3201552
---

# scale

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 466 | 0.641584 | 0.628791 | 0.663375 | 0.643752 | 99.8909 | 20.702 | 2.60041 | 15.4688 | 6.29688 |
| sklearn | 103 | 2.91725 | 2.89162 | 2.96096 | 2.39978 | 82.0817 | 63.2761 | 10.4423 | 147.016 | 8.5625 |
| sklearn_1t | 103 | 2.92837 | 2.89929 | 2.98287 | 2.41761 | 82.3164 | 63.3042 | 10.4179 | 147.266 | 9.29688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.54695 | 4.56429 |
| cpu_ms | 3.7278 | 3.75549 |
| minstructions | 3.05652 | 3.05787 |
| peak_rss_mib | 9.50404 | 9.5202 |
| work_rss_mib | 1.3598 | 1.47643 |
