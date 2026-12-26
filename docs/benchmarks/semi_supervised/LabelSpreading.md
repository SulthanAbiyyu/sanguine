---
schema: sanguine-bench/v1
case: LabelSpreading
module: semi_supervised
features: semi_supervised.LabelSpreading
workload: 3000 rows, 5 columns, 3 classes, a fifth labeled
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.28e-15
max_rel_error: 2.28e-15
heap_allocs_per_run: 35
heap_bytes_per_run: 73342360
---

# LabelSpreading

3000 rows, 5 columns, 3 classes, a fifth labeled

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 19 | 15.7912 | 15.6387 | 17.8542 | 39.5842 | 247.998 | 493.273 | 135.668 | 77.5938 | 70.875 |
| sklearn | 6 | 55.7043 | 55.5553 | 56.0054 | 54.4029 | 97.6073 | 920.718 | 225.185 | 358.031 | 206.984 |
| sklearn_1t | 6 | 57.7005 | 57.6547 | 58.0274 | 54.2991 | 93.9861 | 936.373 | 225.543 | 357.062 | 206.062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.52755 | 3.65397 |
| cpu_ms | 1.37436 | 1.37174 |
| minstructions | 1.86655 | 1.89828 |
| peak_rss_mib | 4.61418 | 4.60169 |
| work_rss_mib | 2.92041 | 2.90741 |
