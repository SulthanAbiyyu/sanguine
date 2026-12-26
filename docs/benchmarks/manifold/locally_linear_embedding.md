---
schema: sanguine-bench/v1
case: locally_linear_embedding
module: manifold
features: manifold.locally_linear_embedding
workload: 1000 rows on a rolled up strip
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 4.96e-16
max_rel_error: 4.96e-16
heap_allocs_per_run: 3131
heap_bytes_per_run: 28468248
---

# locally_linear_embedding

1000 rows on a rolled up strip

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 28 | 10.9214 | 10.7701 | 11.0957 | 13.8158 | 126.161 | 278.527 | 51.0879 | 27.5156 | 21 |
| sklearn | 13 | 23.7593 | 23.1759 | 24.4395 | 19.0229 | 80.0056 | 382.401 | 82.0471 | 155.984 | 2.01562 |
| sklearn_1t | 13 | 23.6958 | 23.373 | 24.0363 | 18.5581 | 78.2824 | 383.891 | 79.9012 | 155.984 | 1.65625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.17547 | 2.16965 |
| cpu_ms | 1.37689 | 1.34325 |
| minstructions | 1.37294 | 1.37829 |
| peak_rss_mib | 5.66894 | 5.66894 |
| work_rss_mib | 0.0959821 | 0.078869 |
