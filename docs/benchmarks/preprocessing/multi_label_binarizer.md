---
schema: sanguine-bench/v1
case: multi_label_binarizer
module: preprocessing
features: preprocessing.MultiLabelBinarizer
workload: 10000 rows, 3 labels each, 20 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 15
heap_bytes_per_run: 2078480
---

# multi_label_binarizer

10000 rows, 3 labels each, 20 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 4593 | 0.064666 | 0.064208 | 0.068792 | 0.0652094 | 99.9911 | 1.50852 | 0.263038 | 10.5469 | 3.28125 |
| sklearn | 139 | 2.14588 | 2.11525 | 2.43908 | 1.72644 | 79.4273 | 52.1893 | 7.42522 | 137.016 | 1.9375 |
| sklearn_1t | 141 | 2.12858 | 2.08096 | 2.17408 | 1.73061 | 81.1562 | 52.2181 | 7.50604 | 137.312 | 2.26562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 33.184 | 32.9166 |
| cpu_ms | 26.4753 | 26.5393 |
| minstructions | 34.5962 | 34.6153 |
| peak_rss_mib | 12.9911 | 13.0193 |
| work_rss_mib | 0.590476 | 0.690476 |
