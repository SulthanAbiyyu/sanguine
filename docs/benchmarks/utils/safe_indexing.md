---
schema: sanguine-bench/v1
case: safe_indexing
module: utils
features: utils.safe_indexing
workload: 50000 of 100000 rows, 10 columns, in random order
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 3.33e-16
max_rel_error: 3.33e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 4000008
---

# safe_indexing

50000 of 100000 rows, 10 columns, in random order

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2133 | 0.138375 | 0.124834 | 0.157625 | 0.1407 | 100.134 | 3.45717 | 0.549365 | 22.4688 | 7.98438 |
| sklearn | 947 | 0.314 | 0.291833 | 0.333833 | 0.242341 | 76.572 | 7.60734 | 1.08773 | 169.5 | 7.65625 |
| sklearn_1t | 964 | 0.307833 | 0.291459 | 0.3325 | 0.233654 | 75.0935 | 7.50166 | 1.04729 | 169.531 | 7.6875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.2692 | 2.22463 |
| cpu_ms | 1.7224 | 1.66066 |
| minstructions | 2.20045 | 2.16989 |
| peak_rss_mib | 7.54381 | 7.5452 |
| work_rss_mib | 0.958904 | 0.962818 |
