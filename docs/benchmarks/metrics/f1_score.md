---
schema: sanguine-bench/v1
case: f1_score
module: metrics
features: metrics.f1_score
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 15
heap_bytes_per_run: 6248
---

# f1_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1384 | 0.212959 | 0.212583 | 0.224916 | 0.216 | 99.6163 | 5.93325 | 0.86729 | 6.29688 | 0.15625 |
| sklearn | 101 | 2.93083 | 2.90817 | 3.20842 | 2.30386 | 77.4614 | 63.7843 | 10.2321 | 135.422 | 0.015625 |
| sklearn_1t | 99 | 2.95192 | 2.92167 | 3.47929 | 3.48086 | 114.078 | 65.529 | 13.7513 | 135.922 | 0.515625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 13.7624 | 13.8614 |
| cpu_ms | 10.666 | 16.1151 |
| minstructions | 10.7503 | 11.0444 |
| peak_rss_mib | 21.5062 | 21.5856 |
| work_rss_mib | 0.1 | 3.3 |
