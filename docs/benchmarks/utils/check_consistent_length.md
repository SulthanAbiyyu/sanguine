---
schema: sanguine-bench/v1
case: check_consistent_length
module: utils
features: utils.check_consistent_length
workload: three inputs, 1000 times
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# check_consistent_length

three inputs, 1000 times

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.00025 | 0.000208 | 0.000292 | 0.000141786 | 52.6644 | 0.0063622 | 0.000848854 | 45.0781 | 0.546875 |
| sklearn | 185 | 1.61496 | 1.578 | 1.71821 | 1.16146 | 71.3454 | 40.1305 | 5.26174 | 187.406 | 0 |
| sklearn_1t | 188 | 1.59938 | 1.55937 | 1.62954 | 1.3336 | 83.4669 | 40.4679 | 5.61604 | 187 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6459.84 | 6397.5 |
| cpu_ms | 8191.63 | 9405.76 |
| minstructions | 6307.64 | 6360.67 |
| peak_rss_mib | 4.15737 | 4.14835 |
| work_rss_mib | 0 | 0 |
