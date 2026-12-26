---
schema: sanguine-bench/v1
case: FixedThresholdClassifier
module: model_selection
features: model_selection.FixedThresholdClassifier
workload: 20000 rows, 20 columns, 2 classes, ridge
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 45
heap_bytes_per_run: 1306576
---

# FixedThresholdClassifier

20000 rows, 20 columns, 2 classes, ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 546 | 0.547916 | 0.542708 | 0.561333 | 0.548817 | 99.8176 | 13.7984 | 1.94896 | 10.4219 | 0.671875 |
| sklearn | 137 | 2.17133 | 2.10883 | 2.37929 | 1.64974 | 75.1282 | 37.2915 | 7.38563 | 149.375 | 5.9375 |
| sklearn_1t | 138 | 2.15821 | 2.10925 | 2.32879 | 1.61339 | 74.0445 | 36.6472 | 7.20031 | 149.5 | 6.04688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.96289 | 3.93894 |
| cpu_ms | 3.00599 | 2.93976 |
| minstructions | 2.7026 | 2.65591 |
| peak_rss_mib | 14.3328 | 14.3448 |
| work_rss_mib | 8.83721 | 9 |
