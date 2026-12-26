---
schema: sanguine-bench/v1
case: precision_recall_curve
module: metrics
features: metrics.precision_recall_curve
workload: 50000 binary labels and distinct scores
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 66
heap_bytes_per_run: 6194816
---

# precision_recall_curve

50000 binary labels and distinct scores

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 309 | 0.969292 | 0.961583 | 0.982459 | 0.971316 | 100.014 | 22.7286 | 3.92133 | 6.57812 | 3.60938 |
| sklearn | 70 | 4.28865 | 4.23546 | 4.44038 | 3.43948 | 79.9623 | 37.9932 | 15.1626 | 135.641 | 0.6875 |
| sklearn_1t | 70 | 4.29508 | 4.25075 | 4.45242 | 3.36055 | 77.9127 | 37.4092 | 14.8185 | 135.406 | 0.390625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.42451 | 4.43115 |
| cpu_ms | 3.54105 | 3.45979 |
| minstructions | 1.67161 | 1.64591 |
| peak_rss_mib | 20.62 | 20.5843 |
| work_rss_mib | 0.190476 | 0.108225 |
