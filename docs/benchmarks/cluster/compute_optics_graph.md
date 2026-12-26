---
schema: sanguine-bench/v1
case: compute_optics_graph
module: cluster
features: cluster.compute_optics_graph
workload: 3000 rows, 3 columns, Manhattan distance
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 918
heap_bytes_per_run: 1302312
---

# compute_optics_graph

3000 rows, 3 columns, Manhattan distance

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 22 | 13.9823 | 13.9109 | 14.0412 | 17.0578 | 122.059 | 379.056 | 65.5361 | 8.3125 | 2.01562 |
| sklearn | 5 | 686.153 | 680.811 | 702.589 | 677.791 | 98.528 | 9771.11 | 2739.74 | 151.359 | 1.5 |
| sklearn_1t | 5 | 681.847 | 679.012 | 683.204 | 672.766 | 98.7404 | 9781.55 | 2728.63 | 151.453 | 1.4375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 49.073 | 48.7651 |
| cpu_ms | 39.735 | 39.4404 |
| minstructions | 25.7775 | 25.805 |
| peak_rss_mib | 18.2086 | 18.2199 |
| work_rss_mib | 0.744186 | 0.713178 |
