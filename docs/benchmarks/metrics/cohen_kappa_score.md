---
schema: sanguine-bench/v1
case: cohen_kappa_score
module: metrics
features: metrics.cohen_kappa_score
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 13
heap_bytes_per_run: 5752
---

# cohen_kappa_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1388 | 0.212791 | 0.212291 | 0.226542 | 0.214688 | 99.3342 | 5.93176 | 0.864955 | 6.3125 | 0.171875 |
| sklearn | 279 | 1.05621 | 1.04375 | 1.15654 | 0.767579 | 71.3211 | 23.1234 | 3.4488 | 134.875 | 0 |
| sklearn_1t | 256 | 1.06821 | 1.03996 | 1.65646 | 0.852696 | 72.6486 | 23.2096 | 3.67104 | 135.938 | 0.546875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.9636 | 5.01999 |
| cpu_ms | 3.57532 | 3.97179 |
| minstructions | 3.89824 | 3.91278 |
| peak_rss_mib | 21.3663 | 21.5347 |
| work_rss_mib | 0 | 3.18182 |
