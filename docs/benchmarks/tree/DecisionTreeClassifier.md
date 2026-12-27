---
schema: sanguine-bench/v1
case: DecisionTreeClassifier
module: tree
features: tree.DecisionTreeClassifier
workload: 20000 rows, 20 columns, 3 classes, fully grown, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 8850
heap_bytes_per_run: 15631576
---

# DecisionTreeClassifier

20000 rows, 20 columns, 3 classes, fully grown, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 25.4531 | 25.2911 | 25.6886 | 40.0782 | 157.423 | 631.896 | 147.265 | 23.7969 | 13.6094 |
| sklearn | 5 | 279.807 | 279.094 | 295.13 | 271.085 | 95.8822 | 2252.15 | 1103.12 | 143.391 | 2.35938 |
| sklearn_1t | 5 | 279.968 | 279.315 | 280.925 | 270.823 | 96.7105 | 2275.53 | 1106.05 | 143.312 | 2.53125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.993 | 10.9994 |
| cpu_ms | 6.76391 | 6.75738 |
| minstructions | 3.56411 | 3.60112 |
| peak_rss_mib | 6.02561 | 6.02232 |
| work_rss_mib | 0.173364 | 0.185993 |
