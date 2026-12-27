---
schema: sanguine-bench/v1
case: sparse_cosine_similarity
module: metrics
features: metrics.pairwise.cosine_similarity
workload: 2000 by 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 6.94e-18
max_rel_error: 6.94e-18
heap_allocs_per_run: 32
heap_bytes_per_run: 36977936
---

# sparse_cosine_similarity

2000 by 2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 146 | 2.03879 | 1.88071 | 2.31558 | 11.6734 | 566.053 | 120.941 | 34.4938 | 80.4531 | 66.0938 |
| sklearn | 89 | 3.34146 | 3.30825 | 3.60775 | 3.38026 | 99.8896 | 44.8517 | 11.2812 | 208.562 | 61.375 |
| sklearn_1t | 91 | 3.288 | 3.20367 | 3.32187 | 2.12717 | 64.279 | 45.1483 | 11.5427 | 208.625 | 61.4062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.63894 | 1.61272 |
| cpu_ms | 0.289568 | 0.182224 |
| minstructions | 0.370856 | 0.373309 |
| peak_rss_mib | 2.59235 | 2.59312 |
| work_rss_mib | 0.928605 | 0.929078 |
