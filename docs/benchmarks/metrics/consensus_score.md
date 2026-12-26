---
schema: sanguine-bench/v1
case: consensus_score
module: metrics
features: metrics.consensus_score
workload: Two sets of 20 biclusters of a 300 by 200 matrix
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 80
heap_bytes_per_run: 144708
---

# consensus_score

Two sets of 20 biclusters of a 300 by 200 matrix

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 7279 | 0.041417 | 0.032875 | 0.044584 | 0.0579944 | 140.775 | 0.746288 | 0.196509 | 2.85938 | 0.484375 |
| sklearn | 186 | 1.6046 | 1.56621 | 1.67687 | 1.82534 | 113.001 | 36.1017 | 7.1629 | 133.969 | 0 |
| sklearn_1t | 177 | 1.60775 | 1.56238 | 2.16696 | 1.46466 | 86.1287 | 36.0588 | 6.08623 | 134.406 | 0.09375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 38.7426 | 38.8186 |
| cpu_ms | 31.4745 | 25.2553 |
| minstructions | 48.375 | 48.3176 |
| peak_rss_mib | 46.8525 | 47.0055 |
| work_rss_mib | 0 | 0.193548 |
