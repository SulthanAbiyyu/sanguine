---
schema: sanguine-bench/v1
case: column_or_1d
module: utils
features: utils.validation.column_or_1d
workload: 1000000 rows, copied
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 8000008
---

# column_or_1d

1000000 rows, copied

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2711 | 0.108833 | 0.108417 | 0.117083 | 0.110698 | 100.177 | 1.50774 | 0.448151 | 29.6562 | 15.6562 |
| sklearn | 2411 | 0.121833 | 0.120667 | 0.132583 | 0.122062 | 98.2364 | 1.76018 | 0.510261 | 173.062 | 16.5938 |
| sklearn_1t | 2394 | 0.121958 | 0.12075 | 0.1365 | 0.118658 | 94.8528 | 1.71977 | 0.495223 | 171.984 | 15.4375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.11945 | 1.1206 |
| cpu_ms | 1.10265 | 1.0719 |
| minstructions | 1.16743 | 1.14063 |
| peak_rss_mib | 5.83562 | 5.79926 |
| work_rss_mib | 1.05988 | 0.986028 |
