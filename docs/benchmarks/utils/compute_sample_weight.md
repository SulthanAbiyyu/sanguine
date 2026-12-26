---
schema: sanguine-bench/v1
case: compute_sample_weight
module: utils
features: utils.class_weight.compute_sample_weight
workload: 100000 labels, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 25
heap_bytes_per_run: 2101736
---

# compute_sample_weight

100000 labels, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1287 | 0.231958 | 0.229 | 0.241 | 0.232491 | 99.7483 | 5.8483 | 0.938034 | 9.5625 | 1.84375 |
| sklearn | 74 | 4.06442 | 3.91029 | 4.37079 | 3.36404 | 82.14 | 47.0706 | 14.5123 | 135.922 | 1.10938 |
| sklearn_1t | 74 | 4.05058 | 3.95829 | 4.33525 | 3.4078 | 83.1835 | 48.0441 | 14.6938 | 135.922 | 1.14062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 17.5222 | 17.4626 |
| cpu_ms | 14.4696 | 14.6578 |
| minstructions | 8.04859 | 8.21505 |
| peak_rss_mib | 14.2141 | 14.2141 |
| work_rss_mib | 0.601695 | 0.618644 |
