---
schema: sanguine-bench/v1
case: fetch_olivetti_faces
module: datasets
features: datasets.fetch_olivetti_faces
workload: 400 pictures of 64 by 64, mixed, downloaded before; scikit-learn reads its own cache
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 41
heap_bytes_per_run: 30771801
---

# fetch_olivetti_faces

400 pictures of 64 by 64, mixed, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 119 | 2.50667 | 2.4335 | 2.62646 | 6.29377 | 249.265 | 31.5169 | 22.1566 | 49.5938 | 43.2344 |
| sklearn | 56 | 5.37408 | 5.22042 | 5.52692 | 4.76653 | 88.5454 | 60.4484 | 20.6008 | 163.219 | 12.7969 |
| sklearn_1t | 56 | 5.34885 | 5.22608 | 5.49696 | 4.51323 | 84.2489 | 60.4134 | 19.6463 | 163.109 | 12.5156 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.14392 | 2.13385 |
| cpu_ms | 0.75734 | 0.717094 |
| minstructions | 1.91797 | 1.91686 |
| peak_rss_mib | 3.29112 | 3.28891 |
| work_rss_mib | 0.295988 | 0.289483 |
