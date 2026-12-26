---
schema: sanguine-bench/v1
case: safe_sqr
module: utils
features: utils.safe_sqr
workload: 20000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.78e-15
max_rel_error: 7.54e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 1600008
---

# safe_sqr

20000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 4470 | 0.066542 | 0.066208 | 0.07 | 0.0670559 | 100.071 | 1.55327 | 0.270409 | 11.1562 | 3.48438 |
| sklearn | 4516 | 0.06575 | 0.064375 | 0.068792 | 0.0510897 | 77.1393 | 1.41138 | 0.227113 | 136.438 | 1.21875 |
| sklearn_1t | 4531 | 0.065209 | 0.064375 | 0.068792 | 0.0505801 | 76.6337 | 1.41127 | 0.225383 | 136.453 | 1.90625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.988098 | 0.979968 |
| cpu_ms | 0.761896 | 0.754297 |
| minstructions | 0.908652 | 0.908577 |
| peak_rss_mib | 12.2297 | 12.2311 |
| work_rss_mib | 0.349776 | 0.547085 |
