---
schema: sanguine-bench/v1
case: kernel_metrics
module: metrics
features: metrics.pairwise.kernel_metrics
workload: Every kernel by name, 300 by 300 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 6.98e-10
max_rel_error: 8.82e-16
heap_allocs_per_run: 26
heap_bytes_per_run: 6210248
---

# kernel_metrics

Every kernel by name, 300 by 300 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 340 | 0.885104 | 0.777375 | 0.933583 | 4.11469 | 466.173 | 47.4083 | 14.1144 | 4.14062 | 1.92188 |
| sklearn | 65 | 4.63975 | 4.59542 | 4.71017 | 3.77435 | 81.1827 | 105.929 | 16.2134 | 134.5 | 0.796875 |
| sklearn_1t | 65 | 4.64792 | 4.61308 | 4.70733 | 3.84327 | 82.5704 | 106.579 | 16.4905 | 133.766 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.24204 | 5.25127 |
| cpu_ms | 0.917287 | 0.934038 |
| minstructions | 2.23439 | 2.2481 |
| peak_rss_mib | 32.483 | 32.3057 |
| work_rss_mib | 0.414634 | 0 |
