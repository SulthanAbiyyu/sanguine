---
schema: sanguine-bench/v1
case: ConstantKernel
module: gaussian_process
features: gaussian_process.kernels.ConstantKernel
workload: 1000 rows against 1000 rows
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 4
heap_bytes_per_run: 8010592
---

# ConstantKernel

1000 rows against 1000 rows

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 3588 | 0.085375 | 0.072167 | 0.088042 | 0.0837258 | 100.179 | 1.81542 | 0.337827 | 14.5469 | 8.10938 |
| sklearn | 2878 | 0.109708 | 0.0685 | 0.114708 | 0.0797965 | 76.6684 | 0.529241 | 0.379998 | 169.531 | 7.65625 |
| sklearn_1t | 3182 | 0.096666 | 0.071625 | 0.1015 | 0.0744744 | 79.1183 | 0.529224 | 0.347615 | 169.609 | 7.79688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.28501 | 1.13225 |
| cpu_ms | 0.953069 | 0.889503 |
| minstructions | 0.291526 | 0.291516 |
| peak_rss_mib | 11.6541 | 11.6595 |
| work_rss_mib | 0.944123 | 0.961464 |
