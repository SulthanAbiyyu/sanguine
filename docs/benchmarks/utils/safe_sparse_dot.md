---
schema: sanguine-bench/v1
case: safe_sparse_dot
module: utils
features: utils.extmath.safe_sparse_dot
workload: 100000 rows with 20 values each, 1000 columns, times 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2
heap_bytes_per_run: 32000016
---

# safe_sparse_dot

100000 rows with 20 values each, 1000 columns, times 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 153 | 1.9415 | 1.90925 | 2.14667 | 15.2158 | 772.397 | 221.852 | 46.4671 | 99.4219 | 46.4844 |
| sklearn | 34 | 9.07848 | 9.03679 | 9.16329 | 8.00737 | 88.203 | 146.465 | 32.026 | 225.656 | 0 |
| sklearn_1t | 34 | 9.0745 | 9.03337 | 9.10304 | 7.0812 | 78.0933 | 146.531 | 31.6898 | 225.703 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.67601 | 4.67396 |
| cpu_ms | 0.526252 | 0.465383 |
| minstructions | 0.660191 | 0.66049 |
| peak_rss_mib | 2.26968 | 2.27016 |
| work_rss_mib | 0 | 0 |
