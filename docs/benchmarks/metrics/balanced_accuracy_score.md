---
schema: sanguine-bench/v1
case: balanced_accuracy_score
module: metrics
features: metrics.balanced_accuracy_score
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 15
heap_bytes_per_run: 5936
---

# balanced_accuracy_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1328 | 0.213 | 0.212417 | 0.293791 | 0.22428 | 99.2435 | 5.93179 | 0.881055 | 6.3125 | 0.1875 |
| sklearn | 287 | 1.03967 | 1.03192 | 1.11175 | 0.881799 | 84.1563 | 22.6717 | 3.80115 | 135.172 | 0.15625 |
| sklearn_1t | 277 | 1.0555 | 1.03504 | 1.23908 | 1.18654 | 109.492 | 22.9218 | 4.63323 | 135.531 | 0.5625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.88107 | 4.9554 |
| cpu_ms | 3.93169 | 5.29042 |
| minstructions | 3.82206 | 3.86423 |
| peak_rss_mib | 21.4134 | 21.4703 |
| work_rss_mib | 0.833333 | 3 |
