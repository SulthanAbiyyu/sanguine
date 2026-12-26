---
schema: sanguine-bench/v1
case: trustworthiness
module: manifold
features: manifold.trustworthiness
workload: 3000 rows on a rolled up strip
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 958
heap_bytes_per_run: 3496160
---

# trustworthiness

3000 rows on a rolled up strip

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 99 | 3.03883 | 2.96854 | 3.18021 | 27.4067 | 897.347 | 478.184 | 88.5072 | 9.1875 | 2.5 |
| sklearn | 5 | 378.902 | 377.735 | 384.652 | 374.641 | 98.4093 | 1893.52 | 1523.99 | 360.656 | 206.797 |
| sklearn_1t | 5 | 381.52 | 379.269 | 387.332 | 371.769 | 97.0767 | 1906.81 | 1517.54 | 360.047 | 205.844 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 124.687 | 125.548 |
| cpu_ms | 13.6697 | 13.5649 |
| minstructions | 3.95982 | 3.9876 |
| peak_rss_mib | 39.2551 | 39.1888 |
| work_rss_mib | 82.7188 | 82.3375 |
