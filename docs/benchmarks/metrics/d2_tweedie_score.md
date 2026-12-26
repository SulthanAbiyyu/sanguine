---
schema: sanguine-bench/v1
case: d2_tweedie_score
module: metrics
features: metrics.d2_tweedie_score
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2
heap_bytes_per_run: 800072
---

# d2_tweedie_score

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 560 | 0.534042 | 0.533625 | 0.546584 | 0.536693 | 100.063 | 11.9533 | 2.16495 | 5.125 | 0.046875 |
| sklearn | 266 | 1.12558 | 1.11237 | 1.14825 | 1.13642 | 100.676 | 23.5113 | 4.67326 | 135.531 | 1.15625 |
| sklearn_1t | 265 | 1.129 | 1.11733 | 1.15046 | 1.01939 | 90.0453 | 23.1552 | 4.35355 | 135.141 | 0.609375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.10767 | 2.11407 |
| cpu_ms | 2.11745 | 1.89938 |
| minstructions | 1.96693 | 1.93714 |
| peak_rss_mib | 26.4451 | 26.3689 |
| work_rss_mib | 24.6667 | 13 |
