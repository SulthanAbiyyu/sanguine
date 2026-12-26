---
schema: sanguine-bench/v1
case: ConfusionMatrixDisplay
module: metrics
features: metrics.ConfusionMatrixDisplay
workload: 100000 labels in 10 classes; no drawing on either side
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 20
heap_bytes_per_run: 3210600
---

# ConfusionMatrixDisplay

100000 labels in 10 classes; no drawing on either side

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 904 | 0.329458 | 0.328041 | 0.343667 | 0.330427 | 99.5537 | 8.56911 | 1.33727 | 12.8125 | 1.92188 |
| sklearn | 283 | 1.04087 | 1.02579 | 1.13763 | 0.762461 | 71.8674 | 22.6023 | 3.49239 | 154.562 | 0.09375 |
| sklearn_1t | 284 | 1.0404 | 1.02329 | 1.14058 | 0.783179 | 74.1499 | 23.1614 | 3.54236 | 154.484 | 0.140625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.15936 | 3.1579 |
| cpu_ms | 2.30751 | 2.37021 |
| minstructions | 2.63764 | 2.7029 |
| peak_rss_mib | 12.0634 | 12.0573 |
| work_rss_mib | 0.0487805 | 0.0731707 |
