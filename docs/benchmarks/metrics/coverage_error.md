---
schema: sanguine-bench/v1
case: coverage_error
module: metrics
features: metrics.coverage_error
workload: 5000 samples with 20 labels
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# coverage_error

5000 samples with 20 labels

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 416 | 0.714729 | 0.693167 | 0.784917 | 0.720269 | 99.7896 | 6.41313 | 2.89047 | 4.17188 | 0.046875 |
| sklearn | 467 | 0.622667 | 0.608208 | 0.701208 | 0.626906 | 97.5972 | 14.8474 | 2.55693 | 134.312 | 0.359375 |
| sklearn_1t | 471 | 0.623542 | 0.611041 | 0.697583 | 0.514837 | 80.8428 | 14.9442 | 2.23615 | 133.703 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.871193 | 0.872417 |
| cpu_ms | 0.870378 | 0.714785 |
| minstructions | 2.31516 | 2.33026 |
| peak_rss_mib | 32.1948 | 32.0487 |
| work_rss_mib | 7.66667 | 0 |
