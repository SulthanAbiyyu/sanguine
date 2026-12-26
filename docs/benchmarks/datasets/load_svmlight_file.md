---
schema: sanguine-bench/v1
case: load_svmlight_file
module: datasets
features: datasets.load_svmlight_file
workload: 20000 rows, 50 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 601
heap_bytes_per_run: 50690899
---

# load_svmlight_file

20000 rows, 50 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 46 | 6.64148 | 6.34117 | 7.16788 | 31.6284 | 474.579 | 579.797 | 106.471 | 121.359 | 18.4219 |
| sklearn | 5 | 218.313 | 216.696 | 230.331 | 109.303 | 49.0978 | 5568.85 | 630.982 | 219.188 | 60.9219 |
| sklearn_1t | 5 | 217.402 | 212.291 | 219.517 | 86.8938 | 40.2023 | 5554.73 | 580.049 | 217.609 | 59.5781 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 32.8711 | 32.734 |
| cpu_ms | 3.45586 | 2.74734 |
| minstructions | 9.60483 | 9.58048 |
| peak_rss_mib | 1.8061 | 1.7931 |
| work_rss_mib | 3.30704 | 3.2341 |
