---
schema: sanguine-bench/v1
case: pairwise_distances_argmin
module: metrics
features: metrics.pairwise_distances_argmin
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 14
heap_bytes_per_run: 217768
---

# pairwise_distances_argmin

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 187 | 1.60167 | 1.59358 | 1.65375 | 1.60772 | 99.7742 | 36.3058 | 6.46888 | 2.4375 | 0.46875 |
| sklearn | 96 | 3.292 | 1.61058 | 3.84888 | 33.878 | 1080.05 | 490.165 | 109.648 | 134.156 | 0.03125 |
| sklearn_1t | 66 | 4.41229 | 4.16287 | 5.16742 | 3.74484 | 81.7868 | 132.333 | 16.4389 | 133.734 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.05536 | 2.75481 |
| cpu_ms | 21.072 | 2.32928 |
| minstructions | 13.501 | 3.64495 |
| peak_rss_mib | 55.0385 | 54.8654 |
| work_rss_mib | 0.0666667 | 0 |
