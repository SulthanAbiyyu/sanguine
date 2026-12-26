---
schema: sanguine-bench/v1
case: GaussianProcessClassifier
module: gaussian_process
features: gaussian_process.GaussianProcessClassifier
workload: 300 rows, 4 columns, 3 classes, fits 2 numbers of the kernel for each, then predicts chances
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 3.67e-10
max_rel_error: 3.67e-10
heap_allocs_per_run: 34893
heap_bytes_per_run: 1129645216
---

# GaussianProcessClassifier

300 rows, 4 columns, 3 classes, fits 2 numbers of the kernel for each, then predicts chances

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 208.711 | 202.004 | 231.131 | 279.88 | 132.133 | 1840.38 | 595.04 | 18.2969 | 11.9219 |
| sklearn | 5 | 282.556 | 279.427 | 320.185 | 138.493 | 47.586 | 3027.1 | 785.956 | 164.453 | 10.4531 |
| sklearn_1t | 5 | 284.839 | 270.482 | 292.296 | 123.159 | 43.7319 | 3024.41 | 785.056 | 164.266 | 10.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.35381 | 1.36475 |
| cpu_ms | 0.494829 | 0.440043 |
| minstructions | 1.64482 | 1.64336 |
| peak_rss_mib | 8.98804 | 8.9778 |
| work_rss_mib | 0.876802 | 0.844037 |
