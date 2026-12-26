---
schema: sanguine-bench/v1
case: load_sample_image
module: datasets
features: datasets.load_sample_image
workload: china.jpg, 640 by 427
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 37
heap_bytes_per_run: 19366247
---

# load_sample_image

china.jpg, 640 by 427

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 204 | 1.4634 | 1.42321 | 1.59787 | 1.4828 | 100.36 | 29.9008 | 5.94292 | 28.5625 | 22.2188 |
| sklearn | 120 | 2.4804 | 2.43996 | 2.7265 | 2.543 | 101.045 | 36.6281 | 10.479 | 147.859 | 12.125 |
| sklearn_1t | 121 | 2.47058 | 2.42021 | 2.59708 | 2.39769 | 96.5318 | 37.0427 | 10.143 | 147.672 | 12.0781 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.69496 | 1.68825 |
| cpu_ms | 1.715 | 1.617 |
| minstructions | 1.22499 | 1.23885 |
| peak_rss_mib | 5.1767 | 5.17013 |
| work_rss_mib | 0.54571 | 0.543601 |
