---
schema: sanguine-bench/v1
case: TfidfTransformer
module: feature_extraction
features: feature_extraction.text.TfidfTransformer
workload: 2000 texts of 200 words, 20000 different ones
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.78e-17
max_rel_error: 2.78e-17
heap_allocs_per_run: 18
heap_bytes_per_run: 6672392
---

# TfidfTransformer

2000 texts of 200 words, 20000 different ones

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 375 | 0.797167 | 0.785583 | 0.823208 | 0.796519 | 99.4775 | 14.4364 | 3.21801 | 55.5938 | 9.23438 |
| sklearn | 31 | 9.80792 | 9.62233 | 10.0342 | 7.48078 | 76.1734 | 89.5797 | 34.3412 | 173.328 | 5.57812 |
| sklearn_1t | 31 | 9.84758 | 9.64162 | 10.0364 | 7.26675 | 73.6854 | 86.1823 | 33.7586 | 173.094 | 5.40625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 12.3035 | 12.3532 |
| cpu_ms | 9.39185 | 9.12314 |
| minstructions | 6.20512 | 5.96978 |
| peak_rss_mib | 3.11776 | 3.11355 |
| work_rss_mib | 0.604061 | 0.585448 |
