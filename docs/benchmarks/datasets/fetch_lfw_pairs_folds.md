---
schema: sanguine-bench/v1
case: fetch_lfw_pairs_folds
module: datasets
features: datasets.fetch_lfw_pairs
workload: 6000 pairs of faces of 62 by 47, gray, downloaded before; scikit-learn reads its own cache
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 34367
heap_bytes_per_run: 402602384
---

# fetch_lfw_pairs_folds

6000 pairs of faces of 62 by 47, gray, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 6 | 54.5393 | 54.4016 | 54.6995 | 113.039 | 207.213 | 1372.75 | 404.161 | 389.188 | 382.766 |
| sklearn | 5 | 181.108 | 180.318 | 198.98 | 175.9 | 95.1731 | 2346.27 | 714.664 | 539.188 | 266.703 |
| sklearn_1t | 5 | 180.586 | 179.819 | 181.153 | 174.691 | 96.7533 | 2381.66 | 718.079 | 539.172 | 266.562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.32069 | 3.31112 |
| cpu_ms | 1.5561 | 1.54541 |
| minstructions | 1.70918 | 1.73496 |
| peak_rss_mib | 1.38542 | 1.38538 |
| work_rss_mib | 0.696779 | 0.696412 |
