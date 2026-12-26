---
schema: sanguine-bench/v1
case: rand_score
module: metrics
features: metrics.rand_score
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

# rand_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 510 | 0.587479 | 0.584875 | 0.598833 | 0.588546 | 99.8727 | 10.292 | 2.37828 | 6.25 | 0.109375 |
| sklearn | 54 | 5.61058 | 5.53463 | 5.9155 | 4.38227 | 77.5499 | 63.9142 | 19.5146 | 137.906 | 2.75 |
| sklearn_1t | 54 | 5.58117 | 5.49712 | 5.77492 | 4.39649 | 78.4009 | 66.3879 | 19.8464 | 137.969 | 2.64062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.55027 | 9.5002 |
| cpu_ms | 7.44593 | 7.47009 |
| minstructions | 6.21006 | 6.45042 |
| peak_rss_mib | 22.065 | 22.075 |
| work_rss_mib | 25.1429 | 24.1429 |
