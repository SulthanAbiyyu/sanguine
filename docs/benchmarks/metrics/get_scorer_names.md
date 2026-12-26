---
schema: sanguine-bench/v1
case: get_scorer_names
module: metrics
features: metrics.get_scorer_names
workload: all names but the four for several labels per row
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 6
heap_bytes_per_run: 2600
---

# get_scorer_names

all names but the four for several labels per row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.000166 | 8.3e-05 | 0.000167 | 8.11919e-05 | 52.5927 | 0.0036829 | 0.000455483 | 6.76562 | 0.5625 |
| sklearn | 10000 | 0.005416 | 0.00525 | 0.005542 | 0 | 0 | 0.115118 | 0.00776069 | 150.094 | 0 |
| sklearn_1t | 10000 | 0.005417 | 0.005208 | 0.005542 | 0.00162184 | 29.7768 | 0.124476 | 0.0115268 | 150.141 | 0.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 32.6265 | 32.6325 |
| cpu_ms | 0 | 19.9754 |
| minstructions | 31.2574 | 33.7983 |
| peak_rss_mib | 22.1848 | 22.1917 |
| work_rss_mib | 0 | 0.0555556 |
