---
schema: sanguine-bench/v1
case: bz2_load_svmlight_file
module: datasets
features: datasets.load_svmlight_file
workload: 300 times 100 rows with 20 columns, packed by bzip2
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 20302
heap_bytes_per_run: 1123547409
---

# bz2_load_svmlight_file

300 times 100 rows with 20 columns, packed by bzip2

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 8 | 37.5741 | 36.8914 | 39.0361 | 46.2728 | 122.893 | 786.797 | 180.11 | 42.1094 | 33.8438 |
| sklearn | 5 | 191.472 | 189.321 | 192.92 | 187.581 | 97.972 | 4104.9 | 766.167 | 159.375 | 19.7812 |
| sklearn_1t | 5 | 203.609 | 194.882 | 230.097 | 201.696 | 97.3173 | 4111.04 | 815.581 | 159.719 | 20.375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.09585 | 5.41886 |
| cpu_ms | 4.0538 | 4.35885 |
| minstructions | 5.21722 | 5.22503 |
| peak_rss_mib | 3.78479 | 3.79295 |
| work_rss_mib | 0.584488 | 0.602031 |
