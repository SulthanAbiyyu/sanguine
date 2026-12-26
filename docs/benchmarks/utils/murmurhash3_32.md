---
schema: sanguine-bench/v1
case: murmurhash3_32
module: utils
features: utils.murmurhash3_32
workload: 1000000 bytes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# murmurhash3_32

1000000 bytes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 961 | 0.310375 | 0.309333 | 0.320125 | 0.311582 | 99.7662 | 2.49915 | 1.25692 | 7.28125 | 0.125 |
| sklearn | 949 | 0.311333 | 0.31075 | 0.329417 | 0.258213 | 81.662 | 2.7738 | 1.11166 | 134.891 | 0 |
| sklearn_1t | 958 | 0.311083 | 0.31025 | 0.321917 | 0.28969 | 92.516 | 2.81423 | 1.19411 | 134.75 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.00309 | 1.00228 |
| cpu_ms | 0.828715 | 0.92974 |
| minstructions | 1.1099 | 1.12607 |
| peak_rss_mib | 18.5258 | 18.5064 |
| work_rss_mib | 0 | 0 |
