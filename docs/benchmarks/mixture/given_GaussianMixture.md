---
schema: sanguine-bench/v1
case: given_GaussianMixture
module: mixture
features: mixture.GaussianMixture
workload: 10000 rows, 10 columns, 4 clouds from given weights, means and precisions, 20 rounds, fit and score
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.14e-13
max_rel_error: 7.23e-15
heap_allocs_per_run: 18788
heap_bytes_per_run: 23210680
---

# given_GaussianMixture

10000 rows, 10 columns, 4 clouds from given weights, means and precisions, 20 rounds, fit and score

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 49 | 6.27425 | 5.497 | 6.55629 | 18.764 | 302.131 | 271.602 | 61.2793 | 13.4844 | 6.15625 |
| sklearn | 20 | 15.1582 | 15.036 | 16.2069 | 15.8402 | 103.52 | 307.616 | 60.3776 | 143.156 | 5.03125 |
| sklearn_1t | 19 | 15.1895 | 15.0711 | 27.2913 | 12.2004 | 76.8249 | 307.658 | 50.8735 | 145.484 | 7.28125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.41594 | 2.42092 |
| cpu_ms | 0.844181 | 0.650201 |
| minstructions | 1.1326 | 1.13275 |
| peak_rss_mib | 10.6165 | 10.7891 |
| work_rss_mib | 0.817259 | 1.18274 |
