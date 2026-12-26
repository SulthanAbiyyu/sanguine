---
schema: sanguine-bench/v1
case: fetch_openml_sparse
module: datasets
features: datasets.fetch_openml
workload: australian, 690 rows, 14 columns, sparse, downloaded before; scikit-learn reads its own cache
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.42e-14
max_rel_error: 4.22e-15
heap_allocs_per_run: 497
heap_bytes_per_run: 1894059
---

# fetch_openml_sparse

australian, 690 rows, 14 columns, sparse, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 751 | 0.396834 | 0.373625 | 0.414917 | 0.399568 | 100.03 | 7.79616 | 1.61337 | 8.51562 | 2.10938 |
| sklearn | 50 | 6.04502 | 5.97633 | 6.13442 | 4.72573 | 78.1559 | 134.986 | 20.5968 | 136.297 | 0 |
| sklearn_1t | 50 | 6.0241 | 5.93871 | 6.14317 | 4.74624 | 78.7576 | 134.489 | 20.7135 | 136.422 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 15.2331 | 15.1804 |
| cpu_ms | 11.8271 | 11.8784 |
| minstructions | 17.3144 | 17.2506 |
| peak_rss_mib | 16.0055 | 16.0202 |
| work_rss_mib | 0 | 0 |
