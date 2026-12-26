---
schema: sanguine-bench/v1
case: OneVsOneClassifier
module: multiclass
features: multiclass.OneVsOneClassifier
workload: 5000 rows, 20 columns, 6 classes, LogisticRegression
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 9858
heap_bytes_per_run: 13071896
---

# OneVsOneClassifier

5000 rows, 20 columns, 6 classes, LogisticRegression

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 56 | 5.41815 | 5.36958 | 5.50542 | 5.41321 | 99.7735 | 142.206 | 21.013 | 8.90625 | 1.60938 |
| sklearn | 12 | 26.7791 | 26.3513 | 27.3079 | 21.5026 | 80.2471 | 376.94 | 79.7629 | 151.828 | 1.03125 |
| sklearn_1t | 12 | 26.7871 | 26.0774 | 27.4628 | 22.4707 | 84.1622 | 367.434 | 82.6991 | 151.688 | 0.859375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.94248 | 4.94396 |
| cpu_ms | 3.97225 | 4.15108 |
| minstructions | 2.65067 | 2.58382 |
| peak_rss_mib | 17.0474 | 17.0316 |
| work_rss_mib | 0.640777 | 0.533981 |
