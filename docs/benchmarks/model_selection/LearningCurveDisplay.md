---
schema: sanguine-bench/v1
case: LearningCurveDisplay
module: model_selection
features: model_selection.LearningCurveDisplay
workload: Ridge on 20000 rows, 20 columns, 5 divisions; no drawing on either side
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 610
heap_bytes_per_run: 62469088
---

# LearningCurveDisplay

Ridge on 20000 rows, 20 columns, 5 divisions; no drawing on either side

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 46 | 6.64471 | 6.56829 | 6.73083 | 6.62194 | 99.584 | 131.607 | 24.0464 | 18.3906 | 8.59375 |
| sklearn | 13 | 24.3799 | 24.0271 | 24.8412 | 14.8641 | 60.9604 | 412.705 | 72.1323 | 166.344 | 7.39062 |
| sklearn_1t | 13 | 24.4353 | 23.9551 | 24.9186 | 14.5628 | 59.7024 | 408.807 | 70.2935 | 166.469 | 7.375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.66907 | 3.67741 |
| cpu_ms | 2.24467 | 2.19917 |
| minstructions | 3.1359 | 3.10628 |
| peak_rss_mib | 9.04503 | 9.05183 |
| work_rss_mib | 0.86 | 0.858182 |
