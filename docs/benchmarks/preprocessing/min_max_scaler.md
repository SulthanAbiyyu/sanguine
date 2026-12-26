---
schema: sanguine-bench/v1
case: min_max_scaler
module: preprocessing
features: preprocessing.MinMaxScaler
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 13
heap_bytes_per_run: 3201816
---

# min_max_scaler

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 651 | 0.4585 | 0.452708 | 0.48175 | 0.460977 | 99.9673 | 15.1777 | 1.85572 | 15.5156 | 6.375 |
| sklearn | 360 | 0.828209 | 0.810625 | 0.8585 | 0.729665 | 87.5805 | 19.0681 | 3.1039 | 144.328 | 6.40625 |
| sklearn_1t | 360 | 0.829458 | 0.8135 | 0.862459 | 0.671615 | 80.5584 | 18.9216 | 2.91832 | 144.172 | 6.1875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.80634 | 1.80907 |
| cpu_ms | 1.58287 | 1.45694 |
| minstructions | 1.25633 | 1.24667 |
| peak_rss_mib | 9.30211 | 9.29204 |
| work_rss_mib | 1.0049 | 0.970588 |
