---
schema: sanguine-bench/v1
case: type_of_target
module: utils
features: utils.multiclass.type_of_target
workload: 1000000 labels, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# type_of_target

1000000 labels, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 874 | 0.341562 | 0.33925 | 0.356167 | 0.343505 | 100.014 | 13.0288 | 1.37968 | 28.875 | 0.09375 |
| sklearn | 59 | 5.14808 | 5.09788 | 5.26117 | 3.5291 | 68.4269 | 80.631 | 16.5415 | 172.969 | 8.39062 |
| sklearn_1t | 59 | 5.152 | 5.07879 | 5.39112 | 3.44478 | 66.669 | 78.9075 | 16.3061 | 172.906 | 8.23438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 15.0722 | 15.0836 |
| cpu_ms | 10.2738 | 10.0283 |
| minstructions | 6.18867 | 6.05638 |
| peak_rss_mib | 5.99026 | 5.9881 |
| work_rss_mib | 89.5 | 87.8333 |
