---
schema: sanguine-bench/v1
case: check_scalar
module: utils
features: utils.check_scalar
workload: 1000 numbers, one at a time
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 9
heap_bytes_per_run: 16448
---

# check_scalar

1000 numbers, one at a time

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.001125 | 0.001042 | 0.001208 | 0.00109139 | 94.6686 | 0.0249075 | 0.00449997 | 6.98438 | 0.734375 |
| sklearn | 2136 | 0.137375 | 0.131708 | 0.149042 | 0.101583 | 72.4394 | 3.97139 | 0.438347 | 150.031 | 0 |
| sklearn_1t | 2194 | 0.134083 | 0.130709 | 0.145083 | 0.154759 | 113.337 | 3.94601 | 0.583519 | 150.75 | 0.640625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 122.111 | 119.185 |
| cpu_ms | 93.0763 | 141.799 |
| minstructions | 159.445 | 158.426 |
| peak_rss_mib | 21.481 | 21.5839 |
| work_rss_mib | 0 | 0.87234 |
