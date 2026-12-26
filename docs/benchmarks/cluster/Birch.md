---
schema: sanguine-bench/v1
case: Birch
module: cluster
features: cluster.Birch
workload: 20000 rows, 3 columns, threshold 1
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 3.55e-15
max_rel_error: 2.27e-16
heap_allocs_per_run: 204
heap_bytes_per_run: 37236232
---

# Birch

20000 rows, 3 columns, threshold 1

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 76 | 3.94388 | 3.83075 | 4.09733 | 8.20916 | 207.442 | 110.087 | 29.1644 | 42.375 | 35.7188 |
| sklearn | 5 | 113.305 | 111.252 | 114.745 | 1005.65 | 888.092 | 14809.3 | 3303.43 | 153.281 | 3.32812 |
| sklearn_1t | 5 | 114.646 | 113.769 | 115.434 | 105.578 | 92.1967 | 2313.84 | 439.342 | 150.156 | 0.28125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 28.7295 | 29.0695 |
| cpu_ms | 122.503 | 12.8611 |
| minstructions | 134.523 | 21.0182 |
| peak_rss_mib | 3.61726 | 3.54351 |
| work_rss_mib | 0.0931759 | 0.00787402 |
