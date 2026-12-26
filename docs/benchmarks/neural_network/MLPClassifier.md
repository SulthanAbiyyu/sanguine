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
| sanguine | 12 | 25.2866 | 25.1058 | 25.6732 | 25.3108 | 99.9599 | 372.213 | 86.0062 | 8.98438 | 1.84375 |
| sklearn | 5 | 75.1822 | 74.2233 | 75.5507 | 58.3172 | 77.7812 | 906.814 | 225.789 | 157.531 | 2.9375 |
| sklearn_1t | 5 | 76.4777 | 75.6134 | 80.463 | 62.918 | 81.0983 | 886.679 | 237.348 | 157.734 | 1.98438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.9732 | 3.02443 |
| cpu_ms | 2.30405 | 2.48582 |
| minstructions | 2.43627 | 2.38218 |
| peak_rss_mib | 17.5339 | 17.5565 |
| work_rss_mib | 1.59322 | 1.07627 |
