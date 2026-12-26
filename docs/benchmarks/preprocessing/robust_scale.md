---
schema: sanguine-bench/v1
case: robust_scale
module: preprocessing
features: preprocessing.robust_scale
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 4.44e-16
max_rel_error: 3.33e-16
heap_allocs_per_run: 10
heap_bytes_per_run: 3361088
---

# robust_scale

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 140 | 2.13623 | 2.11921 | 2.1795 | 2.14032 | 99.8604 | 51.2288 | 8.64275 | 15.5938 | 6.42188 |
| sklearn | 33 | 9.0965 | 8.91392 | 9.24687 | 7.51385 | 82.5856 | 54.7997 | 32.2685 | 144.125 | 6.29688 |
| sklearn_1t | 34 | 9.00615 | 8.82958 | 9.24942 | 8.49717 | 94.2957 | 52.9618 | 34.6354 | 144.391 | 6.4375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.2582 | 4.21591 |
| cpu_ms | 3.51062 | 3.97005 |
| minstructions | 1.06971 | 1.03383 |
| peak_rss_mib | 9.24248 | 9.25952 |
| work_rss_mib | 0.980535 | 1.00243 |
