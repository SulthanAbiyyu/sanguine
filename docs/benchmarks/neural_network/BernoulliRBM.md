---
schema: sanguine-bench/v1
case: BernoulliRBM
module: neural_network
features: neural_network.BernoulliRBM
workload: 2000 rows, 64 columns, 5 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 5.69e-16
max_rel_error: 5.69e-16
heap_allocs_per_run: 25020
heap_bytes_per_run: 96588504
---

# BernoulliRBM

2000 rows, 64 columns, 5 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 18 | 16.8914 | 16.7535 | 17.1773 | 16.8667 | 99.7684 | 266.996 | 54.9455 | 8.8125 | 0.40625 |
| sklearn | 7 | 41.7027 | 40.915 | 53.6778 | 35.4591 | 81.4453 | 651.834 | 129.839 | 154.359 | 0.28125 |
| sklearn_1t | 8 | 41.4947 | 40.8215 | 41.862 | 34.684 | 83.7516 | 658.295 | 129.085 | 154.312 | 0.265625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.46888 | 2.45656 |
| cpu_ms | 2.10231 | 2.05636 |
| minstructions | 2.44136 | 2.46557 |
| peak_rss_mib | 17.516 | 17.5106 |
| work_rss_mib | 0.692308 | 0.653846 |
