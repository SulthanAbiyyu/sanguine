---
schema: sanguine-bench/v1
case: TfidfVectorizer
module: feature_extraction
features: feature_extraction.text.TfidfVectorizer
workload: 2000 texts of 200 words, 20000 different ones
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.78e-15
max_rel_error: 5.23e-16
heap_allocs_per_run: 1216
heap_bytes_per_run: 21975056
---

# TfidfVectorizer

2000 texts of 200 words, 20000 different ones

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 34 | 9.09569 | 8.85688 | 9.33529 | 24.2305 | 267.04 | 286.812 | 84.7229 | 60.8594 | 52.6719 |
| sklearn | 5 | 90.1392 | 89.9357 | 90.6488 | 85.9657 | 95.3396 | 1705.33 | 353.916 | 168.625 | 11.5312 |
| sklearn_1t | 5 | 90.1669 | 89.352 | 109.742 | 83.5002 | 88.8535 | 1706.88 | 345.372 | 168.234 | 10.9844 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.9101 | 9.91315 |
| cpu_ms | 3.54782 | 3.44607 |
| minstructions | 5.9458 | 5.95124 |
| peak_rss_mib | 2.77073 | 2.76431 |
| work_rss_mib | 0.218926 | 0.208543 |
