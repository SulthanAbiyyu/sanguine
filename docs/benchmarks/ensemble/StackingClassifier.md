---
schema: sanguine-bench/v1
case: StackingClassifier
module: ensemble
features: ensemble.StackingClassifier
workload: 20000 rows, 20 columns, 3 classes, logistic regression, naive Bayes and a tree, 5 splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 51427
heap_bytes_per_run: 163504084
---

# StackingClassifier

20000 rows, 20 columns, 3 classes, logistic regression, naive Bayes and a tree, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 187.061 | 172.131 | 249.687 | 263.296 | 130.699 | 1503.13 | 500.511 | 38.0625 | 27.7188 |
| sklearn | 5 | 798.272 | 734.309 | 1481.13 | 1060.86 | 112.315 | 6899.83 | 2404.44 | 173.797 | 18.7656 |
| sklearn_1t | 5 | 1129.88 | 997.868 | 1565.12 | 781.977 | 63.3244 | 6880.35 | 1942.72 | 171.859 | 14.2188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.26744 | 6.04019 |
| cpu_ms | 4.02913 | 2.96995 |
| minstructions | 4.5903 | 4.57734 |
| peak_rss_mib | 4.56609 | 4.51519 |
| work_rss_mib | 0.677001 | 0.512965 |
