---
schema: sanguine-bench/v1
case: standard_scaler
module: preprocessing
features: preprocessing.StandardScaler, base.TransformerMixin
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 4.44e-16
max_rel_error: 4.44e-16
heap_allocs_per_run: 10
heap_bytes_per_run: 3201552
---

# standard_scaler

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 508 | 0.590792 | 0.57875 | 0.603 | 0.589167 | 99.6445 | 20.0777 | 2.38737 | 11.2969 | 6.3125 |
| sklearn | 215 | 1.39275 | 1.37608 | 1.41367 | 1.1718 | 83.9895 | 30.9103 | 5.05593 | 142.828 | 6.20312 |
| sklearn_1t | 213 | 1.40496 | 1.38933 | 1.42996 | 1.26291 | 89.6438 | 30.7858 | 5.31777 | 142.688 | 5.95312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.35743 | 2.37809 |
| cpu_ms | 1.9889 | 2.14355 |
| minstructions | 1.53954 | 1.53334 |
| peak_rss_mib | 12.6432 | 12.6307 |
| work_rss_mib | 0.982673 | 0.943069 |
