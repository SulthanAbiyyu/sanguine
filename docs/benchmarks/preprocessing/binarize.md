---
schema: sanguine-bench/v1
case: binarize
module: preprocessing
features: preprocessing.binarize
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 18
heap_bytes_per_run: 8388744
---

# binarize

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1461 | 0.203542 | 0.199875 | 0.215333 | 0.205477 | 100.066 | 6.22771 | 0.827714 | 18.8125 | 9.59375 |
| sklearn | 152 | 1.968 | 1.92562 | 2.06325 | 1.5781 | 79.706 | 19.9148 | 6.87765 | 144.172 | 5.15625 |
| sklearn_1t | 151 | 1.97542 | 1.9255 | 2.11271 | 1.45195 | 72.8738 | 20.0239 | 6.58525 | 144.703 | 6.10938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.66877 | 9.7052 |
| cpu_ms | 7.68018 | 7.06627 |
| minstructions | 3.19777 | 3.2153 |
| peak_rss_mib | 7.66362 | 7.69186 |
| work_rss_mib | 0.537459 | 0.636808 |
