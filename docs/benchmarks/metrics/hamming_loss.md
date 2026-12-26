---
schema: sanguine-bench/v1
case: hamming_loss
module: metrics
features: metrics.hamming_loss
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 5.55e-17
max_rel_error: 5.55e-17
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# hamming_loss

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2627 | 0.114666 | 0.106 | 0.120292 | 0.113465 | 99.3529 | 2.07555 | 0.460408 | 6.21875 | 0.078125 |
| sklearn | 325 | 0.8955 | 0.884125 | 1.00671 | 0.762954 | 82.4789 | 21.1137 | 3.24547 | 136.562 | 1.39062 |
| sklearn_1t | 327 | 0.898333 | 0.887875 | 1.01313 | 0.681634 | 74.1768 | 21.1969 | 3.04649 | 135.156 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.80964 | 7.83434 |
| cpu_ms | 6.72416 | 6.00746 |
| minstructions | 10.1726 | 10.2127 |
| peak_rss_mib | 21.9598 | 21.7337 |
| work_rss_mib | 17.8 | 0 |
