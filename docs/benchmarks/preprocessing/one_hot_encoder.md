---
schema: sanguine-bench/v1
case: one_hot_encoder
module: preprocessing
features: preprocessing.OneHotEncoder
workload: 20000 rows, 10 columns, 8 categories
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 219
heap_bytes_per_run: 18089992
---

# one_hot_encoder

20000 rows, 10 columns, 8 categories

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 423 | 0.705208 | 0.700334 | 0.732958 | 0.712566 | 100.381 | 20.4494 | 2.87189 | 34.9531 | 24.6406 |
| sklearn | 56 | 5.31583 | 5.082 | 5.74679 | 4.07288 | 75.7129 | 57.4547 | 17.9008 | 164.531 | 27.3906 |
| sklearn_1t | 57 | 5.20883 | 5.01067 | 5.61983 | 3.92388 | 74.4841 | 57.7191 | 17.4704 | 164.953 | 27.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.53796 | 7.38624 |
| cpu_ms | 5.71579 | 5.50669 |
| minstructions | 2.8096 | 2.82253 |
| peak_rss_mib | 4.7072 | 4.71927 |
| work_rss_mib | 1.1116 | 1.09829 |
