---
schema: sanguine-bench/v1
case: spline_transformer
module: preprocessing
features: preprocessing.SplineTransformer
workload: 20000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 164
heap_bytes_per_run: 16446304
---

# spline_transformer

20000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 92 | 3.25469 | 3.23762 | 3.30471 | 3.27499 | 100.231 | 73.928 | 13.2124 | 29.4844 | 21.8594 |
| sklearn | 34 | 9.06229 | 8.85383 | 9.35471 | 7.76357 | 85.6723 | 183.142 | 33.0064 | 156.656 | 21.3281 |
| sklearn_1t | 34 | 8.9276 | 8.80821 | 9.37279 | 7.26366 | 80.8633 | 182.641 | 31.6053 | 156.891 | 21.5938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.78438 | 2.743 |
| cpu_ms | 2.37056 | 2.21792 |
| minstructions | 2.47731 | 2.47052 |
| peak_rss_mib | 5.3132 | 5.32114 |
| work_rss_mib | 0.975697 | 0.987848 |
