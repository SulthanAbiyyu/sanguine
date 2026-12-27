---
schema: sanguine-bench/v1
case: ComplementNB
module: naive_bayes
features: naive_bayes.ComplementNB
workload: 50000 rows, 20 columns, 5 classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 8.99e-15
max_rel_error: 8.99e-15
heap_allocs_per_run: 50053
heap_bytes_per_run: 7611556
---

# ComplementNB

50000 rows, 20 columns, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 103 | 2.85842 | 2.80908 | 3.32063 | 2.92803 | 100.466 | 64.9612 | 11.5709 | 25.8906 | 11.2969 |
| sklearn | 49 | 6.10508 | 6.04779 | 6.32017 | 5.39306 | 87.8839 | 123.383 | 22.7125 | 171.391 | 12.4688 |
| sklearn_1t | 49 | 6.12204 | 6.05133 | 6.35883 | 5.38668 | 87.6019 | 123.152 | 22.7859 | 171.438 | 12.6094 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.13583 | 2.14176 |
| cpu_ms | 1.84187 | 1.83969 |
| minstructions | 1.89933 | 1.89578 |
| peak_rss_mib | 6.61979 | 6.62161 |
| work_rss_mib | 1.10373 | 1.11618 |
