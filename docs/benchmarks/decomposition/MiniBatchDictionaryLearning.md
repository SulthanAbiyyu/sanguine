---
schema: sanguine-bench/v1
case: MiniBatchDictionaryLearning
module: decomposition
features: decomposition.MiniBatchDictionaryLearning
workload: 5000 rows, 64 columns, 20 words, up to 5 rounds
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.06e-14
max_rel_error: 2.06e-14
heap_allocs_per_run: 83128
heap_bytes_per_run: 78126720
---

# MiniBatchDictionaryLearning

5000 rows, 64 columns, 20 words, up to 5 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 16 | 19.7047 | 18.6138 | 20.3268 | 93.2119 | 473.47 | 1085.61 | 317.809 | 22.0312 | 9 |
| sklearn | 5 | 2801.17 | 2797.34 | 2837.86 | 2805.17 | 99.6578 | 49426.2 | 11313.9 | 159.766 | 5.45312 |
| sklearn_1t | 5 | 2828.83 | 2816.8 | 2857.93 | 2822.33 | 99.5729 | 49384.7 | 11384.3 | 159.359 | 5.23438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 142.158 | 143.562 |
| cpu_ms | 30.0946 | 30.2786 |
| minstructions | 45.5284 | 45.4902 |
| peak_rss_mib | 7.25177 | 7.23333 |
| work_rss_mib | 0.605903 | 0.581597 |
