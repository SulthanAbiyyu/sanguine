---
schema: sanguine-bench/v1
case: warm_RandomForestClassifier
module: ensemble
features: ensemble.RandomForestClassifier
workload: 10000 rows, 20 columns, 50 trees and then 50 more, fit twice and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 16488
heap_bytes_per_run: 67086948
---

# warm_RandomForestClassifier

10000 rows, 20 columns, 50 trees and then 50 more, fit twice and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 86.725 | 83.6272 | 91.4521 | 734.276 | 839.452 | 9367.49 | 2421 | 88.6562 | 80.2344 |
| sklearn | 5 | 2071.14 | 2051.05 | 2099.04 | 2064.02 | 99.4714 | 17257 | 8302.02 | 178.203 | 38.9688 |
| sklearn_1t | 5 | 2087.43 | 2056.46 | 2246.39 | 2106.78 | 99.4934 | 17287.3 | 8397.07 | 180.062 | 40.9375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 23.8818 | 24.0695 |
| cpu_ms | 2.81095 | 2.86919 |
| minstructions | 1.84222 | 1.84545 |
| peak_rss_mib | 2.01005 | 2.03102 |
| work_rss_mib | 0.485686 | 0.510224 |
