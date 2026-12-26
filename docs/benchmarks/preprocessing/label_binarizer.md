---
schema: sanguine-bench/v1
case: label_binarizer
module: preprocessing
features: preprocessing.LabelBinarizer
workload: 100000 labels, 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 9
heap_bytes_per_run: 8004632
---

# label_binarizer

100000 labels, 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1769 | 0.16825 | 0.167292 | 0.177083 | 0.169647 | 100.053 | 3.53614 | 0.685329 | 23.2812 | 15.5781 |
| sklearn | 62 | 4.8466 | 4.75338 | 5.08096 | 3.74137 | 76.6346 | 58.1737 | 16.6251 | 150.422 | 15.125 |
| sklearn_1t | 62 | 4.83119 | 4.74263 | 5.30408 | 4.45859 | 90.8455 | 57.8895 | 18.4182 | 151.453 | 16.3906 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 28.806 | 28.7143 |
| cpu_ms | 22.0538 | 26.2816 |
| minstructions | 16.4512 | 16.3708 |
| peak_rss_mib | 6.46107 | 6.50537 |
| work_rss_mib | 0.970913 | 1.05216 |
