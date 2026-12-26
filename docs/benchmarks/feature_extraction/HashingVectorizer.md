---
schema: sanguine-bench/v1
case: HashingVectorizer
module: feature_extraction
features: feature_extraction.text.HashingVectorizer
workload: 2000 texts of 200 words, 20000 different ones
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 393
heap_bytes_per_run: 8187464
---

# HashingVectorizer

2000 texts of 200 words, 20000 different ones

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 135 | 2.22442 | 2.172 | 2.296 | 12.3757 | 554.453 | 170.138 | 41.3539 | 38.0781 | 29.8594 |
| sklearn | 5 | 65.3723 | 64.9481 | 66.518 | 53.455 | 81.5648 | 1585.65 | 231.518 | 167.062 | 9.73438 |
| sklearn_1t | 5 | 64.308 | 64.2455 | 65.239 | 52.835 | 81.7716 | 1557.77 | 228.563 | 167.156 | 9.98438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 29.3885 | 28.9101 |
| cpu_ms | 4.31937 | 4.26927 |
| minstructions | 9.31979 | 9.15591 |
| peak_rss_mib | 4.38736 | 4.38982 |
| work_rss_mib | 0.326007 | 0.33438 |
