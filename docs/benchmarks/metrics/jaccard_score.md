---
schema: sanguine-bench/v1
case: jaccard_score
module: metrics
features: metrics.jaccard_score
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

# jaccard_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1370 | 0.212834 | 0.2125 | 0.23475 | 0.217605 | 99.3503 | 5.93427 | 0.869649 | 6.29688 | 0.1875 |
| sklearn | 99 | 2.97225 | 2.88404 | 3.34638 | 4.05055 | 133.25 | 63.8142 | 14.8155 | 139.141 | 3.71875 |
| sklearn_1t | 97 | 2.97046 | 2.88063 | 3.696 | 2.90517 | 93.9016 | 64.6532 | 11.7361 | 136.703 | 1.32812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 13.9651 | 13.9567 |
| cpu_ms | 18.6143 | 13.3507 |
| minstructions | 10.7535 | 10.8949 |
| peak_rss_mib | 22.0968 | 21.7097 |
| work_rss_mib | 19.8333 | 7.08333 |
