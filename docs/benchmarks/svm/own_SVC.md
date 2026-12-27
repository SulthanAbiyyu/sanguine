---
schema: sanguine-bench/v1
case: own_SVC
module: svm
features: svm.SVC
workload: 4000 rows, 10 columns, three classes, a kernel of the caller
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1380
heap_bytes_per_run: 227839985
---

# own_SVC

4000 rows, 10 columns, three classes, a kernel of the caller

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 66.6706 | 62.0463 | 69.1345 | 400.712 | 610.533 | 7141.28 | 1152.22 | 215.906 | 208.906 |
| sklearn | 5 | 109.306 | 109.232 | 111.448 | 121.039 | 109.9 | 1361 | 436.331 | 404.062 | 266.188 |
| sklearn_1t | 5 | 109.084 | 108.159 | 114.42 | 103.756 | 93.966 | 1361.43 | 420.466 | 407.984 | 270.25 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.6395 | 1.63616 |
| cpu_ms | 0.302059 | 0.258929 |
| minstructions | 0.190583 | 0.190642 |
| peak_rss_mib | 1.87147 | 1.88964 |
| work_rss_mib | 1.2742 | 1.29364 |
