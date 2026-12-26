---
schema: sanguine-bench/v1
case: load_breast_cancer
module: datasets
features: datasets.load_breast_cancer
workload: 569 rows, 30 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 27
heap_bytes_per_run: 814816
---

# load_breast_cancer

569 rows, 30 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2754 | 0.107833 | 0.107083 | 0.112958 | 0.108689 | 99.8264 | 2.72322 | 0.438908 | 7.21875 | 1.03125 |
| sklearn | 180 | 1.66506 | 1.64621 | 1.70521 | 1.46048 | 87.4589 | 38.8341 | 6.2434 | 149.828 | 0 |
| sklearn_1t | 179 | 1.67621 | 1.65488 | 1.6975 | 1.32869 | 79.1293 | 38.3039 | 5.91429 | 149.859 | 0.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 15.4411 | 15.5445 |
| cpu_ms | 13.4372 | 12.2247 |
| minstructions | 14.2604 | 14.0657 |
| peak_rss_mib | 20.7554 | 20.7597 |
| work_rss_mib | 0 | 0.0606061 |
