---
schema: sanguine-bench/v1
case: sparse_PolynomialCountSketch
module: kernel_approximation
features: kernel_approximation.PolynomialCountSketch
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 4.26e-14
max_rel_error: 2.73e-14
heap_allocs_per_run: 195
heap_bytes_per_run: 32640464
---

# sparse_PolynomialCountSketch

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 78 | 3.8699 | 3.5405 | 4.20329 | 27.7407 | 713.295 | 342.411 | 87.7214 | 90.9844 | 46.7031 |
| sklearn | 5 | 978.119 | 966.065 | 1007.76 | 975.268 | 99.285 | 10938.5 | 3892.6 | 320.641 | 138.438 |
| sklearn_1t | 5 | 942.554 | 938.68 | 1011.98 | 953.537 | 99.5388 | 10935.5 | 3834.49 | 320.594 | 138.406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 252.751 | 243.56 |
| cpu_ms | 35.1566 | 34.3732 |
| minstructions | 31.9456 | 31.9369 |
| peak_rss_mib | 3.52413 | 3.52361 |
| work_rss_mib | 2.9642 | 2.96353 |
