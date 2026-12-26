---
schema: sanguine-bench/v1
case: extract_patches_2d
module: feature_extraction
features: feature_extraction.image.extract_patches_2d
workload: Patches of 8 by 8 out of 200 by 200 pixels
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 3
heap_bytes_per_run: 19077080
---

# extract_patches_2d

Patches of 8 by 8 out of 200 by 200 pixels

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 775 | 0.387291 | 0.335458 | 0.412166 | 1.79767 | 464.614 | 20.8298 | 6.05113 | 43.9688 | 37.2969 |
| sklearn | 303 | 0.986333 | 0.9755 | 1.00913 | 0.811148 | 81.8361 | 22.012 | 3.57788 | 190.156 | 35.9062 |
| sklearn_1t | 305 | 0.980583 | 0.967292 | 1.00554 | 0.784412 | 79.5773 | 22.1176 | 3.44684 | 190.266 | 36.2812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.54675 | 2.5319 |
| cpu_ms | 0.451222 | 0.436349 |
| minstructions | 1.05675 | 1.06182 |
| peak_rss_mib | 4.3248 | 4.32729 |
| work_rss_mib | 0.962715 | 0.972769 |
