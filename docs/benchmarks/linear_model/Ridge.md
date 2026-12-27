---
schema: sanguine-bench/v1
case: Ridge
module: linear_model
features: linear_model.Ridge
workload: 20000 rows, 50 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.92e-13
max_rel_error: 1.55e-13
heap_allocs_per_run: 24
heap_bytes_per_run: 783784
---

# Ridge

20000 rows, 50 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 317 | 0.94 | 0.911333 | 0.986875 | 0.947358 | 100.114 | 18.7888 | 3.38631 | 15.6094 | 1.23438 |
| sklearn | 188 | 1.58688 | 1.56233 | 1.66063 | 1.3847 | 86.4709 | 29.4046 | 5.78447 | 151.125 | 7.8125 |
| sklearn_1t | 187 | 1.57604 | 1.55683 | 1.67896 | 1.28911 | 80.167 | 28.69 | 5.42625 | 151.422 | 8.07812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.68816 | 1.67664 |
| cpu_ms | 1.46164 | 1.36074 |
| minstructions | 1.56501 | 1.52697 |
| peak_rss_mib | 9.68168 | 9.7007 |
| work_rss_mib | 6.32911 | 6.5443 |
