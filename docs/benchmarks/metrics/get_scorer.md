---
schema: sanguine-bench/v1
case: get_scorer
module: metrics
features: metrics.get_scorer
workload: roc_auc of 100000 rows, by name
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 56
heap_bytes_per_run: 9496088
---

# get_scorer

roc_auc of 100000 rows, by name

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 175 | 1.72879 | 1.627 | 1.76117 | 1.71453 | 99.7738 | 32.818 | 6.92749 | 14.0312 | 5.21875 |
| sklearn | 24 | 12.7998 | 12.5256 | 13.3035 | 10.6362 | 82.8173 | 131.771 | 44.5888 | 162.125 | 12.0156 |
| sklearn_1t | 24 | 12.9856 | 12.6427 | 13.3215 | 10.7885 | 83.1737 | 131.486 | 45.6214 | 161.625 | 11.625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.40391 | 7.51135 |
| cpu_ms | 6.20355 | 6.29241 |
| minstructions | 4.01521 | 4.00653 |
| peak_rss_mib | 11.5546 | 11.5189 |
| work_rss_mib | 2.3024 | 2.22754 |
