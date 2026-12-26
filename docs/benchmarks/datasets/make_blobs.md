---
schema: sanguine-bench/v1
case: make_blobs
module: datasets
features: datasets.make_blobs
workload: 100000 rows, 10 columns, 5 blobs
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 3.55e-15
max_rel_error: 8.88e-16
heap_allocs_per_run: 45
heap_bytes_per_run: 29001800
---

# make_blobs

100000 rows, 10 columns, 5 blobs

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 45 | 6.66946 | 6.5675 | 6.86692 | 6.72528 | 100.368 | 133.456 | 27.1244 | 31.7656 | 25.6719 |
| sklearn | 19 | 16.1187 | 15.7602 | 17.3269 | 11.9236 | 73.6421 | 255.455 | 53.9838 | 166.766 | 23.9062 |
| sklearn_1t | 19 | 16.093 | 15.8337 | 17.1949 | 14.6383 | 90.641 | 259.007 | 62.2528 | 166.922 | 21.9688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.41679 | 2.41293 |
| cpu_ms | 1.77296 | 2.17661 |
| minstructions | 1.91415 | 1.94076 |
| peak_rss_mib | 5.24988 | 5.2548 |
| work_rss_mib | 0.931223 | 0.855752 |
