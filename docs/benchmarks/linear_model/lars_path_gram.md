---
schema: sanguine-bench/v1
case: lars_path_gram
module: linear_model
features: linear_model.lars_path_gram
workload: 100 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 9.09e-15
max_rel_error: 9.09e-15
heap_allocs_per_run: 555
heap_bytes_per_run: 827904
---

# lars_path_gram

100 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1123 | 0.263875 | 0.259833 | 0.275917 | 0.266332 | 99.6486 | 6.2185 | 1.07004 | 7.78125 | 0.65625 |
| sklearn | 86 | 3.51456 | 3.45629 | 3.58233 | 2.8691 | 81.4143 | 51.6546 | 10.6145 | 140.359 | 0 |
| sklearn_1t | 86 | 3.521 | 3.42654 | 3.579 | 2.87133 | 81.6505 | 51.9835 | 10.6016 | 140.344 | 0.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 13.319 | 13.3434 |
| cpu_ms | 10.7727 | 10.781 |
| minstructions | 8.30661 | 8.3595 |
| peak_rss_mib | 18.0382 | 18.0361 |
| work_rss_mib | 0 | 0.0952381 |
