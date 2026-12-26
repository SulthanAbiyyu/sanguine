---
schema: sanguine-bench/v1
case: QuadraticDiscriminantAnalysis
module: discriminant_analysis
features: discriminant_analysis.QuadraticDiscriminantAnalysis
workload: 20000 rows, 40 columns, 5 classes, fit and chances
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 1.66e-18
max_rel_error: 1.66e-18
heap_allocs_per_run: 21391
heap_bytes_per_run: 43794596
---

# QuadraticDiscriminantAnalysis

20000 rows, 40 columns, 5 classes, fit and chances

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 80 | 3.82673 | 3.385 | 3.88229 | 5.44316 | 144.326 | 97.0688 | 18.5966 | 22.9688 | 10.3906 |
| sklearn | 18 | 17.2527 | 17.0156 | 17.577 | 20.2537 | 117.279 | 297.129 | 73.6698 | 179.203 | 16.6094 |
| sklearn_1t | 17 | 17.7492 | 17.4911 | 36.6643 | 15.9567 | 83.6307 | 252.835 | 62.6795 | 182.391 | 19.8906 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.50848 | 4.63823 |
| cpu_ms | 3.72095 | 2.93152 |
| minstructions | 3.06102 | 2.6047 |
| peak_rss_mib | 7.80204 | 7.94082 |
| work_rss_mib | 1.5985 | 1.91429 |
