---
schema: sanguine-bench/v1
case: make_s_curve
module: datasets
features: datasets.make_s_curve
workload: 1000000 rows, noise
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4.44e-16
max_rel_error: 4.44e-16
heap_allocs_per_run: 67
heap_bytes_per_run: 162337728
---

# make_s_curve

1000000 rows, noise

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 11 | 27.3584 | 27.0497 | 31.166 | 28.2407 | 101.72 | 606.106 | 113.597 | 128.219 | 122.094 |
| sklearn | 6 | 53.87 | 53.7305 | 54.8781 | 44.7027 | 82.6491 | 750.685 | 194.823 | 258.172 | 113.516 |
| sklearn_1t | 6 | 54.0291 | 53.2589 | 54.8294 | 46.6401 | 86.4514 | 755.462 | 198.131 | 258.312 | 113.547 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.96905 | 1.97486 |
| cpu_ms | 1.58292 | 1.65152 |
| minstructions | 1.23854 | 1.24642 |
| peak_rss_mib | 2.01353 | 2.01462 |
| work_rss_mib | 0.929741 | 0.929997 |
