---
schema: sanguine-bench/v1
case: mutual_info_score
module: metrics
features: metrics.mutual_info_score
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 58
heap_bytes_per_run: 1218296
---

# mutual_info_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 490 | 0.612104 | 0.608791 | 0.61975 | 0.610782 | 99.6439 | 10.2997 | 2.47334 | 6.25 | 0.09375 |
| sklearn | 53 | 5.67467 | 5.57913 | 5.97333 | 4.67759 | 81.7544 | 64.2638 | 20.2093 | 137.891 | 4 |
| sklearn_1t | 52 | 5.77144 | 5.57675 | 5.94746 | 5.13208 | 88.6832 | 65.6564 | 21.4087 | 137.938 | 4.1875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.27076 | 9.42885 |
| cpu_ms | 7.65837 | 8.40247 |
| minstructions | 6.23941 | 6.37461 |
| peak_rss_mib | 22.0625 | 22.07 |
| work_rss_mib | 42.6667 | 44.6667 |
