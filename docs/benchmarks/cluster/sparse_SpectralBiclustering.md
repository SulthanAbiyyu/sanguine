---
schema: sanguine-bench/v1
case: sparse_SpectralBiclustering
module: cluster
features: cluster.SpectralBiclustering
workload: 20000 rows, 2000 columns, 40 values a row, 5 by 5 fields, scaled once
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 20816
heap_bytes_per_run: 684070348
---

# sparse_SpectralBiclustering

20000 rows, 2000 columns, 40 values a row, 5 by 5 fields, scaled once

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 102.401 | 99.9039 | 104.313 | 273.837 | 267.74 | 3509.49 | 901.842 | 62.9062 | 24.7031 |
| sklearn | 5 | 331.545 | 271.278 | 369.568 | 2847.43 | 875.287 | 30663.5 | 7705.16 | 192.828 | 18.5 |
| sklearn_1t | 5 | 183.84 | 179.757 | 184.97 | 204.201 | 111.881 | 3127.82 | 702.021 | 188.375 | 14.0938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.2377 | 1.79529 |
| cpu_ms | 10.3983 | 0.745706 |
| minstructions | 8.73729 | 0.891246 |
| peak_rss_mib | 3.06533 | 2.99454 |
| work_rss_mib | 0.748893 | 0.570525 |
