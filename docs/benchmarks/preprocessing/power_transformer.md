---
schema: sanguine-bench/v1
case: power_transformer
module: preprocessing
features: preprocessing.PowerTransformer
workload: 20000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.55e-08
max_rel_error: 1.11e-08
heap_allocs_per_run: 165
heap_bytes_per_run: 10623664
---

# power_transformer

20000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 23 | 13.4015 | 13.3221 | 13.4637 | 13.3548 | 99.669 | 323.62 | 54.0404 | 12.4844 | 4.84375 |
| sklearn | 5 | 93.9285 | 93.5079 | 94.9721 | 85.6037 | 90.954 | 1243.7 | 357.278 | 139.969 | 4.79688 |
| sklearn_1t | 5 | 94.2583 | 93.4557 | 95.19 | 85.459 | 90.701 | 1244.3 | 357.578 | 139.938 | 4.92188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.00878 | 7.03339 |
| cpu_ms | 6.40996 | 6.39913 |
| minstructions | 3.84308 | 3.84494 |
| peak_rss_mib | 11.2115 | 11.209 |
| work_rss_mib | 0.990323 | 1.01613 |
