---
schema: sanguine-bench/v1
case: load_digits
module: datasets
features: datasets.load_digits
workload: 1797 rows, 64 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 35
heap_bytes_per_run: 3053896
---

# load_digits

1797 rows, 64 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 4729 | 0.064625 | 0.059791 | 0.0685 | 0.063174 | 99.6608 | 1.95115 | 0.256016 | 9.48438 | 3.29688 |
| sklearn | 105 | 2.667 | 2.61046 | 3.59383 | 2.46566 | 86.0199 | 60.9823 | 10.1624 | 149.828 | 0 |
| sklearn_1t | 111 | 2.69204 | 2.61958 | 2.81058 | 2.32485 | 85.8661 | 61.5335 | 9.97956 | 150.062 | 0.015625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 41.2689 | 41.6564 |
| cpu_ms | 39.0297 | 36.8007 |
| minstructions | 31.2544 | 31.537 |
| peak_rss_mib | 15.7974 | 15.8221 |
| work_rss_mib | 0 | 0.00473934 |
