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
heap_allocs_per_run: 35985
heap_bytes_per_run: 1138576880
---

# GaussianProcessClassifier

300 rows, 4 columns, 3 classes, fits 2 numbers of the kernel for each, then predicts chances

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 135.682 | 134.826 | 144.572 | 177.203 | 128.346 | 2010.49 | 614.495 | 19.5 | 12.8438 |
| sklearn | 5 | 214.577 | 207.966 | 239.931 | 170.333 | 77.8404 | 3010.68 | 699.968 | 153.469 | 15.4531 |
| sklearn_1t | 5 | 208.503 | 207.405 | 214.209 | 164.055 | 78.0892 | 3007.73 | 683.468 | 153.516 | 15.3281 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.58147 | 1.53671 |
| cpu_ms | 0.96123 | 0.925803 |
| minstructions | 1.49748 | 1.49602 |
| peak_rss_mib | 7.87019 | 7.8726 |
| work_rss_mib | 1.20316 | 1.19343 |
