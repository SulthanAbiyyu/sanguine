---
schema: sanguine-bench/v1
case: FeatureHasher
module: feature_extraction
features: feature_extraction.FeatureHasher
workload: 10000 records with 5 texts and 5 numbers
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 51
heap_bytes_per_run: 6137088
---

# FeatureHasher

10000 records with 5 texts and 5 numbers

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 186 | 1.61931 | 1.56396 | 1.69933 | 1.61565 | 99.6203 | 35.2966 | 6.52523 | 26.5 | 5.14062 |
| sklearn | 36 | 8.35475 | 8.24192 | 8.68829 | 6.73684 | 80.3274 | 209.955 | 29.4426 | 165.594 | 1.17188 |
| sklearn_1t | 36 | 8.49519 | 8.30754 | 8.65654 | 6.60957 | 77.9577 | 208.42 | 29.1685 | 165.719 | 1.3125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.15944 | 5.24617 |
| cpu_ms | 4.16975 | 4.09097 |
| minstructions | 5.94832 | 5.90482 |
| peak_rss_mib | 6.24882 | 6.25354 |
| work_rss_mib | 0.227964 | 0.255319 |
