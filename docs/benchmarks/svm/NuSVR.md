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
heap_allocs_per_run: 3819
heap_bytes_per_run: 104886712
---

# NuSVR

4000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 126.847 | 121.635 | 130.516 | 166.844 | 131.809 | 2796.37 | 603.5 | 103.859 | 96.8594 |
| sklearn | 5 | 483.354 | 480.951 | 487.34 | 477.425 | 98.6706 | 12235.4 | 1891.69 | 182.828 | 45.1094 |
| sklearn_1t | 5 | 503.288 | 489.201 | 529.958 | 485.192 | 95.3341 | 12892.3 | 1920.35 | 182.656 | 44.7812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.81052 | 3.96767 |
| cpu_ms | 2.86151 | 2.90807 |
| minstructions | 4.37545 | 4.61037 |
| peak_rss_mib | 1.76034 | 1.75869 |
| work_rss_mib | 0.46572 | 0.462333 |
