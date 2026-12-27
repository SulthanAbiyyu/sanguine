---
schema: sanguine-bench/v1
case: RandomForestClassifier
module: ensemble
features: ensemble.RandomForestClassifier
workload: 10000 rows, 20 columns, 3 classes, 100 trees, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 16011
heap_bytes_per_run: 59374464
---

# RandomForestClassifier

10000 rows, 20 columns, 3 classes, 100 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 82.3748 | 79.1947 | 83.4736 | 721.485 | 882 | 9168.95 | 2377.07 | 78.5312 | 70.0312 |
| sklearn | 5 | 2035.41 | 2023.9 | 2063.6 | 2031.73 | 99.5256 | 17251.7 | 8237.95 | 178.5 | 39.3125 |
| sklearn_1t | 5 | 2048.08 | 2041.68 | 2091.25 | 2053.02 | 99.6874 | 17290.5 | 8317.77 | 177.266 | 38 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 24.7091 | 24.8629 |
| cpu_ms | 2.81604 | 2.84555 |
| minstructions | 1.88154 | 1.88577 |
| peak_rss_mib | 2.27298 | 2.25726 |
| work_rss_mib | 0.561357 | 0.542615 |
