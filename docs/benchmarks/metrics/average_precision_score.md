---
schema: sanguine-bench/v1
case: average_precision_score
module: metrics
features: metrics.average_precision_score
workload: 50000 binary labels and distinct scores
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 5e-15
max_rel_error: 5e-15
heap_allocs_per_run: 50
heap_bytes_per_run: 4346160
---

# average_precision_score

50000 binary labels and distinct scores

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 317 | 0.956333 | 0.915375 | 0.976959 | 0.946176 | 99.7838 | 21.2353 | 3.82915 | 5.29688 | 2.32812 |
| sklearn | 63 | 4.79004 | 4.73329 | 4.98883 | 3.49633 | 72.5955 | 49.4698 | 16.0519 | 135.109 | 0 |
| sklearn_1t | 54 | 5.21127 | 4.7305 | 9.07904 | 4.32853 | 76.5323 | 49.8475 | 18.6224 | 140.5 | 4.92188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.00876 | 5.44922 |
| cpu_ms | 3.69522 | 4.57476 |
| minstructions | 2.3296 | 2.34738 |
| peak_rss_mib | 25.5074 | 26.5251 |
| work_rss_mib | 0 | 2.11409 |
