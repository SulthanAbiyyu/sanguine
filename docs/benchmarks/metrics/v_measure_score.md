---
schema: sanguine-bench/v1
case: v_measure_score
module: metrics
features: metrics.v_measure_score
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

# v_measure_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 509 | 0.5875 | 0.58525 | 0.600959 | 0.587776 | 99.6143 | 10.3005 | 2.38033 | 6.26562 | 0.09375 |
| sklearn | 48 | 6.37906 | 6.2085 | 6.51442 | 4.39453 | 68.9727 | 76.4294 | 20.817 | 137.969 | 3.75 |
| sklearn_1t | 47 | 6.45104 | 6.22608 | 6.66954 | 4.36138 | 67.48 | 77.1531 | 20.5779 | 137.922 | 0.234375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.858 | 10.9805 |
| cpu_ms | 7.47653 | 7.42013 |
| minstructions | 7.41996 | 7.49022 |
| peak_rss_mib | 22.02 | 22.0125 |
| work_rss_mib | 40 | 2.5 |
