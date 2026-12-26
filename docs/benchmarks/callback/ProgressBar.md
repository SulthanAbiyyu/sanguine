---
schema: sanguine-bench/v1
case: ProgressBar
module: callback
features: callback.ProgressBar
workload: 100 tasks with 100 tasks inside each; no drawing on either side
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 10721
heap_bytes_per_run: 3156400
---

# ProgressBar

100 tasks with 100 tasks inside each; no drawing on either side

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 387 | 0.772208 | 0.762 | 0.804875 | 0.773961 | 99.7704 | 18.4415 | 3.12628 | 7.59375 | 1.3125 |
| sklearn | 50 | 4.06248 | 3.85129 | 13.4893 | 4.52259 | 74.6757 | 109.259 | 20.0499 | 156.281 | 1.96875 |
| sklearn_1t | 49 | 4.0905 | 3.89058 | 13.5189 | 4.5985 | 74.8465 | 110.057 | 20.3434 | 156.266 | 2.01562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.26086 | 5.29715 |
| cpu_ms | 5.84343 | 5.94151 |
| minstructions | 5.92464 | 5.96789 |
| peak_rss_mib | 20.5802 | 20.5782 |
| work_rss_mib | 1.5 | 1.53571 |
