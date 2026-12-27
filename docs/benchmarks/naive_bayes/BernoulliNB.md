---
schema: sanguine-bench/v1
case: BernoulliNB
module: naive_bayes
features: naive_bayes.BernoulliNB
workload: 50000 rows, 20 columns, 5 classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 3.44e-15
max_rel_error: 3.44e-15
heap_allocs_per_run: 50050
heap_bytes_per_run: 41160764
---

# BernoulliNB

50000 rows, 20 columns, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 82 | 3.62173 | 3.54967 | 4.15562 | 3.71331 | 100.402 | 80.347 | 14.6562 | 39.6719 | 25.125 |
| sklearn | 18 | 16.7214 | 16.5233 | 18.2434 | 15.9083 | 94.4774 | 225.818 | 65.3364 | 171.234 | 12.25 |
| sklearn_1t | 18 | 16.7022 | 16.5803 | 17.0838 | 15.3106 | 91.3556 | 228.966 | 63.1145 | 171.375 | 12.375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.61698 | 4.61166 |
| cpu_ms | 4.28413 | 4.12317 |
| minstructions | 2.81053 | 2.84971 |
| peak_rss_mib | 4.31627 | 4.31981 |
| work_rss_mib | 0.487562 | 0.492537 |
