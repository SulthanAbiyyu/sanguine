---
schema: sanguine-bench/v1
case: RFE
module: feature_selection
features: feature_selection.RFE
workload: 5000 rows, 30 columns, Ridge
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1703
heap_bytes_per_run: 23753118
---

# RFE

5000 rows, 30 columns, Ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 98 | 3.06479 | 3.01833 | 3.26458 | 3.07141 | 99.6181 | 63.0641 | 11.0431 | 9.60938 | 2.10938 |
| sklearn | 23 | 13.3442 | 13.2428 | 13.6356 | 10.5102 | 78.4935 | 191.52 | 45.7079 | 152.469 | 1.07812 |
| sklearn_1t | 23 | 13.277 | 13.0666 | 14.9052 | 11.5713 | 85.1513 | 196.687 | 48.5485 | 154.984 | 3.625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.35402 | 4.33212 |
| cpu_ms | 3.42193 | 3.76743 |
| minstructions | 3.03691 | 3.11884 |
| peak_rss_mib | 15.8667 | 16.1285 |
| work_rss_mib | 0.511111 | 1.71852 |
