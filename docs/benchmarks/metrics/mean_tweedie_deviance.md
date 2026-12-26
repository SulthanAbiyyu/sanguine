---
schema: sanguine-bench/v1
case: mean_tweedie_deviance
module: metrics
features: metrics.mean_tweedie_deviance
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-11
max_abs_error: 2.08e-17
max_rel_error: 2.08e-17
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# mean_tweedie_deviance

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 325 | 0.915042 | 0.908083 | 0.968625 | 0.921383 | 99.6275 | 17.1532 | 3.69993 | 5.09375 | 0.03125 |
| sklearn | 321 | 0.934167 | 0.9035 | 0.98175 | 0.806966 | 86.1617 | 24.8368 | 3.45567 | 134.922 | 0 |
| sklearn_1t | 323 | 0.933209 | 0.882625 | 0.977667 | 0.850497 | 91.3363 | 25.1091 | 3.5653 | 134.953 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.0209 | 1.01985 |
| cpu_ms | 0.87582 | 0.923065 |
| minstructions | 1.44794 | 1.46382 |
| peak_rss_mib | 26.4877 | 26.4939 |
| work_rss_mib | 0 | 0 |
