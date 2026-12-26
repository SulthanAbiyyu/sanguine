---
schema: sanguine-bench/v1
case: fast_logdet
module: utils
features: utils.extmath.fast_logdet
workload: 200 x 200
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 208
heap_bytes_per_run: 1209896
---

# fast_logdet

200 x 200

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1633 | 0.183292 | 0.173416 | 0.187583 | 0.18339 | 99.8203 | 2.55967 | 0.603905 | 7.5 | 1.01562 |
| sklearn | 3469 | 0.085958 | 0.081667 | 0.088792 | 0.0703297 | 81.5445 | 1.2897 | 0.244955 | 134.641 | 0.328125 |
| sklearn_1t | 3482 | 0.085583 | 0.080833 | 0.088291 | 0.0824203 | 95.9227 | 1.31742 | 0.275925 | 135.531 | 0.703125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.468968 | 0.466922 |
| cpu_ms | 0.383498 | 0.449427 |
| minstructions | 0.503852 | 0.514682 |
| peak_rss_mib | 17.9521 | 18.0708 |
| work_rss_mib | 0.323077 | 0.692308 |
