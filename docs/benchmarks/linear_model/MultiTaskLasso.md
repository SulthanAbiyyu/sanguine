---
schema: sanguine-bench/v1
case: MultiTaskLasso
module: linear_model
features: linear_model.MultiTaskLasso
workload: 20000 rows, 50 columns, 4 targets, tolerance 1e-10
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 5.87e-13
max_rel_error: 5.68e-13
heap_allocs_per_run: 114
heap_bytes_per_run: 2384560
---

# MultiTaskLasso

20000 rows, 50 columns, 4 targets, tolerance 1e-10

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 182 | 1.64346 | 1.61996 | 1.69983 | 1.64525 | 99.5212 | 43.5249 | 5.82259 | 15.7656 | 1 |
| sklearn | 82 | 3.6631 | 3.51154 | 3.97704 | 3.26372 | 88.2256 | 40.9464 | 13.4943 | 155.078 | 7.96875 |
| sklearn_1t | 82 | 3.63696 | 3.5235 | 3.90675 | 2.97165 | 81.0859 | 40.36 | 12.6811 | 154.875 | 7.78125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.2289 | 2.21299 |
| cpu_ms | 1.98373 | 1.8062 |
| minstructions | 0.940759 | 0.927285 |
| peak_rss_mib | 9.83647 | 9.82359 |
| work_rss_mib | 7.96875 | 7.78125 |
