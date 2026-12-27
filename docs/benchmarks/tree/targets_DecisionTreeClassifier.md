---
schema: sanguine-bench/v1
case: targets_DecisionTreeClassifier
module: tree
features: tree.DecisionTreeClassifier
workload: 20000 rows, 20 columns, 3 targets with 3, 2 and 2 classes, fully grown, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 14126
heap_bytes_per_run: 24080292
---

# targets_DecisionTreeClassifier

20000 rows, 20 columns, 3 targets with 3, 2 and 2 classes, fully grown, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 93.8892 | 92.1123 | 109.015 | 129.043 | 133.776 | 1815.46 | 485.284 | 27.8438 | 17.3438 |
| sklearn | 5 | 332.401 | 330.942 | 333.462 | 316.656 | 95.2913 | 3136.42 | 1293.51 | 147.625 | 5.89062 |
| sklearn_1t | 5 | 333.714 | 332.337 | 348.274 | 322.75 | 96.0094 | 3144.8 | 1309.04 | 148.391 | 6.9375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.54035 | 3.55433 |
| cpu_ms | 2.45387 | 2.5011 |
| minstructions | 1.72761 | 1.73223 |
| peak_rss_mib | 5.30191 | 5.32941 |
| work_rss_mib | 0.33964 | 0.4 |
