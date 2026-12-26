---
schema: sanguine-bench/v1
case: homogeneity_completeness_v_measure
module: metrics
features: metrics.homogeneity_completeness_v_measure
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 5.55e-17
max_rel_error: 5.55e-17
heap_allocs_per_run: 58
heap_bytes_per_run: 1218296
---

# homogeneity_completeness_v_measure

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 506 | 0.589355 | 0.585917 | 0.609167 | 0.59203 | 99.8564 | 10.304 | 2.38292 | 6.28125 | 0.109375 |
| sklearn | 47 | 6.47083 | 6.34146 | 6.72288 | 5.4229 | 83.6282 | 76.6626 | 23.2782 | 138.578 | 4.46875 |
| sklearn_1t | 47 | 6.45117 | 6.28633 | 6.61771 | 4.66815 | 72.3784 | 77.2342 | 21.2334 | 138.031 | 4.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.9795 | 10.9462 |
| cpu_ms | 9.15984 | 7.88499 |
| minstructions | 7.44006 | 7.49553 |
| peak_rss_mib | 22.0622 | 21.9751 |
| work_rss_mib | 40.8571 | 36.8571 |
