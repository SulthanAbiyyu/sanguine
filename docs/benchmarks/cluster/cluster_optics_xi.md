---
schema: sanguine-bench/v1
case: cluster_optics_xi
module: cluster
features: cluster.cluster_optics_xi
workload: 20000 rows
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 13212
heap_bytes_per_run: 3129584
---

# cluster_optics_xi

20000 rows

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 907 | 0.329542 | 0.324084 | 0.343625 | 0.329931 | 99.7409 | 7.31451 | 1.33205 | 8.10938 | 0.984375 |
| sklearn | 10 | 32.2884 | 32.1398 | 32.4875 | 26.0963 | 80.7863 | 719.733 | 113.204 | 149.969 | 0.125 |
| sklearn_1t | 10 | 32.1067 | 31.8586 | 32.2904 | 25.4734 | 79.3202 | 719.064 | 111.339 | 150 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 97.9795 | 97.4281 |
| cpu_ms | 79.0962 | 77.2082 |
| minstructions | 98.398 | 98.3065 |
| peak_rss_mib | 18.4933 | 18.4971 |
| work_rss_mib | 0.126984 | 0 |
