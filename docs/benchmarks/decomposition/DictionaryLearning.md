---
schema: sanguine-bench/v1
case: DictionaryLearning
module: decomposition
features: decomposition.DictionaryLearning
workload: 1000 rows, 64 columns, 20 words, 10 rounds
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 5.27e-15
max_rel_error: 5.27e-15
heap_allocs_per_run: 139146
heap_bytes_per_run: 49163944
---

# DictionaryLearning

1000 rows, 64 columns, 20 words, 10 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 25 | 12.4599 | 12.2282 | 12.8618 | 77.1128 | 616.675 | 868.03 | 249.82 | 11.6094 | 3.89062 |
| sklearn | 5 | 2294.24 | 2276.6 | 2317.29 | 2296.39 | 100.14 | 40047.2 | 9237.65 | 152.078 | 2.07812 |
| sklearn_1t | 5 | 2283.52 | 2275.92 | 2302.98 | 2261.12 | 98.9271 | 40052.3 | 9151.32 | 151.266 | 1.15625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 184.13 | 183.27 |
| cpu_ms | 29.7796 | 29.3222 |
| minstructions | 46.1358 | 46.1416 |
| peak_rss_mib | 13.0996 | 13.0296 |
| work_rss_mib | 0.534137 | 0.297189 |
