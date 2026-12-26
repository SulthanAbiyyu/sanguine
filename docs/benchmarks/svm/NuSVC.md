---
schema: sanguine-bench/v1
case: NuSVC
module: svm
features: svm.NuSVC
workload: 4000 rows, 10 columns, three classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2477
heap_bytes_per_run: 55561273
---

# NuSVC

4000 rows, 10 columns, three classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10 | 31.4311 | 30.666 | 33.2822 | 129.614 | 410.749 | 2211.84 | 464.633 | 156.734 | 149.922 |
| sklearn | 5 | 428.936 | 426.137 | 435.217 | 424.934 | 98.7672 | 12660.8 | 1717.73 | 181.453 | 27.5156 |
| sklearn_1t | 5 | 426.286 | 424.807 | 429.401 | 417.643 | 97.8191 | 12645.9 | 1700.93 | 181.141 | 27.0781 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 13.6469 | 13.5625 |
| cpu_ms | 3.27846 | 3.22221 |
| minstructions | 5.72412 | 5.71734 |
| peak_rss_mib | 1.15771 | 1.15572 |
| work_rss_mib | 0.183533 | 0.180615 |
