---
schema: sanguine-bench/v1
case: CountVectorizer
module: feature_extraction
features: feature_extraction.text.CountVectorizer
workload: 2000 texts of 200 words, 20000 different ones
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 713
heap_bytes_per_run: 17637340
---

# CountVectorizer

2000 texts of 200 words, 20000 different ones

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 37 | 8.32779 | 8.107 | 8.418 | 23.363 | 281.754 | 273.139 | 81.1133 | 61.0625 | 52.8906 |
| sklearn | 5 | 89.116 | 88.5004 | 89.3892 | 76.8573 | 86.366 | 1670.68 | 327.525 | 168.141 | 10.9219 |
| sklearn_1t | 5 | 89.5834 | 88.4582 | 90.1906 | 80.2522 | 89.7516 | 1707.86 | 335.286 | 168.031 | 10.7188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.701 | 10.7572 |
| cpu_ms | 3.2897 | 3.43501 |
| minstructions | 6.11661 | 6.25274 |
| peak_rss_mib | 2.75358 | 2.75179 |
| work_rss_mib | 0.206499 | 0.202659 |
