---
schema: sanguine-bench/v1
case: pairwise_distances_correlation
module: metrics
features: metrics.pairwise_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 46
heap_bytes_per_run: 8354672
---

# pairwise_distances_correlation

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 761 | 0.392666 | 0.360166 | 0.4195 | 2.22818 | 564.902 | 25.5948 | 6.98443 | 18.5156 | 16.3125 |
| sklearn | 50 | 6.08554 | 6.06433 | 6.25683 | 4.71941 | 77.1917 | 119.872 | 19.3693 | 150.781 | 15.6719 |
| sklearn_1t | 49 | 6.08354 | 6.06667 | 6.40771 | 3.6042 | 58.7399 | 119.641 | 17.1418 | 150.078 | 14.75 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 15.498 | 15.4929 |
| cpu_ms | 2.11806 | 1.61756 |
| minstructions | 4.68346 | 4.67442 |
| peak_rss_mib | 8.14346 | 8.10549 |
| work_rss_mib | 0.960728 | 0.904215 |
