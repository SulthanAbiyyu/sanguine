---
schema: sanguine-bench/v1
case: load_wine
module: datasets
features: datasets.load_wine
workload: 178 rows, 13 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 22
heap_bytes_per_run: 107296
---

# load_wine

178 rows, 13 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.012125 | 0.011875 | 0.012209 | 0.0121129 | 99.9328 | 0.283197 | 0.0488953 | 6.96875 | 0.84375 |
| sklearn | 986 | 0.303333 | 0.297375 | 0.310792 | 0.247213 | 81.2686 | 6.61418 | 1.0982 | 149.797 | 0 |
| sklearn_1t | 970 | 0.307729 | 0.299833 | 0.319041 | 0.247468 | 80.0584 | 6.63899 | 1.09196 | 150.094 | 0.078125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 25.0172 | 25.3797 |
| cpu_ms | 20.4091 | 20.4301 |
| minstructions | 23.3554 | 23.443 |
| peak_rss_mib | 21.4955 | 21.5381 |
| work_rss_mib | 0 | 0.0925926 |
