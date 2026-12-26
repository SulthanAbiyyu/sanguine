---
schema: sanguine-bench/v1
case: mean_pinball_loss
module: metrics
features: metrics.mean_pinball_loss
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.08e-17
max_rel_error: 2.08e-17
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# mean_pinball_loss

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.023375 | 0.018709 | 0.023584 | 0.0236445 | 99.9176 | 0.725793 | 0.0955768 | 4.04688 | 0.078125 |
| sklearn | 1089 | 0.27425 | 0.268333 | 0.283 | 0.225692 | 81.9525 | 5.09103 | 0.975567 | 135.234 | 0.296875 |
| sklearn_1t | 1091 | 0.273916 | 0.269209 | 0.281459 | 0.227084 | 82.6568 | 5.20862 | 0.985798 | 135.156 | 0.046875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 11.7326 | 11.7183 |
| cpu_ms | 9.5452 | 9.60409 |
| minstructions | 7.01444 | 7.17645 |
| peak_rss_mib | 33.417 | 33.3977 |
| work_rss_mib | 3.8 | 0.6 |
