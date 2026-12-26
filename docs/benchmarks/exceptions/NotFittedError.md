---
schema: sanguine-bench/v1
case: NotFittedError
module: exceptions
features: exceptions.NotFittedError
workload: 1000 calls of a scaler that never learned
date: 2026-12-27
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

# NotFittedError

1000 calls of a scaler that never learned

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.004208 | 0.003166 | 0.00425 | 0.0039614 | 99.3463 | 0.0684215 | 0.0158784 | 6.84375 | 0.546875 |
| sklearn | 94 | 3.2359 | 3.12658 | 3.29962 | 2.65157 | 82.3086 | 70.837 | 11.4804 | 154.516 | 0 |
| sklearn_1t | 94 | 3.20937 | 3.13225 | 3.26217 | 2.53227 | 78.9199 | 71.3481 | 11.144 | 154.578 | 0.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 768.987 | 762.684 |
| cpu_ms | 669.351 | 639.236 |
| minstructions | 1035.3 | 1042.77 |
| peak_rss_mib | 22.5776 | 22.5868 |
| work_rss_mib | 0 | 0.0571429 |
