---
schema: sanguine-bench/v1
case: img_to_graph
module: feature_extraction
features: feature_extraction.image.img_to_graph
workload: 200 by 200 pixels
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 4
heap_bytes_per_run: 5120040
---

# img_to_graph

200 by 200 pixels

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1485 | 0.200958 | 0.200541 | 0.207584 | 0.201676 | 99.8126 | 5.99669 | 0.814734 | 12.2656 | 5.57812 |
| sklearn | 107 | 2.81633 | 2.68829 | 2.89392 | 2.17133 | 77.231 | 61.1932 | 9.57093 | 165.672 | 11.6094 |
| sklearn_1t | 109 | 2.76112 | 2.62379 | 2.84175 | 2.13032 | 77.1145 | 61.7867 | 9.48058 | 165.625 | 11.4062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 14.0145 | 13.7398 |
| cpu_ms | 10.7665 | 10.5631 |
| minstructions | 10.2045 | 10.3035 |
| peak_rss_mib | 13.507 | 13.5032 |
| work_rss_mib | 2.08123 | 2.04482 |
