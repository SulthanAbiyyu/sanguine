---
schema: sanguine-bench/v1
case: fbeta_score
module: metrics
features: metrics.fbeta_score
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 15
heap_bytes_per_run: 6248
---

# fbeta_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1407 | 0.212833 | 0.212458 | 0.215458 | 0.212879 | 99.8382 | 5.93162 | 0.860311 | 6.32812 | 0.1875 |
| sklearn | 96 | 3.08133 | 2.92588 | 3.51658 | 2.64971 | 84.4604 | 64.2796 | 11.4833 | 135.219 | 0.171875 |
| sklearn_1t | 98 | 2.99356 | 2.91129 | 3.76308 | 3.33891 | 108.29 | 64.8531 | 13.4152 | 136.188 | 1.29688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 14.4777 | 14.0653 |
| cpu_ms | 12.447 | 15.6845 |
| minstructions | 10.8368 | 10.9335 |
| peak_rss_mib | 21.3679 | 21.521 |
| work_rss_mib | 0.916667 | 6.91667 |
