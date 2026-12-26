---
schema: sanguine-bench/v1
case: fetch_lfw_pairs
module: datasets
features: datasets.fetch_lfw_pairs
workload: 2200 pairs of faces of 62 by 47, gray, downloaded before; scikit-learn reads its own cache
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.33e-10
max_rel_error: 1.85e-16
heap_allocs_per_run: 26489
heap_bytes_per_run: 224038980
---

# fetch_lfw_pairs

2200 pairs of faces of 62 by 47, gray, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 9 | 34.621 | 34.3638 | 37.6407 | 56.1805 | 159.981 | 636.38 | 207.317 | 219.547 | 213.125 |
| sklearn | 5 | 70.386 | 70.1514 | 70.7288 | 62.6868 | 89.0386 | 894.323 | 263.27 | 285.422 | 97.7031 |
| sklearn_1t | 5 | 70.6691 | 70.448 | 70.7728 | 62.7535 | 88.8334 | 900.388 | 264.703 | 285.594 | 98.0156 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.03304 | 2.04122 |
| cpu_ms | 1.11581 | 1.117 |
| minstructions | 1.40533 | 1.41486 |
| peak_rss_mib | 1.30005 | 1.30083 |
| work_rss_mib | 0.458431 | 0.459897 |
