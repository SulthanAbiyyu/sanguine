---
schema: sanguine-bench/v1
case: EmpiricalCovariance
module: covariance
features: covariance.EmpiricalCovariance
workload: 20000 rows, 60 columns, with distances of all rows
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 7.53e-13
max_rel_error: 1.02e-14
heap_allocs_per_run: 455
heap_bytes_per_run: 20440728
---

# EmpiricalCovariance

20000 rows, 60 columns, with distances of all rows

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 153 | 1.96321 | 1.89146 | 2.07213 | 2.95453 | 150.062 | 41.4531 | 10.5934 | 36.0312 | 20.6562 |
| sklearn | 11 | 27.6822 | 27.5928 | 27.8499 | 23.8094 | 85.9615 | 418.406 | 100.18 | 168.5 | 9.3125 |
| sklearn_1t | 11 | 27.6621 | 27.5838 | 27.8362 | 22.4317 | 81.0174 | 421.077 | 97.4936 | 168.234 | 8.90625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 14.1005 | 14.0903 |
| cpu_ms | 8.05862 | 7.59231 |
| minstructions | 10.0935 | 10.1579 |
| peak_rss_mib | 4.6765 | 4.66912 |
| work_rss_mib | 0.450832 | 0.431165 |
