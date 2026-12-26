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
max_abs_error: 1.69e-14
max_rel_error: 6.85e-15
heap_allocs_per_run: 13
heap_bytes_per_run: 3202056
---

# scale

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 703 | 0.425625 | 0.420541 | 0.434708 | 0.425673 | 99.6918 | 15.6878 | 1.7228 | 15.6094 | 6.40625 |
| sklearn | 103 | 2.92604 | 2.91154 | 2.98779 | 2.41981 | 82.325 | 63.2271 | 10.4547 | 150.812 | 9.17188 |
| sklearn_1t | 103 | 2.91792 | 2.90208 | 2.95017 | 2.3691 | 80.9962 | 62.9926 | 10.4341 | 150.797 | 9.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.87469 | 6.85561 |
| cpu_ms | 5.68466 | 5.56553 |
| minstructions | 4.03035 | 4.0154 |
| peak_rss_mib | 9.66166 | 9.66066 |
| work_rss_mib | 1.43171 | 1.40976 |
