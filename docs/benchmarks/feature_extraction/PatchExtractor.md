---
schema: sanguine-bench/v1
case: PatchExtractor
module: feature_extraction
features: feature_extraction.image.PatchExtractor
workload: Patches of 8 by 8 out of 20 images of 60 by 60 pixels
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 3
heap_bytes_per_run: 28769752
---

# PatchExtractor

Patches of 8 by 8 out of 20 images of 60 by 60 pixels

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 347 | 0.860458 | 0.831125 | 0.8955 | 1.46164 | 168.815 | 31.8836 | 5.1407 | 62.3594 | 55.4219 |
| sklearn | 111 | 2.68863 | 2.64 | 2.84192 | 1.49001 | 54.8867 | 50.6282 | 8.61649 | 210.094 | 55.4375 |
| sklearn_1t | 112 | 2.66798 | 2.62042 | 2.79108 | 1.68241 | 62.6134 | 51.2023 | 9.29568 | 210.25 | 55.5625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.12464 | 3.10065 |
| cpu_ms | 1.01941 | 1.15104 |
| minstructions | 1.58791 | 1.60591 |
| peak_rss_mib | 3.36908 | 3.37159 |
| work_rss_mib | 1.00028 | 1.00254 |
