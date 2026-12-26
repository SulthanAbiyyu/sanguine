---
schema: sanguine-bench/v1
case: SkewedChi2Sampler
module: kernel_approximation
features: kernel_approximation.SkewedChi2Sampler
workload: 20000 rows, 50 columns to 200
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.83e-16
max_rel_error: 1.83e-16
heap_allocs_per_run: 75
heap_bytes_per_run: 41734784
---

# SkewedChi2Sampler

20000 rows, 50 columns to 200

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 76 | 3.93735 | 3.84633 | 4.15983 | 20.9238 | 526.551 | 307.449 | 68.6326 | 84.6875 | 70.7188 |
| sklearn | 10 | 31.5001 | 31.2461 | 34.0717 | 26.8525 | 84.4578 | 354.118 | 114.649 | 227.547 | 61.1719 |
| sklearn_1t | 10 | 31.9615 | 31.5672 | 33.8153 | 28.4611 | 88.6317 | 358.99 | 119.255 | 227.219 | 60.8438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.00032 | 8.11752 |
| cpu_ms | 1.28335 | 1.36023 |
| minstructions | 1.15179 | 1.16764 |
| peak_rss_mib | 2.6869 | 2.68303 |
| work_rss_mib | 0.865002 | 0.860362 |
