---
schema: sanguine-bench/v1
case: validation_curve
module: model_selection
features: model_selection.validation_curve
workload: 20000 rows, 20 columns, 5 splits, ridge
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 604
heap_bytes_per_run: 25042648
---

# validation_curve

20000 rows, 20 columns, 5 splits, ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 38 | 8.08148 | 8.04179 | 8.12129 | 8.07805 | 99.9282 | 223.322 | 29.4328 | 13.1719 | 3.6875 |
| sklearn | 16 | 19.0061 | 18.7649 | 19.5302 | 14.8928 | 78.142 | 341.496 | 64.262 | 148.438 | 5.1875 |
| sklearn_1t | 16 | 19.0324 | 18.7573 | 19.4553 | 14.5626 | 76.4465 | 336.316 | 63.1425 | 148.25 | 4.90625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.35182 | 2.35506 |
| cpu_ms | 1.84361 | 1.80274 |
| minstructions | 1.52916 | 1.50597 |
| peak_rss_mib | 11.2693 | 11.255 |
| work_rss_mib | 1.40678 | 1.33051 |
