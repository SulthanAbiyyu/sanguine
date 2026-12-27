---
schema: sanguine-bench/v1
case: sparse_RandomForestClassifier
module: ensemble
features: ensemble.RandomForestClassifier
workload: 20000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 725
heap_bytes_per_run: 86272780
---

# sparse_RandomForestClassifier

20000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 406.613 | 342.899 | 434.918 | 3543.65 | 891.864 | 28556.8 | 7439.99 | 109.359 | 71.0938 |
| sklearn | 5 | 3671.44 | 2542.23 | 7036.44 | 3524.39 | 89.8237 | 26550.5 | 10830.5 | 224.594 | 51.2812 |
| sklearn_1t | 5 | 3622.88 | 3384.16 | 3698.77 | 3574.71 | 100.628 | 26520.7 | 10618 | 214.672 | 41.2812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.02933 | 8.90991 |
| cpu_ms | 0.994563 | 1.00876 |
| minstructions | 0.929745 | 0.928702 |
| peak_rss_mib | 2.05372 | 1.96299 |
| work_rss_mib | 0.721319 | 0.580659 |
