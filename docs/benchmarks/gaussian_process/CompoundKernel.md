---
schema: sanguine-bench/v1
case: CompoundKernel
module: gaussian_process
features: gaussian_process.kernels.CompoundKernel
workload: 1000 rows, 5 columns, two kernels
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 3.33e-16
max_rel_error: 3.33e-16
heap_allocs_per_run: 51
heap_bytes_per_run: 73167848
---

# CompoundKernel

1000 rows, 5 columns, two kernels

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 97 | 3.096 | 2.55904 | 3.79642 | 13.3595 | 427.838 | 104.521 | 29.607 | 38.7031 | 32.2188 |
| sklearn | 40 | 7.85458 | 6.55392 | 8.72096 | 0 | 0 | 125.574 | 19.9243 | 203.719 | 42.2656 |
| sklearn_1t | 41 | 7.33138 | 7.07458 | 7.89371 | 0 | 0 | 125.105 | 19.9291 | 203.688 | 42.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.53701 | 2.36802 |
| cpu_ms | 0 | 0 |
| minstructions | 1.20143 | 1.19694 |
| peak_rss_mib | 5.26363 | 5.26282 |
| work_rss_mib | 1.31183 | 1.30553 |
