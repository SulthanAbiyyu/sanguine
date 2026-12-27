---
schema: sanguine-bench/v1
case: MLPClassifier
module: neural_network
features: neural_network.MLPClassifier
workload: 4000 rows, 20 columns, three classes, 20 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-07
max_abs_error: 5.55e-16
max_rel_error: 5.55e-16
heap_allocs_per_run: 4133
heap_bytes_per_run: 225954764
---

# MLPClassifier

4000 rows, 20 columns, three classes, 20 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 14 | 22.4195 | 22.3128 | 22.5718 | 22.47 | 100.146 | 346.277 | 74.4808 | 9.375 | 2.14062 |
| sklearn | 5 | 75.134 | 74.2004 | 75.542 | 68.291 | 91.1892 | 902.938 | 253.73 | 141.188 | 3.60938 |
| sklearn_1t | 5 | 73.8295 | 73.607 | 75.1006 | 67.0132 | 90.3538 | 904.42 | 249.293 | 141.234 | 3.4375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.35127 | 3.29309 |
| cpu_ms | 3.03921 | 2.98234 |
| minstructions | 2.60756 | 2.61184 |
| peak_rss_mib | 15.06 | 15.065 |
| work_rss_mib | 1.68613 | 1.60584 |
