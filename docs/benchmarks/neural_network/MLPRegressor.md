---
schema: sanguine-bench/v1
case: MLPRegressor
module: neural_network
features: neural_network.MLPRegressor
workload: 4000 rows, 20 columns, 20 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-07
max_abs_error: 1.33e-15
max_rel_error: 8.88e-16
heap_allocs_per_run: 6516
heap_bytes_per_run: 224462488
---

# MLPRegressor

4000 rows, 20 columns, 20 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 14 | 22.2593 | 22.1238 | 22.373 | 22.2549 | 99.9454 | 312.941 | 74.2503 | 8.6875 | 1.57812 |
| sklearn | 5 | 68.2295 | 67.8987 | 68.413 | 54.1678 | 79.4118 | 897.966 | 212.732 | 157.344 | 3.03125 |
| sklearn_1t | 5 | 68.1698 | 67.9203 | 68.7485 | 53.7472 | 78.7436 | 879.362 | 210.561 | 157.375 | 3.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.06521 | 3.06253 |
| cpu_ms | 2.43397 | 2.41507 |
| minstructions | 2.86944 | 2.80999 |
| peak_rss_mib | 18.1115 | 18.1151 |
| work_rss_mib | 1.92079 | 1.9802 |
