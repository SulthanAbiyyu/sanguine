---
schema: sanguine-bench/v1
case: fetch_kddcup99_http
module: datasets
features: datasets.fetch_kddcup99
workload: web connections of 494021 rows, 41 columns, mixed, downloaded before; scikit-learn reads its own cache
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-15
max_abs_error: 8.88e-16
max_rel_error: 1.56e-16
heap_allocs_per_run: 2284
heap_bytes_per_run: 376514680
---

# fetch_kddcup99_http

web connections of 494021 rows, 41 columns, mixed, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 9 | 35.5149 | 34.0966 | 45.7449 | 185.797 | 500.238 | 2889.38 | 615.214 | 314.297 | 307.891 |
| sklearn | 5 | 3662.68 | 3644.21 | 3687.02 | 3638.53 | 99.2715 | 86088.1 | 14707 | 2069.53 | 928.219 |
| sklearn_1t | 5 | 3671.01 | 3659.18 | 3678.83 | 3647.95 | 99.4237 | 86080 | 14746.9 | 1760.28 | 619.438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 103.131 | 103.365 |
| cpu_ms | 19.5834 | 19.6341 |
| minstructions | 29.7947 | 29.7918 |
| peak_rss_mib | 6.58464 | 5.6007 |
| work_rss_mib | 3.01477 | 2.01188 |
