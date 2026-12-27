---
schema: sanguine-bench/v1
case: sparse_CalibratedClassifierCV
module: calibration
features: calibration.CalibratedClassifierCV
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 2.33e-06
max_rel_error: 2.33e-06
heap_allocs_per_run: 122202
heap_bytes_per_run: 156942905
---

# sparse_CalibratedClassifierCV

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 6 | 52.4749 | 52.0403 | 56.0474 | 53.1447 | 99.7272 | 1132.57 | 211.458 | 51.2969 | 7.01562 |
| sklearn | 5 | 73.9593 | 73.7825 | 74.4612 | 66.5445 | 89.9048 | 1266.63 | 270.41 | 195.078 | 12.5 |
| sklearn_1t | 5 | 73.8968 | 73.1097 | 74.7653 | 64.9797 | 87.943 | 1245.22 | 264.076 | 194.938 | 12.3125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.40942 | 1.40823 |
| cpu_ms | 1.25214 | 1.22269 |
| minstructions | 1.11836 | 1.09946 |
| peak_rss_mib | 3.80292 | 3.80018 |
| work_rss_mib | 1.78174 | 1.75501 |
