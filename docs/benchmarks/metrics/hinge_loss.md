---
schema: sanguine-bench/v1
case: hinge_loss
module: metrics
features: metrics.hinge_loss
workload: 20000 samples, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2e-15
max_rel_error: 2e-15
heap_allocs_per_run: 6
heap_bytes_per_run: 84300
---

# hinge_loss

20000 samples, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1072 | 0.279583 | 0.273125 | 0.286 | 0.279808 | 99.9525 | 2.56885 | 1.13042 | 3 | 0.203125 |
| sklearn | 285 | 0.910375 | 0.837458 | 1.62125 | 1.39525 | 132.377 | 15.9641 | 5.03277 | 135.062 | 0 |
| sklearn_1t | 335 | 0.874083 | 0.83025 | 1.05392 | 0.948545 | 105.632 | 15.7078 | 3.80446 | 135.734 | 0.515625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.25619 | 3.12638 |
| cpu_ms | 4.98646 | 3.38998 |
| minstructions | 6.2145 | 6.11472 |
| peak_rss_mib | 45.0208 | 45.2448 |
| work_rss_mib | 0 | 2.53846 |
