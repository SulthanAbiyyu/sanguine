---
schema: sanguine-bench/v1
case: fetch_openml
module: datasets
features: datasets.fetch_openml
workload: adult, 48842 rows, 14 columns with words and gaps, downloaded before; scikit-learn reads its own cache
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 680
heap_bytes_per_run: 20674303
---

# fetch_openml

adult, 48842 rows, 14 columns with words and gaps, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 24 | 12.5567 | 12.3571 | 12.882 | 30.1402 | 239.693 | 454.336 | 107.775 | 29.5312 | 23.125 |
| sklearn | 5 | 245.668 | 243.791 | 247.251 | 237.733 | 96.742 | 5660.61 | 971.897 | 149.891 | 3.29688 |
| sklearn_1t | 5 | 247.28 | 245.939 | 248.148 | 239.14 | 96.7026 | 5726.13 | 978.759 | 149.766 | 3.34375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 19.5646 | 19.693 |
| cpu_ms | 7.88758 | 7.93427 |
| minstructions | 12.4591 | 12.6033 |
| peak_rss_mib | 5.07566 | 5.07143 |
| work_rss_mib | 0.142568 | 0.144595 |
