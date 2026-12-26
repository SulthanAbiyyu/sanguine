---
schema: sanguine-bench/v1
case: NuSVR
module: svm
features: svm.NuSVR
workload: 4000 rows, 10 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.01
max_abs_error: 0.000472
max_rel_error: 0.000472
heap_allocs_per_run: 3829
heap_bytes_per_run: 105179144
---

# NuSVR

4000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 131.606 | 131.308 | 131.774 | 170.456 | 129.561 | 3018.54 | 653.705 | 103.281 | 96.4531 |
| sklearn | 5 | 486.281 | 482.227 | 508.324 | 472.042 | 96.3983 | 12873 | 1921.11 | 198.938 | 44.6094 |
| sklearn_1t | 5 | 467.64 | 465.322 | 468.7 | 454.15 | 97.2477 | 12215.1 | 1852.9 | 198.812 | 44.8125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.69499 | 3.55334 |
| cpu_ms | 2.76929 | 2.66433 |
| minstructions | 4.26465 | 4.04669 |
| peak_rss_mib | 1.92617 | 1.92496 |
| work_rss_mib | 0.462498 | 0.464604 |
