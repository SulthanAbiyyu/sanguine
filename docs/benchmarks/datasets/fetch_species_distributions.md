---
schema: sanguine-bench/v1
case: fetch_species_distributions
module: datasets
features: datasets.fetch_species_distributions
workload: 14 maps of 1592 by 1212 and 1824 sightings, downloaded before; scikit-learn reads its own cache
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2338
heap_bytes_per_run: 23056050
---

# fetch_species_distributions

14 maps of 1592 by 1212 and 1824 sightings, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 23 | 13.169 | 12.2052 | 14.7302 | 79.3163 | 600.794 | 874.289 | 267.994 | 177.5 | 171.172 |
| sklearn | 16 | 19.4627 | 19.3897 | 19.5598 | 18.6192 | 95.629 | 216.201 | 76.3048 | 192.328 | 0 |
| sklearn_1t | 16 | 19.5561 | 19.2624 | 20.2005 | 16.7833 | 85.8392 | 207.946 | 72.3885 | 192.359 | 0.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.47791 | 1.48501 |
| cpu_ms | 0.234747 | 0.2116 |
| minstructions | 0.247287 | 0.237846 |
| peak_rss_mib | 1.08354 | 1.08371 |
| work_rss_mib | 0 | 0.00036513 |
