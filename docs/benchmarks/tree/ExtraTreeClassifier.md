---
schema: sanguine-bench/v1
case: ExtraTreeClassifier
module: tree
features: tree.ExtraTreeClassifier
workload: 50000 rows, 20 columns, 3 classes, fully grown, 4 columns per node, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 205
heap_bytes_per_run: 18244468
---

# ExtraTreeClassifier

50000 rows, 20 columns, 3 classes, fully grown, 4 columns per node, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 26.5273 | 26.2979 | 26.8511 | 32.9303 | 123.947 | 409.473 | 126.683 | 29.7969 | 14.5938 |
| sklearn | 7 | 43.1052 | 42.8438 | 44.2662 | 37.9176 | 87.4977 | 436.915 | 160.929 | 172.062 | 15.1719 |
| sklearn_1t | 7 | 43.5375 | 43.2692 | 44.0418 | 36.0478 | 82.7553 | 433.429 | 157.688 | 171.984 | 14.9844 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.62494 | 1.64123 |
| cpu_ms | 1.15145 | 1.09467 |
| minstructions | 1.06702 | 1.0585 |
| peak_rss_mib | 5.77451 | 5.77189 |
| work_rss_mib | 1.03961 | 1.02677 |
