---
schema: sanguine-bench/v1
case: make_multilabel_classification
module: datasets
features: datasets.make_multilabel_classification
workload: 2000 rows, 20 columns, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 4907
heap_bytes_per_run: 1764536
---

# make_multilabel_classification

2000 rows, 20 columns, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 249 | 1.19742 | 1.185 | 1.24008 | 1.20038 | 99.6179 | 15.1813 | 4.86124 | 7.3125 | 1.17188 |
| sklearn | 15 | 21.1081 | 20.9126 | 21.9789 | 18.6066 | 87.7884 | 383.706 | 78.1809 | 144.625 | 0 |
| sklearn_1t | 15 | 20.9798 | 20.7409 | 21.6567 | 18.3006 | 86.9377 | 383.405 | 78.4823 | 144.875 | 0.203125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 17.628 | 17.5209 |
| cpu_ms | 15.5006 | 15.2457 |
| minstructions | 25.2749 | 25.255 |
| peak_rss_mib | 19.7778 | 19.812 |
| work_rss_mib | 0 | 0.173333 |
