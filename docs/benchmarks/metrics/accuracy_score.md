---
schema: sanguine-bench/v1
case: accuracy_score
module: metrics
features: metrics.accuracy_score
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# accuracy_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 7525 | 0.039625 | 0.039541 | 0.039792 | 0.0398064 | 99.8944 | 1.57573 | 0.160865 | 6.1875 | 0.046875 |
| sklearn | 330 | 0.898645 | 0.888458 | 0.975 | 0.791816 | 87.0074 | 21.1719 | 3.3769 | 135.391 | 1.29688 |
| sklearn_1t | 319 | 0.902625 | 0.887125 | 1.13946 | 1.01418 | 107.661 | 21.3218 | 4.06674 | 135.078 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 22.6788 | 22.7792 |
| cpu_ms | 19.8917 | 25.4778 |
| minstructions | 13.4362 | 13.5313 |
| peak_rss_mib | 21.8813 | 21.8308 |
| work_rss_mib | 27.6667 | 0 |
