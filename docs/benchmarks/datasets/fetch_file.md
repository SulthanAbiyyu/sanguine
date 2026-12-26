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
heap_allocs_per_run: 7
heap_bytes_per_run: 262656
---

# fetch_file

a file of 64 MB that is there, checked against its hash

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 26.3071 | 25.7922 | 29.0253 | 26.4937 | 99.4164 | 111.738 | 109.791 | 7.65625 | 0.046875 |
| sklearn | 12 | 26.9134 | 26.3446 | 27.5418 | 23.1269 | 85.7007 | 201.773 | 101.774 | 196.641 | 0 |
| sklearn_1t | 12 | 26.4524 | 26.2989 | 27.1323 | 22.8842 | 86.104 | 204.802 | 103.068 | 196.781 | 0.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.02305 | 1.00552 |
| cpu_ms | 0.872922 | 0.863761 |
| minstructions | 1.80577 | 1.83288 |
| peak_rss_mib | 25.6837 | 25.702 |
| work_rss_mib | 0 | 2.66667 |
