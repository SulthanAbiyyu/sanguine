---
schema: sanguine-bench/v1
case: Sum
module: gaussian_process
features: gaussian_process.kernels.Sum
workload: 1000 rows, 5 columns, the kernel and its gradient summed with weights
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 6e-09
max_rel_error: 2.15e-14
heap_allocs_per_run: 601
heap_bytes_per_run: 28776888
---

# Sum

1000 rows, 5 columns, the kernel and its gradient summed with weights

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 115 | 2.59633 | 2.19042 | 3.14208 | 15.2739 | 583.509 | 71.241 | 29.8726 | 40.25 | 26.1562 |
| sklearn | 20 | 15.7389 | 12.5449 | 18.9256 | 28.9355 | 183.614 | 117.269 | 47.0421 | 229.328 | 67 |
| sklearn_1t | 24 | 12.2845 | 10.553 | 16.0267 | 0 | 0 | 118.114 | 19.0064 | 228.125 | 67.4062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.06198 | 4.73146 |
| cpu_ms | 1.89444 | 0 |
| minstructions | 1.64609 | 1.65794 |
| peak_rss_mib | 5.69759 | 5.6677 |
| work_rss_mib | 2.56153 | 2.57706 |
