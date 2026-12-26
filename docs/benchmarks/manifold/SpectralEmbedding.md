---
schema: sanguine-bench/v1
case: SpectralEmbedding
module: manifold
features: manifold.SpectralEmbedding
workload: 5000 rows, 3 columns, 20 neighbours
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 5.05e-15
max_rel_error: 5.05e-15
heap_allocs_per_run: 39291
heap_bytes_per_run: 104560456
---

# SpectralEmbedding

5000 rows, 3 columns, 20 neighbours

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 8 | 40.1609 | 40.0448 | 40.7283 | 64.3128 | 159.662 | 936.198 | 232.425 | 33.7031 | 27.2031 |
| sklearn | 5 | 185.973 | 184.659 | 187.017 | 177.538 | 95.4724 | 2233.63 | 656.159 | 192.688 | 42.6875 |
| sklearn_1t | 5 | 186.124 | 184.876 | 187.307 | 176.064 | 94.6073 | 2234 | 645.491 | 192.469 | 42.2812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.63069 | 4.63447 |
| cpu_ms | 2.76053 | 2.73762 |
| minstructions | 2.38585 | 2.38625 |
| peak_rss_mib | 5.7172 | 5.71071 |
| work_rss_mib | 1.56921 | 1.55428 |
