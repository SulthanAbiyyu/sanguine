---
schema: sanguine-bench/v1
case: NMF
module: decomposition
features: decomposition.NMF
workload: 5000 rows, 200 columns, 10 parts, up to 50 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.09e-11
max_rel_error: 1.83e-15
heap_allocs_per_run: 1884
heap_bytes_per_run: 89699024
---

# NMF

5000 rows, 200 columns, 10 parts, up to 50 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 16 | 18.9558 | 18.1628 | 19.284 | 26.6621 | 141.616 | 383.314 | 98.8079 | 35.8594 | 6.4375 |
| sklearn | 12 | 26.4582 | 26.3403 | 26.9355 | 26.593 | 100.141 | 482.24 | 104.605 | 163.406 | 2.48438 |
| sklearn_1t | 12 | 26.69 | 26.4195 | 27.7117 | 23.4818 | 87.5161 | 461.008 | 94.8422 | 162.797 | 1.9375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.39579 | 1.40802 |
| cpu_ms | 0.99741 | 0.880719 |
| minstructions | 1.25808 | 1.20269 |
| peak_rss_mib | 4.55686 | 4.53987 |
| work_rss_mib | 0.385922 | 0.300971 |
