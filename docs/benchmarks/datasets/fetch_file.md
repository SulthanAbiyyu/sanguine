---
schema: sanguine-bench/v1
case: fetch_file
module: datasets
features: datasets.fetch_file
workload: a file of 64 MB that is there, checked against its hash
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 9
heap_bytes_per_run: 2098448
---

# fetch_file

a file of 64 MB that is there, checked against its hash

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 13 | 24.1812 | 23.6613 | 27.6237 | 28.0584 | 113.931 | 114.878 | 111.758 | 10.2812 | 2.54688 |
| sklearn | 12 | 26.6307 | 26.1442 | 28.0551 | 23.5768 | 88.1474 | 203.071 | 105.201 | 196.891 | 0.203125 |
| sklearn_1t | 12 | 26.3622 | 25.9443 | 26.447 | 22.2825 | 84.8376 | 193.926 | 102.577 | 196.594 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.1013 | 1.09019 |
| cpu_ms | 0.840279 | 0.79415 |
| minstructions | 1.76771 | 1.68811 |
| peak_rss_mib | 19.1505 | 19.1216 |
| work_rss_mib | 0.0797546 | 0 |
