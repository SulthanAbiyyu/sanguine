---
schema: sanguine-bench/v1
case: paired_cosine_distances
module: metrics
features: metrics.pairwise.paired_cosine_distances
workload: 20000 row pairs, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 4.44e-16
max_rel_error: 4.43e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 160008
---

# paired_cosine_distances

20000 row pairs, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 272 | 1.10256 | 1.02446 | 1.16821 | 3.26409 | 294.976 | 29.2681 | 10.7281 | 8.90625 | 0.875 |
| sklearn | 320 | 0.931833 | 0.917375 | 0.973417 | 0.468604 | 49.9032 | 19.1796 | 2.50626 | 147.5 | 6.40625 |
| sklearn_1t | 302 | 0.933979 | 0.914 | 1.29638 | 0.528449 | 53.1847 | 19.3198 | 2.71368 | 147.859 | 6.26562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.845153 | 0.847099 |
| cpu_ms | 0.143563 | 0.161898 |
| minstructions | 0.655308 | 0.660098 |
| peak_rss_mib | 16.5614 | 16.6018 |
| work_rss_mib | 7.32143 | 7.16071 |
