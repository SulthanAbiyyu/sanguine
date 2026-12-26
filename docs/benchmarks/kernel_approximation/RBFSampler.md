---
schema: sanguine-bench/v1
case: RBFSampler
module: kernel_approximation
features: kernel_approximation.RBFSampler
workload: 20000 rows, 50 columns to 200
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.25e-16
max_rel_error: 1.25e-16
heap_allocs_per_run: 19
heap_bytes_per_run: 32095944
---

# RBFSampler

20000 rows, 50 columns to 200

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 105 | 2.85746 | 2.76746 | 2.98996 | 16.5238 | 574.731 | 244.293 | 53.9646 | 76.2031 | 62.2344 |
| sklearn | 11 | 27.3465 | 26.8399 | 29.6173 | 23.1815 | 84.2337 | 291.932 | 99.1503 | 219.906 | 61.3906 |
| sklearn_1t | 11 | 27.4404 | 26.9544 | 29.4375 | 21.5671 | 78.284 | 291.107 | 94.4119 | 219.703 | 61.1094 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.57022 | 9.60308 |
| cpu_ms | 1.40292 | 1.30522 |
| minstructions | 1.19501 | 1.19163 |
| peak_rss_mib | 2.88579 | 2.88312 |
| work_rss_mib | 0.986442 | 0.981923 |
