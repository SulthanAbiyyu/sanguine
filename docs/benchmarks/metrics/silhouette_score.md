---
schema: sanguine-bench/v1
case: silhouette_score
module: metrics
features: metrics.silhouette_score
workload: 2000 samples, 10 columns, 5 clusters
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 85
heap_bytes_per_run: 2669076
---

# silhouette_score

2000 samples, 10 columns, 5 clusters

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 411 | 0.721667 | 0.684625 | 0.789708 | 6.65987 | 910.961 | 89.781 | 20.7629 | 3.5625 | 1.42188 |
| sklearn | 19 | 15.8971 | 15.5235 | 16.9782 | 15.2362 | 95.2299 | 173.351 | 62.076 | 166.078 | 32.125 |
| sklearn_1t | 18 | 16.6115 | 16.2874 | 18.13 | 14.401 | 86.0442 | 186.734 | 61.6139 | 165.328 | 30.9375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 22.0283 | 23.0183 |
| cpu_ms | 2.28776 | 2.16235 |
| minstructions | 1.93082 | 2.07988 |
| peak_rss_mib | 46.6184 | 46.4079 |
| work_rss_mib | 22.5934 | 21.7582 |
