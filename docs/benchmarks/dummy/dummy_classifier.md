---
schema: sanguine-bench/v1
case: dummy_classifier
module: dummy
features: dummy.DummyClassifier
workload: 100000 rows, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 26
heap_bytes_per_run: 2907268
---

# dummy_classifier

100000 rows, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 172 | 1.68498 | 1.62154 | 2.0575 | 1.72314 | 98.4084 | 23.6998 | 6.82067 | 10.4688 | 2.76562 |
| sklearn | 37 | 8.18429 | 8.09767 | 8.376 | 6.74313 | 82.1022 | 108.519 | 29.4567 | 144.547 | 10.3281 |
| sklearn_1t | 37 | 8.15392 | 8.0565 | 8.37546 | 6.60874 | 80.6952 | 108.442 | 29.186 | 144.359 | 10.3438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.85721 | 4.83918 |
| cpu_ms | 3.91327 | 3.83528 |
| minstructions | 4.57889 | 4.57565 |
| peak_rss_mib | 13.8075 | 13.7896 |
| work_rss_mib | 3.73446 | 3.74011 |
