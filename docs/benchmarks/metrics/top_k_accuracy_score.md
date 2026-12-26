---
schema: sanguine-bench/v1
case: top_k_accuracy_score
module: metrics
features: metrics.top_k_accuracy_score
workload: 20000 samples, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 6
heap_bytes_per_run: 84300
---

# top_k_accuracy_score

20000 samples, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2977 | 0.098584 | 0.098375 | 0.1045 | 0.100361 | 99.6095 | 2.84581 | 0.401415 | 3.09375 | 0.296875 |
| sklearn | 254 | 1.17037 | 1.13296 | 1.29296 | 0.981161 | 82.8635 | 18.3207 | 4.24169 | 135.156 | 0.015625 |
| sklearn_1t | 254 | 1.17702 | 1.13512 | 1.23821 | 1.01947 | 86.3119 | 18.5129 | 4.37906 | 135.5 | 0.515625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 11.8719 | 11.9393 |
| cpu_ms | 9.77628 | 10.158 |
| minstructions | 6.43778 | 6.50532 |
| peak_rss_mib | 43.6869 | 43.798 |
| work_rss_mib | 0.0526316 | 1.73684 |
