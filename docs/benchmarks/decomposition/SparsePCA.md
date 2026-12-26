---
schema: sanguine-bench/v1
case: SparsePCA
module: decomposition
features: decomposition.SparsePCA
workload: 500 rows, 100 columns, 5 directions, up to 20 rounds
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.53e-15
max_rel_error: 1.53e-15
heap_allocs_per_run: 18737
heap_bytes_per_run: 15991648
---

# SparsePCA

500 rows, 100 columns, 5 directions, up to 20 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 70 | 4.08033 | 3.971 | 5.84354 | 7.0591 | 163.464 | 128.223 | 25.2105 | 11.5625 | 4.73438 |
| sklearn | 5 | 229.9 | 229.693 | 230.38 | 217.461 | 94.5381 | 3959.15 | 895.18 | 151.344 | 1.03125 |
| sklearn_1t | 5 | 229.767 | 226.605 | 231.512 | 215.913 | 94.1876 | 3927.67 | 887.595 | 151.172 | 0.859375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 56.3436 | 56.3108 |
| cpu_ms | 30.8057 | 30.5866 |
| minstructions | 30.8771 | 30.6316 |
| peak_rss_mib | 13.0892 | 13.0743 |
| work_rss_mib | 0.217822 | 0.181518 |
