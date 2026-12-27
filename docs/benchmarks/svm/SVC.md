---
schema: sanguine-bench/v1
case: SVC
module: svm
features: svm.SVC
workload: 4000 rows, 10 columns, three classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1455
heap_bytes_per_run: 33262953
---

# SVC

4000 rows, 10 columns, three classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 13 | 23.8873 | 20.2545 | 28.0178 | 92.6609 | 386.333 | 1405.81 | 305.106 | 93 | 86.0156 |
| sklearn | 5 | 326.89 | 321.846 | 331.746 | 323.065 | 98.8476 | 9399.94 | 1257.02 | 162.969 | 25.2812 |
| sklearn_1t | 5 | 319.916 | 315.016 | 339.243 | 314.44 | 97.5601 | 8769.8 | 1249.04 | 162.859 | 25.25 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 13.6847 | 13.3927 |
| cpu_ms | 3.48654 | 3.39345 |
| minstructions | 6.68648 | 6.23825 |
| peak_rss_mib | 1.75235 | 1.75118 |
| work_rss_mib | 0.293915 | 0.293551 |
