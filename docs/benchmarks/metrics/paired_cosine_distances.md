---
schema: sanguine-bench/v1
case: paired_cosine_distances
module: metrics
features: metrics.pairwise.paired_cosine_distances
workload: 20000 row pairs, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 6.66e-16
max_rel_error: 4.43e-16
heap_allocs_per_run: 40014
heap_bytes_per_run: 8524392
---

# paired_cosine_distances

20000 row pairs, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 125 | 2.41513 | 2.40112 | 2.43646 | 2.4157 | 99.873 | 42.3553 | 9.7619 | 8.4375 | 0.625 |
| sklearn | 285 | 0.943208 | 0.921416 | 1.44758 | 0.859171 | 81.4387 | 19.0801 | 3.62166 | 146.5 | 6.9375 |
| sklearn_1t | 315 | 0.934792 | 0.916417 | 0.960917 | 1.09546 | 114.048 | 19.2814 | 4.30251 | 146.312 | 6.57812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.390542 | 0.387057 |
| cpu_ms | 0.355662 | 0.453476 |
| minstructions | 0.450477 | 0.455231 |
| peak_rss_mib | 17.363 | 17.3407 |
| work_rss_mib | 11.1 | 10.525 |
