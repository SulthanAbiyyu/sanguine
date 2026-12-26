---
schema: sanguine-bench/v1
case: chi2
module: feature_selection
features: feature_selection.chi2
workload: 20000 rows, 100 columns, 4 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-07
max_abs_error: 2e-12
max_rel_error: 4.99e-13
heap_allocs_per_run: 24
heap_bytes_per_run: 98224
---

# chi2

20000 rows, 100 columns, 4 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 296 | 1.02827 | 0.925125 | 1.07079 | 1.31229 | 129.145 | 28.3308 | 4.66181 | 22.7656 | 0.859375 |
| sklearn | 141 | 2.12308 | 2.0915 | 2.17263 | 1.73235 | 81.3103 | 42.3539 | 7.2131 | 182.281 | 2.15625 |
| sklearn_1t | 140 | 2.13725 | 2.091 | 2.22433 | 1.64252 | 76.5781 | 42.2835 | 7.34769 | 182.266 | 2.20312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.06471 | 2.07849 |
| cpu_ms | 1.3201 | 1.25165 |
| minstructions | 1.49498 | 1.49249 |
| peak_rss_mib | 8.00686 | 8.00618 |
| work_rss_mib | 2.50909 | 2.56364 |
