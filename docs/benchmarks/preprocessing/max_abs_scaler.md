---
schema: sanguine-bench/v1
case: max_abs_scaler
module: preprocessing
features: preprocessing.MaxAbsScaler
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 12
heap_bytes_per_run: 3201584
---

# max_abs_scaler

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 669 | 0.447458 | 0.438167 | 0.463125 | 0.448554 | 99.9704 | 14.8353 | 1.80859 | 15.5156 | 6.34375 |
| sklearn | 525 | 0.568209 | 0.557583 | 0.596208 | 0.476144 | 83.2209 | 12.4808 | 2.05359 | 143.875 | 6.03125 |
| sklearn_1t | 525 | 0.568375 | 0.55925 | 0.590625 | 0.466234 | 81.6287 | 12.6154 | 2.0357 | 144.156 | 6.375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.26986 | 1.27023 |
| cpu_ms | 1.06151 | 1.03942 |
| minstructions | 0.84129 | 0.85036 |
| peak_rss_mib | 9.27291 | 9.29104 |
| work_rss_mib | 0.950739 | 1.00493 |
