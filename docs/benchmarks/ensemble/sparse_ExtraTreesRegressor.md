---
schema: sanguine-bench/v1
case: sparse_ExtraTreesRegressor
module: ensemble
features: ensemble.ExtraTreesRegressor
workload: 5000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 253
heap_bytes_per_run: 19245552
---

# sparse_ExtraTreesRegressor

5000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 714.101 | 697.382 | 760.496 | 6600.93 | 907.942 | 39449.5 | 13501.7 | 34.5 | 20.1719 |
| sklearn | 5 | 4791.7 | 4777.65 | 4939.35 | 4830.86 | 100.167 | 44659.8 | 19348.7 | 148.547 | 1.29688 |
| sklearn_1t | 5 | 4796.56 | 4787.79 | 4821.92 | 4779.53 | 99.5268 | 44693.4 | 19346.3 | 148.562 | 1.64062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.71011 | 6.71693 |
| cpu_ms | 0.731845 | 0.724069 |
| minstructions | 1.13208 | 1.13293 |
| peak_rss_mib | 4.30571 | 4.30616 |
| work_rss_mib | 0.0642912 | 0.0813323 |
