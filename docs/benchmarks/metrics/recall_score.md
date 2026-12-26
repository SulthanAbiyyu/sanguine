---
schema: sanguine-bench/v1
case: recall_score
module: metrics
features: metrics.recall_score
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 15
heap_bytes_per_run: 6248
---

# recall_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1401 | 0.212916 | 0.212375 | 0.220917 | 0.213984 | 99.9323 | 5.93125 | 0.86289 | 6.29688 | 0.171875 |
| sklearn | 92 | 3.24519 | 3.22658 | 3.3585 | 2.71992 | 83.1495 | 64.4346 | 11.6793 | 135.531 | 0.171875 |
| sklearn_1t | 101 | 2.94975 | 2.91342 | 3.08304 | 2.21639 | 74.4887 | 64.571 | 9.97636 | 135.219 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 15.2416 | 13.8541 |
| cpu_ms | 12.7109 | 10.3577 |
| minstructions | 10.8636 | 10.8866 |
| peak_rss_mib | 21.5236 | 21.4739 |
| work_rss_mib | 1 | 0 |
