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
heap_allocs_per_run: 2386
heap_bytes_per_run: 379874480
---

# fetch_kddcup99

494021 rows, 41 columns, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 11 | 29.1125 | 28.9065 | 29.2576 | 174.93 | 600.936 | 2831.25 | 581.008 | 316.141 | 309.734 |
| sklearn | 5 | 3641.04 | 3629.85 | 3704.59 | 3637.06 | 99.4158 | 86206.6 | 14694.1 | 1830.69 | 537.547 |
| sklearn_1t | 5 | 3659.64 | 3647.69 | 3686.59 | 3633.92 | 99.2105 | 85682.9 | 14731.2 | 1829.38 | 536.141 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 125.068 | 125.706 |
| cpu_ms | 20.7915 | 20.7736 |
| minstructions | 30.4483 | 30.2633 |
| peak_rss_mib | 5.79074 | 5.78659 |
| work_rss_mib | 1.73551 | 1.73097 |
