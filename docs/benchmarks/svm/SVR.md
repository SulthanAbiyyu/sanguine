---
schema: sanguine-bench/v1
case: SVR
module: svm
features: svm.SVR
workload: 4000 rows, 10 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.01
max_abs_error: 0.000736
max_rel_error: 0.000736
heap_allocs_per_run: 4097
heap_bytes_per_run: 116867008
---

# SVR

4000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 116.665 | 116.649 | 117.083 | 164.735 | 141.088 | 2835.22 | 622.999 | 106.281 | 99.4375 |
| sklearn | 5 | 490.551 | 489.87 | 491.732 | 476.322 | 97.0855 | 13168 | 1940.49 | 200.75 | 46.75 |
| sklearn_1t | 5 | 503.957 | 501.355 | 522.45 | 490.938 | 96.6233 | 13992.6 | 1992.44 | 200.922 | 46.8906 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.20479 | 4.31971 |
| cpu_ms | 2.89145 | 2.98017 |
| minstructions | 4.64445 | 4.93528 |
| peak_rss_mib | 1.88886 | 1.89047 |
| work_rss_mib | 0.470145 | 0.471559 |
