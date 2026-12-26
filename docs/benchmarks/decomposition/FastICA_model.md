---
schema: sanguine-bench/v1
case: FastICA_model
module: decomposition
features: decomposition.FastICA
workload: 20000 rows, 10 signals
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 9.64e-13
max_rel_error: 9.64e-13
heap_allocs_per_run: 1753
heap_bytes_per_run: 86925272
---

# FastICA_model

20000 rows, 10 signals

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 36 | 8.43621 | 8.04129 | 8.98671 | 23.8641 | 281.871 | 333.269 | 81.3539 | 25.5625 | 15.1406 |
| sklearn | 18 | 17.2221 | 17.0691 | 17.8721 | 16.6739 | 96.275 | 321.111 | 64.5911 | 168.125 | 15.6875 |
| sklearn_1t | 18 | 17.1303 | 16.9566 | 17.7966 | 13.6337 | 79.1944 | 318.967 | 58.2717 | 167.75 | 15.6406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.04145 | 2.03057 |
| cpu_ms | 0.698701 | 0.571304 |
| minstructions | 0.963518 | 0.957087 |
| peak_rss_mib | 6.57702 | 6.56235 |
| work_rss_mib | 1.03612 | 1.03302 |
