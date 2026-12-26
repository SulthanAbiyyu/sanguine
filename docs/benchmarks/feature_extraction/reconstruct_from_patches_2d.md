---
schema: sanguine-bench/v1
case: reconstruct_from_patches_2d
module: feature_extraction
features: feature_extraction.image.reconstruct_from_patches_2d
workload: Patches of 8 by 8 back into 200 by 200 pixels
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 320008
---

# reconstruct_from_patches_2d

Patches of 8 by 8 back into 200 by 200 pixels

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 441 | 0.67275 | 0.653416 | 0.749167 | 0.683948 | 100.453 | 19.3205 | 2.69365 | 25.9219 | 0.390625 |
| sklearn | 9 | 36.7996 | 36.159 | 37.7619 | 28.0501 | 76.1078 | 918.255 | 126.343 | 172.438 | 0.328125 |
| sklearn_1t | 9 | 37.3257 | 37.0536 | 38.0085 | 24.8632 | 66.3736 | 902.461 | 116.776 | 172.078 | 0.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 54.7003 | 55.4823 |
| cpu_ms | 41.012 | 36.3525 |
| minstructions | 47.5276 | 46.7101 |
| peak_rss_mib | 6.6522 | 6.63834 |
| work_rss_mib | 0.84 | 0.08 |
