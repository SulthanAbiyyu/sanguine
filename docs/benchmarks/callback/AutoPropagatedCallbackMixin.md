---
schema: sanguine-bench/v1
case: AutoPropagatedCallbackMixin
module: callback
features: callback.AutoPropagatedCallbackMixin
workload: 100 tasks with 100 tasks inside each
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 10102
heap_bytes_per_run: 323328
---

# AutoPropagatedCallbackMixin

100 tasks with 100 tasks inside each

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2195 | 0.135541 | 0.13525 | 0.143083 | 0.136105 | 99.6048 | 3.98034 | 0.550298 | 6.67188 | 0.359375 |
| sklearn | 12 | 26.3543 | 25.9419 | 26.8418 | 21.054 | 79.8125 | 607.015 | 92.006 | 154.375 | 0.09375 |
| sklearn_1t | 12 | 26.9415 | 26.6605 | 27.3425 | 21.3728 | 79.34 | 614.687 | 93.2764 | 154.406 | 0.171875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 194.437 | 198.77 |
| cpu_ms | 154.69 | 157.032 |
| minstructions | 152.504 | 154.431 |
| peak_rss_mib | 23.1382 | 23.1429 |
| work_rss_mib | 0.26087 | 0.478261 |
