---
schema: sanguine-bench/v1
case: MDS
module: manifold
features: manifold.MDS
workload: 1000 rows on a rolled up strip
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 9.31e-10
max_rel_error: 1.51e-16
heap_allocs_per_run: 14855
heap_bytes_per_run: 149629496
---

# MDS

1000 rows on a rolled up strip

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 9 | 36.1168 | 35.6958 | 36.8145 | 288.732 | 799.541 | 4378.39 | 912.106 | 31.2969 | 24.7812 |
| sklearn | 5 | 364.927 | 364.034 | 366.344 | 380.969 | 104.326 | 5035.65 | 1467.57 | 206.281 | 52.4688 |
| sklearn_1t | 5 | 366.152 | 364.382 | 388.776 | 358.073 | 96.6523 | 5125.3 | 1436.79 | 205.078 | 51.1406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.1041 | 10.138 |
| cpu_ms | 1.31946 | 1.24016 |
| minstructions | 1.15012 | 1.17059 |
| peak_rss_mib | 6.59111 | 6.55267 |
| work_rss_mib | 2.11728 | 2.06368 |
