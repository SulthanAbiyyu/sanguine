---
schema: sanguine-bench/v1
case: KNNImputer
module: impute
features: impute.KNNImputer
workload: 5000 rows, 20 columns, a tenth missing
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.64e-15
max_rel_error: 1.64e-15
heap_allocs_per_run: 3244
heap_bytes_per_run: 4884712
---

# KNNImputer

5000 rows, 20 columns, a tenth missing

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 26.1625 | 25.6734 | 26.5685 | 255.905 | 978.174 | 4373.58 | 758.733 | 12.125 | 4.20312 |
| sklearn | 5 | 462.247 | 459.306 | 466.029 | 471.845 | 102.004 | 2971.9 | 1870.68 | 619.547 | 467.766 |
| sklearn_1t | 5 | 465.198 | 462.02 | 482.138 | 458.055 | 97.9572 | 2985.74 | 1857.17 | 619 | 467.188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 17.6683 | 17.7811 |
| cpu_ms | 1.84383 | 1.78994 |
| minstructions | 0.679513 | 0.682677 |
| peak_rss_mib | 51.0966 | 51.0515 |
| work_rss_mib | 111.29 | 111.152 |
