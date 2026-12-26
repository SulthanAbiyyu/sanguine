---
schema: sanguine-bench/v1
case: inplace_swap_row
module: utils
features: utils.sparsefuncs.inplace_swap_row
workload: 100000 rows with 20 values each, 1000 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 14
heap_bytes_per_run: 524392
---

# inplace_swap_row

100000 rows with 20 values each, 1000 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.011917 | 0.011458 | 0.012958 | 0.0122187 | 99.4067 | 0.264155 | 0.0483565 | 53.2656 | 0.34375 |
| sklearn | 528 | 0.554187 | 0.521042 | 0.651583 | 0.494335 | 87.0163 | 4.42715 | 1.95747 | 226.062 | 0 |
| sklearn_1t | 566 | 0.528083 | 0.516042 | 0.543333 | 0.303108 | 57.186 | 4.38878 | 1.47742 | 227.391 | 1.25 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 46.5039 | 44.3135 |
| cpu_ms | 40.4573 | 24.8069 |
| minstructions | 16.7596 | 16.6144 |
| peak_rss_mib | 4.24406 | 4.26899 |
| work_rss_mib | 0 | 3.63636 |
