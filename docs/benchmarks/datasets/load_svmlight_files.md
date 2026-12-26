---
schema: sanguine-bench/v1
case: load_svmlight_files
module: datasets
features: datasets.load_svmlight_files
workload: two files of 20000 rows, 50 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1205
heap_bytes_per_run: 93382878
---

# load_svmlight_files

two files of 20000 rows, 50 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 20 | 14.5633 | 13.2792 | 18.6969 | 67.098 | 444.352 | 1160.44 | 222.443 | 174.609 | 71.5312 |
| sklearn | 5 | 445.462 | 432.092 | 449.915 | 390.364 | 88.3443 | 11200.3 | 1704.92 | 273.312 | 115.25 |
| sklearn_1t | 5 | 443.119 | 431.751 | 459.116 | 389.22 | 87.998 | 11146 | 1692.43 | 272.922 | 115.703 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 30.5881 | 30.4272 |
| cpu_ms | 5.81781 | 5.80077 |
| minstructions | 9.65175 | 9.60496 |
| peak_rss_mib | 1.56528 | 1.56304 |
| work_rss_mib | 1.61118 | 1.61752 |
