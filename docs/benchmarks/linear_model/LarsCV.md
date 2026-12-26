---
schema: sanguine-bench/v1
case: LarsCV
module: linear_model
features: linear_model.LarsCV
workload: 5000 rows, 50 columns, 5 splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.44e-14
max_rel_error: 6.51e-15
heap_allocs_per_run: 14548
heap_bytes_per_run: 17132440
---

# LarsCV

5000 rows, 50 columns, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 112 | 2.69031 | 2.6535 | 2.78908 | 2.68842 | 99.5723 | 59.0549 | 9.83613 | 10.8906 | 2.54688 |
| sklearn | 25 | 11.9706 | 11.6852 | 12.4268 | 10.9425 | 91.1726 | 190.778 | 45.2393 | 155.781 | 14.5625 |
| sklearn_1t | 25 | 12.1394 | 11.8901 | 12.4077 | 10.4008 | 85.6717 | 190.975 | 44.3499 | 155.766 | 14.5781 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.44953 | 4.51227 |
| cpu_ms | 4.07024 | 3.86875 |
| minstructions | 3.23052 | 3.23385 |
| peak_rss_mib | 14.3042 | 14.3027 |
| work_rss_mib | 5.71779 | 5.72393 |
