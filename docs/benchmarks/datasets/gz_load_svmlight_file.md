---
schema: sanguine-bench/v1
case: gz_load_svmlight_file
module: datasets
features: datasets.load_svmlight_file
workload: 20000 rows, 50 columns, packed by gzip
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 604
heap_bytes_per_run: 59566506
---

# gz_load_svmlight_file

20000 rows, 50 columns, packed by gzip

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 11 | 24.845 | 24.0069 | 53.5945 | 51.0997 | 183.968 | 898.852 | 183.454 | 129.297 | 25.7656 |
| sklearn | 5 | 256.322 | 251.222 | 265.653 | 245.254 | 95.4137 | 5993.34 | 1014.81 | 239.078 | 54.8281 |
| sklearn_1t | 5 | 251.87 | 249.159 | 257.864 | 238.294 | 94.0732 | 6006.26 | 994.024 | 238.875 | 54.625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.3169 | 10.1377 |
| cpu_ms | 4.79952 | 4.66331 |
| minstructions | 6.66776 | 6.68214 |
| peak_rss_mib | 1.84906 | 1.84749 |
| work_rss_mib | 2.12796 | 2.12007 |
