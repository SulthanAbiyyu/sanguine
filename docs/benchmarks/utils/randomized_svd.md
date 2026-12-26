---
schema: sanguine-bench/v1
case: randomized_svd
module: utils
features: utils.extmath.randomized_svd
workload: 2000 rows, 200 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.35e-13
max_rel_error: 2.46e-15
heap_allocs_per_run: 554
heap_bytes_per_run: 16787784
---

# randomized_svd

2000 rows, 200 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 162 | 1.84825 | 1.83512 | 1.87613 | 1.84671 | 99.7148 | 25.4382 | 6.95865 | 14.1875 | 4.96875 |
| sklearn | 105 | 2.87254 | 2.82583 | 2.94037 | 2.39353 | 83.1475 | 35.9812 | 9.05196 | 136.984 | 0.515625 |
| sklearn_1t | 109 | 2.75154 | 2.72025 | 2.80587 | 2.19806 | 79.6978 | 34.8387 | 8.36805 | 137.25 | 0.625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.5542 | 1.48873 |
| cpu_ms | 1.2961 | 1.19026 |
| minstructions | 1.41446 | 1.36954 |
| peak_rss_mib | 9.65529 | 9.67401 |
| work_rss_mib | 0.103774 | 0.125786 |
