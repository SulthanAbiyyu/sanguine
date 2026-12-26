---
schema: sanguine-bench/v1
case: PLSCanonical
module: cross_decomposition
features: cross_decomposition.PLSCanonical
workload: 20000 rows, 50 and 10 columns, 3 directions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 9.85e-16
max_rel_error: 9.85e-16
heap_allocs_per_run: 239
heap_bytes_per_run: 20219696
---

# PLSCanonical

20000 rows, 50 and 10 columns, 3 directions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 108 | 2.76383 | 2.66717 | 2.92217 | 4.43624 | 159.293 | 69.5966 | 15.8632 | 36.4219 | 20.0469 |
| sklearn | 24 | 12.5387 | 12.4268 | 12.669 | 9.82696 | 78.2502 | 152.54 | 39.3414 | 177.016 | 9.10938 |
| sklearn_1t | 24 | 12.6611 | 12.5328 | 13.1632 | 10.4584 | 82.2301 | 152.694 | 42.8187 | 176.828 | 9.04688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.53669 | 4.58101 |
| cpu_ms | 2.21516 | 2.3575 |
| minstructions | 2.19177 | 2.19399 |
| peak_rss_mib | 4.86015 | 4.855 |
| work_rss_mib | 0.454404 | 0.451286 |
