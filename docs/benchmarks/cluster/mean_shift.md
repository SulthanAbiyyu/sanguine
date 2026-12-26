---
schema: sanguine-bench/v1
case: mean_shift
module: cluster
features: cluster.mean_shift
workload: 3000 rows, 3 columns, bandwidth 2
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 9929
heap_bytes_per_run: 6896864
---

# mean_shift

3000 rows, 3 columns, bandwidth 2

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 33 | 9.27846 | 8.985 | 9.436 | 63.964 | 690.295 | 1020.61 | 215.835 | 11.3125 | 5.0625 |
| sklearn | 5 | 2357.03 | 2336.1 | 2373.87 | 2350.56 | 99.6466 | 32039.3 | 9491.69 | 152.609 | 2.59375 |
| sklearn_1t | 5 | 2330.4 | 2325.99 | 2386.87 | 2326.11 | 99.2348 | 31928.4 | 9382.26 | 152.516 | 2.54688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 254.032 | 251.163 |
| cpu_ms | 36.7482 | 36.3659 |
| minstructions | 31.3924 | 31.2838 |
| peak_rss_mib | 13.4903 | 13.482 |
| work_rss_mib | 0.512346 | 0.503086 |
