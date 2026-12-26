---
schema: sanguine-bench/v1
case: LogisticRegressionCV
module: linear_model
features: linear_model.LogisticRegressionCV
workload: 5000 rows, 20 columns, 2 classes, 5 splits, 10 penalties, tolerance 1e-6
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.001
max_abs_error: 0.000198
max_rel_error: 3.11e-05
heap_allocs_per_run: 12798
heap_bytes_per_run: 50128880
---

# LogisticRegressionCV

5000 rows, 20 columns, 2 classes, 5 splits, 10 penalties, tolerance 1e-6

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 22 | 13.9277 | 13.8618 | 14.037 | 13.8382 | 99.2718 | 338.412 | 53.1112 | 9.10938 | 1.75 |
| sklearn | 6 | 51.5595 | 51.0258 | 53.0748 | 39.459 | 76.0454 | 694.288 | 155.624 | 141.516 | 0 |
| sklearn_1t | 6 | 51.2895 | 50.4878 | 51.7606 | 37.6119 | 73.4572 | 684.02 | 146.545 | 141.703 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.70195 | 3.68257 |
| cpu_ms | 2.85145 | 2.71797 |
| minstructions | 2.0516 | 2.02126 |
| peak_rss_mib | 15.5352 | 15.5557 |
| work_rss_mib | 0 | 0 |
