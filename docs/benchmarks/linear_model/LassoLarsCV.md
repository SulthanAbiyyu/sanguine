---
schema: sanguine-bench/v1
case: LassoLarsCV
module: linear_model
features: linear_model.LassoLarsCV
workload: 5000 rows, 50 columns, 5 splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.44e-14
max_rel_error: 6.51e-15
heap_allocs_per_run: 14549
heap_bytes_per_run: 17132960
---

# LassoLarsCV

5000 rows, 50 columns, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 112 | 2.69296 | 2.64767 | 2.75483 | 2.68991 | 99.717 | 59.0615 | 9.81213 | 10.9062 | 2.60938 |
| sklearn | 25 | 12.1378 | 11.9174 | 12.3929 | 10.4233 | 85.9061 | 192.902 | 44.5686 | 155.656 | 14.6094 |
| sklearn_1t | 25 | 12.1909 | 11.9859 | 12.4962 | 10.1635 | 83.0922 | 190.81 | 43.67 | 155.719 | 14.4375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.50723 | 4.52696 |
| cpu_ms | 3.87496 | 3.77839 |
| minstructions | 3.26612 | 3.23069 |
| peak_rss_mib | 14.2722 | 14.2779 |
| work_rss_mib | 5.5988 | 5.53293 |
