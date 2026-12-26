---
schema: sanguine-bench/v1
case: det_curve
module: metrics
features: metrics.det_curve
workload: 50000 binary labels and distinct scores
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 94
heap_bytes_per_run: 7492160
---

# det_curve

50000 binary labels and distinct scores

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 246 | 1.12356 | 0.997292 | 1.88383 | 1.17919 | 96.4741 | 23.7448 | 4.45573 | 11.9688 | 8.98438 |
| sklearn | 65 | 4.57796 | 4.41771 | 4.92638 | 1.97936 | 42.8532 | 41.7851 | 12.0779 | 137.797 | 0.5625 |
| sklearn_1t | 63 | 4.83046 | 4.44642 | 5.22479 | 0 | 0 | 42.1879 | 3.96841 | 135.625 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.0745 | 4.29924 |
| cpu_ms | 1.67858 | 0 |
| minstructions | 1.75976 | 1.77672 |
| peak_rss_mib | 11.5131 | 11.3316 |
| work_rss_mib | 0.0626087 | 0 |
