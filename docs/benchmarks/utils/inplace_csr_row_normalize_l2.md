---
schema: sanguine-bench/v1
case: inplace_csr_row_normalize_l2
module: utils
features: utils.sparsefuncs_fast.inplace_csr_row_normalize_l2
workload: 100000 rows with 20 values each, 1000 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 15
heap_bytes_per_run: 1324400
---

# inplace_csr_row_normalize_l2

100000 rows with 20 values each, 1000 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 775 | 0.386875 | 0.335958 | 0.418708 | 2.28672 | 590.861 | 41.0451 | 7.43057 | 54.7188 | 1.78125 |
| sklearn | 258 | 1.16642 | 1.11471 | 1.19425 | 0.937429 | 80.6414 | 23.7322 | 4.02181 | 225.547 | 0 |
| sklearn_1t | 262 | 1.14229 | 1.11483 | 1.18188 | 0.881567 | 77.0102 | 23.9087 | 3.89772 | 225.703 | 0.046875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.01497 | 2.95261 |
| cpu_ms | 0.409945 | 0.385517 |
| minstructions | 0.578198 | 0.582498 |
| peak_rss_mib | 4.12193 | 4.12479 |
| work_rss_mib | 0 | 0.0263158 |
