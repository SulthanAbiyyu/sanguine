---
schema: sanguine-bench/v1
case: given_NMF
module: decomposition
features: decomposition.NMF
workload: 5000 rows, 200 columns, 10 given parts, up to 50 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 4e-11
max_rel_error: 2.21e-15
heap_allocs_per_run: 1077
heap_bytes_per_run: 55336240
---

# given_NMF

5000 rows, 200 columns, 10 given parts, up to 50 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 21 | 14.3965 | 13.7532 | 15.0582 | 21.6669 | 150.204 | 322.726 | 80.6309 | 32 | 2.53125 |
| sklearn | 16 | 19.7808 | 19.6318 | 20.263 | 14.7533 | 74.4647 | 370.622 | 62.6108 | 160.844 | 0 |
| sklearn_1t | 16 | 19.7596 | 19.6831 | 20.1417 | 14.7102 | 74.2956 | 369.732 | 62.8158 | 160.844 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.374 | 1.37253 |
| cpu_ms | 0.680915 | 0.678925 |
| minstructions | 1.14841 | 1.14565 |
| peak_rss_mib | 5.02637 | 5.02637 |
| work_rss_mib | 0 | 0 |
