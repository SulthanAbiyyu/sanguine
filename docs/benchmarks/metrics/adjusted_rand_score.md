---
schema: sanguine-bench/v1
case: adjusted_rand_score
module: metrics
features: metrics.adjusted_rand_score
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 5.55e-17
max_rel_error: 5.55e-17
heap_allocs_per_run: 58
heap_bytes_per_run: 1218296
---

# adjusted_rand_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 510 | 0.587667 | 0.58525 | 0.598042 | 0.589018 | 99.9536 | 10.2915 | 2.37738 | 6.25 | 0.09375 |
| sklearn | 52 | 5.87777 | 5.55042 | 5.99321 | 4.46389 | 76.7858 | 65.542 | 19.8582 | 137.953 | 4.29688 |
| sklearn_1t | 53 | 5.70688 | 5.53988 | 6.10304 | 4.43709 | 77.1416 | 64.06 | 19.5662 | 138.484 | 4.23438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.0019 | 9.71107 |
| cpu_ms | 7.57853 | 7.53304 |
| minstructions | 6.36859 | 6.22458 |
| peak_rss_mib | 22.0725 | 22.1575 |
| work_rss_mib | 45.8333 | 45.1667 |
