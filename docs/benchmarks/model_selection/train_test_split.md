---
schema: sanguine-bench/v1
case: train_test_split
module: model_selection
features: model_selection.train_test_split
workload: 100000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 4.44e-16
max_rel_error: 4.44e-16
heap_allocs_per_run: 41
heap_bytes_per_run: 15800184
---

# train_test_split

100000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 288 | 1.02787 | 1.00154 | 1.11896 | 1.04296 | 100.011 | 18.9555 | 4.21241 | 28.6719 | 14.8438 |
| sklearn | 190 | 1.56327 | 1.51508 | 1.67658 | 1.29101 | 81.678 | 28.3697 | 5.62301 | 155.438 | 7.78125 |
| sklearn_1t | 189 | 1.58133 | 1.52638 | 1.66767 | 1.29726 | 81.6343 | 28.489 | 5.65539 | 155.766 | 8.1875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.52088 | 1.53845 |
| cpu_ms | 1.23783 | 1.24382 |
| minstructions | 1.49664 | 1.50294 |
| peak_rss_mib | 5.42125 | 5.4327 |
| work_rss_mib | 0.524211 | 0.551579 |
