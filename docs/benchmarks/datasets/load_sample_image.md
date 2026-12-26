---
schema: sanguine-bench/v1
case: load_sample_image
module: datasets
features: datasets.load_sample_image
workload: china.jpg, 640 by 427
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 37
heap_bytes_per_run: 19366247
---

# load_sample_image

china.jpg, 640 by 427

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 186 | 1.59415 | 1.54579 | 1.80529 | 1.62526 | 100.392 | 31.8715 | 6.50648 | 28.5469 | 22.1562 |
| sklearn | 117 | 2.55863 | 2.49533 | 2.72221 | 2.51633 | 97.6951 | 36.1527 | 10.335 | 148.047 | 12.3281 |
| sklearn_1t | 116 | 2.51075 | 2.45938 | 2.86421 | 3.32711 | 128.09 | 37.5656 | 12.8429 | 151.344 | 15.7031 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.60501 | 1.57498 |
| cpu_ms | 1.54827 | 2.04713 |
| minstructions | 1.13433 | 1.17866 |
| peak_rss_mib | 5.1861 | 5.30159 |
| work_rss_mib | 0.556417 | 0.708745 |
