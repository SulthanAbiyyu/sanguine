---
schema: sanguine-bench/v1
case: sparse_Normalizer
module: preprocessing
features: preprocessing.Normalizer
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 18
heap_bytes_per_run: 41448720
---

# sparse_Normalizer

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 96 | 3.1256 | 3.08367 | 3.28029 | 3.15366 | 100.121 | 70.472 | 12.748 | 133.875 | 19.7188 |
| sklearn | 92 | 3.2745 | 3.23458 | 3.38846 | 3.13771 | 95.4808 | 67.5634 | 12.8266 | 252.547 | 0.078125 |
| sklearn_1t | 92 | 3.27138 | 3.23204 | 3.38125 | 2.96395 | 90.2042 | 68.4059 | 12.4196 | 252.547 | 0.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.04764 | 1.04664 |
| cpu_ms | 0.994942 | 0.939843 |
| minstructions | 0.958727 | 0.970682 |
| peak_rss_mib | 1.88644 | 1.88644 |
| work_rss_mib | 0.00396197 | 0.00158479 |
