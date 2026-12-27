---
schema: sanguine-bench/v1
case: sparse_trustworthiness
module: manifold
features: manifold.trustworthiness
workload: 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1037
heap_bytes_per_run: 19954392
---

# sparse_trustworthiness

2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 32 | 9.74292 | 7.96375 | 11.3077 | 72.4957 | 757.151 | 661.96 | 195.752 | 18.9062 | 9.0625 |
| sklearn | 5 | 373.799 | 317.035 | 512.985 | 387.044 | 98.0587 | 1172.9 | 746.923 | 233.188 | 93.2344 |
| sklearn_1t | 5 | 444.549 | 421.478 | 501.063 | 622.827 | 137.243 | 1176.91 | 945.084 | 233.75 | 93.9219 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 38.3663 | 45.6279 |
| cpu_ms | 5.33885 | 8.59122 |
| minstructions | 1.77186 | 1.77792 |
| peak_rss_mib | 12.3339 | 12.3636 |
| work_rss_mib | 10.2879 | 10.3638 |
