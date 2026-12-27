---
schema: sanguine-bench/v1
case: targets_DecisionTreeRegressor
module: tree
features: tree.DecisionTreeRegressor
workload: 20000 rows, 20 columns, 3 targets, at least 5 rows per leaf, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 13459
heap_bytes_per_run: 16887244
---

# targets_DecisionTreeRegressor

20000 rows, 20 columns, 3 targets, at least 5 rows per leaf, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10 | 32.3861 | 32.29 | 32.5913 | 47.3606 | 146.136 | 1019.34 | 178.187 | 24.2969 | 13.8125 |
| sklearn | 5 | 226.149 | 225.552 | 231.697 | 222.178 | 97.7999 | 2008.62 | 901.036 | 144.219 | 3.40625 |
| sklearn_1t | 5 | 228.231 | 226.803 | 234.217 | 222.841 | 97.0478 | 2020.37 | 903.265 | 144.25 | 3.26562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.9829 | 7.04721 |
| cpu_ms | 4.6912 | 4.7052 |
| minstructions | 1.97052 | 1.98205 |
| peak_rss_mib | 5.93569 | 5.93698 |
| work_rss_mib | 0.246606 | 0.236425 |
