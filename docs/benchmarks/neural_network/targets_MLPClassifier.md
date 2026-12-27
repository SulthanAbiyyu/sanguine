---
schema: sanguine-bench/v1
case: targets_MLPClassifier
module: neural_network
features: neural_network.MLPClassifier
workload: 4000 rows, 20 columns, 5 labels, 20 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-07
max_abs_error: 6.11e-16
max_rel_error: 6.11e-16
heap_allocs_per_run: 4524
heap_bytes_per_run: 233981560
---

# targets_MLPClassifier

4000 rows, 20 columns, 5 labels, 20 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 13 | 23.8585 | 23.761 | 24.0526 | 23.8157 | 99.7521 | 410.096 | 79.7685 | 9.67188 | 2.375 |
| sklearn | 5 | 78.5635 | 78.4852 | 79.3371 | 67.6857 | 85.9023 | 902.575 | 254.868 | 141.125 | 3.45312 |
| sklearn_1t | 5 | 79.5445 | 79.2686 | 82.97 | 72.592 | 90.3064 | 903.409 | 268.782 | 140.984 | 3.32812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.2929 | 3.33401 |
| cpu_ms | 2.84206 | 3.04807 |
| minstructions | 2.20089 | 2.20292 |
| peak_rss_mib | 14.5913 | 14.5767 |
| work_rss_mib | 1.45395 | 1.40132 |
