---
schema: sanguine-bench/v1
case: DecisionBoundaryDisplay
module: inspection
features: inspection.DecisionBoundaryDisplay
workload: A tree with 8 levels on 300 by 300 points; no drawing on either side
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 29
heap_bytes_per_run: 2976616
---

# DecisionBoundaryDisplay

A tree with 8 levels on 300 by 300 points; no drawing on either side

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1477 | 0.204583 | 0.174417 | 0.210209 | 0.672829 | 331.311 | 13.1744 | 2.31848 | 12.2969 | 4.70312 |
| sklearn | 477 | 0.625125 | 0.619208 | 0.652125 | 0.446921 | 71.05 | 14.3699 | 2.03905 | 157.312 | 2.54688 |
| sklearn_1t | 478 | 0.625188 | 0.617708 | 0.650542 | 0.492267 | 78.3237 | 14.4816 | 2.14965 | 157.578 | 2.78125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.05561 | 3.05591 |
| cpu_ms | 0.664241 | 0.731638 |
| minstructions | 1.09075 | 1.09922 |
| peak_rss_mib | 12.7929 | 12.8145 |
| work_rss_mib | 0.541528 | 0.591362 |
