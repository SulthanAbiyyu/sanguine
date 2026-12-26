---
schema: sanguine-bench/v1
case: ExpSineSquared
module: gaussian_process
features: gaussian_process.kernels.ExpSineSquared
workload: 1000 rows, 5 columns, the kernel and its gradient summed with weights
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4.05e-09
max_rel_error: 2.2e-14
heap_allocs_per_run: 58
heap_bytes_per_run: 17440392
---

# ExpSineSquared

1000 rows, 5 columns, the kernel and its gradient summed with weights

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 52 | 5.55369 | 4.47617 | 7.87504 | 36.0605 | 611.838 | 236.552 | 71.0927 | 31.1562 | 17.0938 |
| sklearn | 9 | 36.1475 | 35.794 | 37.5138 | 0 | 0 | 288.38 | 0.213942 | 234.172 | 72.9531 |
| sklearn_1t | 9 | 36.0922 | 35.3303 | 37.5291 | 0 | 0 | 277.269 | 0 | 234.156 | 71.5469 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.50875 | 6.49879 |
| cpu_ms | 0 | 0 |
| minstructions | 1.2191 | 1.17213 |
| peak_rss_mib | 7.51605 | 7.51555 |
| work_rss_mib | 4.26782 | 4.18556 |
