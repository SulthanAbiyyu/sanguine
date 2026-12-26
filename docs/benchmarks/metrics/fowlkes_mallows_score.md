---
schema: sanguine-bench/v1
case: fowlkes_mallows_score
module: metrics
features: metrics.fowlkes_mallows_score
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 58
heap_bytes_per_run: 1218296
---

# fowlkes_mallows_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 510 | 0.586833 | 0.584834 | 0.599875 | 0.587959 | 99.8231 | 10.2913 | 2.37291 | 6.23438 | 0.078125 |
| sklearn | 54 | 5.60842 | 5.50658 | 5.91713 | 5.35936 | 94.8966 | 66.4344 | 22.1241 | 138.203 | 4.29688 |
| sklearn_1t | 53 | 5.66971 | 5.57496 | 5.79425 | 4.80578 | 84.4688 | 66.5861 | 20.7694 | 138.078 | 4.15625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.55709 | 9.66154 |
| cpu_ms | 9.1152 | 8.17366 |
| minstructions | 6.45539 | 6.47014 |
| peak_rss_mib | 22.1679 | 22.1479 |
| work_rss_mib | 55 | 53.2 |
