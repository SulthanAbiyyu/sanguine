---
schema: sanguine-bench/v1
case: minmax_scale
module: preprocessing
features: preprocessing.minmax_scale
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.67e-16
max_rel_error: 1.67e-16
heap_allocs_per_run: 13
heap_bytes_per_run: 3201816
---

# minmax_scale

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 657 | 0.454042 | 0.450125 | 0.473041 | 0.455813 | 99.751 | 16.7761 | 1.84229 | 15.5312 | 6.35938 |
| sklearn | 325 | 0.913917 | 0.895417 | 1.00154 | 0.755037 | 81.6109 | 20.8338 | 3.2442 | 144.172 | 5.84375 |
| sklearn_1t | 327 | 0.914667 | 0.900125 | 0.950125 | 0.902125 | 98.094 | 21.1693 | 3.66888 | 144.844 | 6.92188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.01285 | 2.0145 |
| cpu_ms | 1.65646 | 1.97916 |
| minstructions | 1.24187 | 1.26187 |
| peak_rss_mib | 9.2827 | 9.32596 |
| work_rss_mib | 0.918919 | 1.08845 |
