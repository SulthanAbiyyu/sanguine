---
schema: sanguine-bench/v1
case: Nystroem
module: kernel_approximation
features: kernel_approximation.Nystroem
workload: 20000 rows, 20 columns, 300 rows picked
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-07
max_abs_error: 2.89e-15
max_rel_error: 2.89e-15
heap_allocs_per_run: 2380
heap_bytes_per_run: 117069480
---

# Nystroem

20000 rows, 20 columns, 300 rows picked

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 19 | 16.4102 | 16.1386 | 18.7653 | 53.6013 | 323.48 | 535.765 | 176.567 | 155.406 | 146.031 |
| sklearn | 9 | 35.7721 | 35.6052 | 38.3616 | 37.9231 | 105.014 | 591.156 | 149.169 | 297.828 | 143.672 |
| sklearn_1t | 8 | 37.3427 | 37.1787 | 39.6368 | 30.7838 | 81.7849 | 591.772 | 133.282 | 296.562 | 142.297 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.17987 | 2.27558 |
| cpu_ms | 0.707503 | 0.57431 |
| minstructions | 1.10339 | 1.10454 |
| peak_rss_mib | 1.91645 | 1.9083 |
| work_rss_mib | 0.983843 | 0.974428 |
