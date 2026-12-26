---
schema: sanguine-bench/v1
case: NeighborhoodComponentsAnalysis
module: neighbors
features: neighbors.NeighborhoodComponentsAnalysis
workload: 1000 rows, 10 columns, 3 classes, down to 2 columns; compares how many rows match in the end, because the steps differ
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.01
max_abs_error: 1.99
max_rel_error: 0.00245
heap_allocs_per_run: 5522
heap_bytes_per_run: 71993572
---

# NeighborhoodComponentsAnalysis

1000 rows, 10 columns, 3 classes, down to 2 columns; compares how many rows match in the end, because the steps differ

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 63.8354 | 62.482 | 86.8631 | 278.627 | 397.558 | 4008.74 | 958.945 | 10.5 | 3.96875 |
| sklearn | 5 | 311.236 | 310.741 | 312.425 | 316.114 | 101.507 | 5015.47 | 1255.74 | 182.375 | 31.0312 |
| sklearn_1t | 5 | 311.889 | 310.635 | 313.239 | 302.414 | 96.9474 | 5025.07 | 1234.57 | 181.703 | 30.2344 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.8756 | 4.88584 |
| cpu_ms | 1.13454 | 1.08537 |
| minstructions | 1.25113 | 1.25353 |
| peak_rss_mib | 17.369 | 17.3051 |
| work_rss_mib | 7.8189 | 7.61811 |
