---
schema: sanguine-bench/v1
case: Ridge
module: linear_model
features: linear_model.Ridge
workload: 20000 rows, 50 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.8e-13
max_rel_error: 1.08e-13
heap_allocs_per_run: 24
heap_bytes_per_run: 783784
---

# Ridge

20000 rows, 50 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 247 | 0.955375 | 0.913958 | 2.71488 | 1.05491 | 86.6453 | 19.7423 | 3.6734 | 15.7812 | 1.45312 |
| sklearn | 189 | 1.58337 | 1.56142 | 1.65987 | 1.29628 | 81.3911 | 28.9652 | 5.59176 | 170.875 | 7.6875 |
| sklearn_1t | 189 | 1.58533 | 1.56513 | 1.64383 | 1.25052 | 78.4314 | 28.0732 | 5.46293 | 170.812 | 7.85938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.65733 | 1.65938 |
| cpu_ms | 1.22881 | 1.18543 |
| minstructions | 1.46716 | 1.42198 |
| peak_rss_mib | 10.8277 | 10.8238 |
| work_rss_mib | 5.29032 | 5.4086 |
