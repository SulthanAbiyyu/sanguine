---
schema: sanguine-bench/v1
case: RationalQuadratic
module: gaussian_process
features: gaussian_process.kernels.RationalQuadratic
workload: 1000 rows, 5 columns, the kernel and its gradient summed with weights
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 3.99e-09
max_rel_error: 4.26e-14
heap_allocs_per_run: 58
heap_bytes_per_run: 17440392
---

# RationalQuadratic

1000 rows, 5 columns, the kernel and its gradient summed with weights

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 95 | 3.09867 | 2.69933 | 3.73646 | 21.5545 | 679.716 | 169.386 | 52.5867 | 30.9531 | 16.8594 |
| sklearn | 13 | 21.9322 | 19.7205 | 33.0614 | 0 | 0 | 336.008 | 31.0633 | 242.344 | 79.5625 |
| sklearn_1t | 8 | 42.1866 | 34.529 | 47.5871 | 51.2797 | 122.766 | 329.684 | 117.614 | 243.703 | 80.6406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.07794 | 13.6144 |
| cpu_ms | 0 | 2.37907 |
| minstructions | 1.98368 | 1.94635 |
| peak_rss_mib | 7.82938 | 7.8733 |
| work_rss_mib | 4.71918 | 4.78313 |
