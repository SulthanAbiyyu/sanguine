---
schema: sanguine-bench/v1
case: LatentDirichletAllocation
module: decomposition
features: decomposition.LatentDirichletAllocation
workload: 2000 texts of about 60 different words out of 1000, 10 topics
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 9.34e-12
max_rel_error: 1.67e-12
heap_allocs_per_run: 177285
heap_bytes_per_run: 27040520
---

# LatentDirichletAllocation

2000 texts of about 60 different words out of 1000, 10 topics

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 144.735 | 141.649 | 147.275 | 1064.21 | 736.755 | 19346.9 | 3344.99 | 28 | 3.59375 |
| sklearn | 5 | 2238.8 | 2215.77 | 2264.93 | 2227.26 | 99.4101 | 50213.3 | 8959.22 | 212.891 | 0.03125 |
| sklearn_1t | 5 | 2249.5 | 2241.2 | 2254.05 | 2230.78 | 99.2381 | 50242.1 | 9010.28 | 212.766 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 15.4683 | 15.5422 |
| cpu_ms | 2.09288 | 2.09618 |
| minstructions | 2.59542 | 2.59691 |
| peak_rss_mib | 7.60324 | 7.59877 |
| work_rss_mib | 0.00869565 | 0 |
