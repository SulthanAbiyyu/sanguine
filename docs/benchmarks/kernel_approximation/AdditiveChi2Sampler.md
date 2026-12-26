---
schema: sanguine-bench/v1
case: AdditiveChi2Sampler
module: kernel_approximation
features: kernel_approximation.AdditiveChi2Sampler
workload: 20000 rows, 50 columns to 150
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 3.33e-16
max_rel_error: 3.33e-16
heap_allocs_per_run: 2
heap_bytes_per_run: 24000072
---

# AdditiveChi2Sampler

20000 rows, 50 columns to 150

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 108 | 2.77394 | 2.73696 | 2.92354 | 22.0288 | 786.55 | 248.72 | 72.2945 | 60.4844 | 46.5625 |
| sklearn | 19 | 16.4429 | 16.3773 | 17.7348 | 12.6231 | 76.4432 | 234.152 | 56.3086 | 273.531 | 107.125 |
| sklearn_1t | 19 | 16.4151 | 16.3287 | 17.5806 | 13.6425 | 82.7545 | 239.881 | 59.4161 | 273.797 | 107.406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.92765 | 5.91761 |
| cpu_ms | 0.573028 | 0.619301 |
| minstructions | 0.941426 | 0.964463 |
| peak_rss_mib | 4.52235 | 4.52674 |
| work_rss_mib | 2.30067 | 2.30671 |
