---
schema: sanguine-bench/v1
case: inplace_csr_row_normalize_l1
module: utils
features: utils.sparsefuncs_fast.inplace_csr_row_normalize_l1
workload: 100000 rows with 20 values each, 1000 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.78e-17
max_rel_error: 2.78e-17
heap_allocs_per_run: 15
heap_bytes_per_run: 1324400
---

# inplace_csr_row_normalize_l1

100000 rows with 20 values each, 1000 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 781 | 0.385125 | 0.330917 | 0.403583 | 2.2872 | 595.357 | 41.5434 | 7.4633 | 54.625 | 1.67188 |
| sklearn | 261 | 1.16358 | 1.114 | 1.201 | 0.987023 | 85.755 | 25.965 | 4.11157 | 225.703 | 0 |
| sklearn_1t | 257 | 1.16654 | 1.13888 | 1.19988 | 0.923965 | 78.9468 | 25.7959 | 4.083 | 225.781 | 0.15625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.02131 | 3.029 |
| cpu_ms | 0.431541 | 0.403971 |
| minstructions | 0.625009 | 0.620939 |
| peak_rss_mib | 4.13186 | 4.1333 |
| work_rss_mib | 0 | 0.0934579 |
