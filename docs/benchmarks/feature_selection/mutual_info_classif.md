---
schema: sanguine-bench/v1
case: mutual_info_classif
module: feature_selection
features: feature_selection.mutual_info_classif
workload: 3000 rows, 8 columns, 4 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-07
max_abs_error: 1.88e-13
max_rel_error: 1.88e-13
heap_allocs_per_run: 125
heap_bytes_per_run: 1038512
---

# mutual_info_classif

3000 rows, 8 columns, 4 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 374 | 0.805083 | 0.725709 | 0.8425 | 4.31166 | 536.749 | 34.7596 | 14.9365 | 11.875 | 5.10938 |
| sklearn | 12 | 25.0603 | 24.9073 | 25.7499 | 22.5868 | 89.8781 | 428.954 | 95.3756 | 150.703 | 0.6875 |
| sklearn_1t | 12 | 25.0738 | 24.9593 | 25.3186 | 20.3855 | 81.167 | 427.769 | 88.8876 | 150.672 | 0.5 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 31.1276 | 31.1443 |
| cpu_ms | 5.23853 | 4.72798 |
| minstructions | 12.3406 | 12.3065 |
| peak_rss_mib | 12.6908 | 12.6882 |
| work_rss_mib | 0.134557 | 0.0978593 |
