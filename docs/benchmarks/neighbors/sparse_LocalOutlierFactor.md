---
schema: sanguine-bench/v1
case: sparse_LocalOutlierFactor
module: neighbors
features: neighbors.LocalOutlierFactor
workload: 6000 rows, 2000 columns, 20 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 8.88e-16
max_rel_error: 8.38e-16
heap_allocs_per_run: 5451
heap_bytes_per_run: 66326568
---

# sparse_LocalOutlierFactor

6000 rows, 2000 columns, 20 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 18.5211 | 15.5396 | 30.3087 | 147.343 | 735.511 | 1671.67 | 390.559 | 21.5156 | 11.0938 |
| sklearn | 5 | 280.791 | 280.482 | 291.277 | 288.119 | 101.253 | 1592.96 | 1141.66 | 693.672 | 553.547 |
| sklearn_1t | 5 | 274.616 | 271.396 | 284.476 | 241.406 | 87.569 | 1618.53 | 1126.22 | 693.531 | 553.188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 15.1606 | 14.8272 |
| cpu_ms | 1.95543 | 1.6384 |
| minstructions | 0.952915 | 0.968214 |
| peak_rss_mib | 32.2404 | 32.2338 |
| work_rss_mib | 49.8972 | 49.8648 |
