---
schema: sanguine-bench/v1
case: LabelPropagation
module: semi_supervised
features: semi_supervised.LabelPropagation
workload: 3000 rows, 5 columns, 3 classes, a fifth labeled
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.22e-15
max_rel_error: 1.22e-15
heap_allocs_per_run: 754
heap_bytes_per_run: 146221768
---

# LabelPropagation

3000 rows, 5 columns, 3 classes, a fifth labeled

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 765.856 | 763.949 | 781.865 | 788.922 | 102.6 | 7200.96 | 3077.54 | 108.141 | 101.438 |
| sklearn | 5 | 1191.16 | 1190.62 | 1191.98 | 1183.26 | 99.335 | 11264.3 | 4666.34 | 220.438 | 68.0156 |
| sklearn_1t | 5 | 1212.92 | 1201.91 | 1222.05 | 1210.59 | 99.8985 | 11270.1 | 4760.21 | 220.297 | 69.1094 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.55533 | 1.58375 |
| cpu_ms | 1.49985 | 1.53449 |
| minstructions | 1.56428 | 1.56508 |
| peak_rss_mib | 2.03843 | 2.03713 |
| work_rss_mib | 0.670518 | 0.6813 |
