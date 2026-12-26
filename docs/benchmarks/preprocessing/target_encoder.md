---
schema: sanguine-bench/v1
case: target_encoder
module: preprocessing
features: preprocessing.TargetEncoder
workload: 20000 rows, 10 columns, 50 categories
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 7.11e-15
max_rel_error: 5.52e-15
heap_allocs_per_run: 726
heap_bytes_per_run: 12358968
---

# target_encoder

20000 rows, 10 columns, 50 categories

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 237 | 1.26158 | 1.2555 | 1.29179 | 1.26337 | 99.7949 | 33.1251 | 5.10108 | 13.4688 | 3.10938 |
| sklearn | 19 | 15.6552 | 14.9266 | 17.8804 | 16.7836 | 106.25 | 114.392 | 63.8591 | 140.875 | 4.0625 |
| sklearn_1t | 21 | 14.6449 | 14.2895 | 15.306 | 16.7665 | 114.325 | 118.47 | 66.3621 | 140.969 | 4.25 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 12.4091 | 11.6084 |
| cpu_ms | 13.2847 | 13.2712 |
| minstructions | 3.45334 | 3.57645 |
| peak_rss_mib | 10.4594 | 10.4664 |
| work_rss_mib | 1.30653 | 1.36683 |
