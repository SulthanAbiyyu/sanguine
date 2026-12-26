---
schema: sanguine-bench/v1
case: density
module: utils
features: utils.extmath.density
workload: 20000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# density

20000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.027209 | 0.027166 | 0.028 | 0.0274024 | 99.924 | 1.10057 | 0.110337 | 7.90625 | 0.21875 |
| sklearn | 4543 | 0.065375 | 0.064958 | 0.068709 | 0.0506045 | 76.8541 | 1.52608 | 0.22059 | 135.062 | 0.40625 |
| sklearn_1t | 4556 | 0.065292 | 0.064958 | 0.067916 | 0.0504316 | 76.8132 | 1.53032 | 0.221188 | 134.469 | 0.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.4027 | 2.39965 |
| cpu_ms | 1.84672 | 1.84041 |
| minstructions | 1.38663 | 1.39048 |
| peak_rss_mib | 17.083 | 17.0079 |
| work_rss_mib | 1.85714 | 0.142857 |
