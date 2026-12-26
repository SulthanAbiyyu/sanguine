---
schema: sanguine-bench/v1
case: confusion_matrix_at_thresholds
module: metrics
features: metrics.confusion_matrix_at_thresholds
workload: 50000 binary labels and distinct scores
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 82
heap_bytes_per_run: 7643496
---

# confusion_matrix_at_thresholds

50000 binary labels and distinct scores

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 295 | 1.01567 | 1.00617 | 1.03654 | 1.01594 | 99.7457 | 22.2089 | 4.11353 | 6.75 | 3.79688 |
| sklearn | 72 | 4.18873 | 4.16421 | 4.31425 | 3.53147 | 83.9193 | 36.0027 | 15.2855 | 135.391 | 0.328125 |
| sklearn_1t | 72 | 4.18888 | 4.16962 | 4.25737 | 3.95071 | 94.0742 | 36.7293 | 16.6775 | 136.281 | 1.21875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.12412 | 4.12426 |
| cpu_ms | 3.47607 | 3.88874 |
| minstructions | 1.62109 | 1.65381 |
| peak_rss_mib | 20.0579 | 20.1898 |
| work_rss_mib | 0.0864198 | 0.320988 |
