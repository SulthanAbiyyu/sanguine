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
heap_allocs_per_run: 6532
heap_bytes_per_run: 226757956
---

# MLPClassifier

4000 rows, 20 columns, three classes, 20 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 14 | 22.5943 | 22.4815 | 22.808 | 22.6453 | 100.214 | 343.919 | 74.9257 | 9.375 | 2.14062 |
| sklearn | 5 | 76.33 | 74.9062 | 76.6585 | 68.7505 | 90.6431 | 918.797 | 252.631 | 139.203 | 3.35938 |
| sklearn_1t | 5 | 74.4254 | 74.0662 | 90.1118 | 70.0427 | 90.0403 | 909.298 | 255.456 | 139.469 | 3.875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.37829 | 3.294 |
| cpu_ms | 3.03597 | 3.09303 |
| minstructions | 2.67155 | 2.64393 |
| peak_rss_mib | 14.8483 | 14.8767 |
| work_rss_mib | 1.56934 | 1.81022 |
