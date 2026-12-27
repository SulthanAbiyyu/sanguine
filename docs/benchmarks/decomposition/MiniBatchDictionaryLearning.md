---
schema: sanguine-bench/v1
case: MiniBatchDictionaryLearning
module: decomposition
features: decomposition.MiniBatchDictionaryLearning
workload: 5000 rows, 64 columns, 20 words, up to 5 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.04e-14
max_rel_error: 2.04e-14
heap_allocs_per_run: 118492
heap_bytes_per_run: 84703760
---

# MiniBatchDictionaryLearning

5000 rows, 64 columns, 20 words, up to 5 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 16 | 19.882 | 18.9191 | 21.0079 | 94.6055 | 474.625 | 1092.79 | 322.314 | 22.4844 | 9.29688 |
| sklearn | 5 | 2838.49 | 2805.22 | 2951.03 | 2860.04 | 99.5526 | 49360.3 | 11466.3 | 148.016 | 4.89062 |
| sklearn_1t | 5 | 2840.95 | 2834.36 | 2898.76 | 2849.23 | 99.621 | 49486.2 | 11471.9 | 147.469 | 4.45312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 142.767 | 142.89 |
| cpu_ms | 30.2313 | 30.117 |
| minstructions | 45.1689 | 45.2841 |
| peak_rss_mib | 6.58304 | 6.55872 |
| work_rss_mib | 0.52605 | 0.478992 |
