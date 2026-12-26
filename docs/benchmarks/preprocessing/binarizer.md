---
schema: sanguine-bench/v1
case: binarizer
module: preprocessing
features: preprocessing.Binarizer
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 18
heap_bytes_per_run: 8388744
---

# binarizer

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1211 | 0.245625 | 0.24275 | 0.257792 | 0.247176 | 99.7503 | 8.22876 | 0.999775 | 18.75 | 9.60938 |
| sklearn | 116 | 2.59565 | 2.53896 | 2.74713 | 2.22081 | 85.1877 | 25.411 | 9.51676 | 144.328 | 5.9375 |
| sklearn_1t | 116 | 2.5811 | 2.53979 | 2.74508 | 2.00066 | 76.8372 | 26.2559 | 9.01452 | 144.109 | 5.98438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.5675 | 10.5083 |
| cpu_ms | 8.98475 | 8.09407 |
| minstructions | 3.08807 | 3.19075 |
| peak_rss_mib | 7.6975 | 7.68583 |
| work_rss_mib | 0.617886 | 0.622764 |
