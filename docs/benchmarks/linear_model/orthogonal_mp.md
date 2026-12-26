---
schema: sanguine-bench/v1
case: orthogonal_mp
module: linear_model
features: linear_model.orthogonal_mp
workload: 20000 rows, 100 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 6e-14
max_rel_error: 1.6e-14
heap_allocs_per_run: 179
heap_bytes_per_run: 442868
---

# orthogonal_mp

20000 rows, 100 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 292 | 1.01954 | 1.00771 | 1.07546 | 1.0254 | 99.7156 | 14.9366 | 4.05462 | 23.2188 | 1.48438 |
| sklearn | 55 | 5.46179 | 5.29725 | 5.81921 | 4.41027 | 80.1613 | 35.695 | 18.1398 | 169.906 | 15.3906 |
| sklearn_1t | 56 | 5.36112 | 5.21304 | 5.58175 | 4.4164 | 82.2283 | 35.3743 | 18.2665 | 169.969 | 15.3281 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.35711 | 5.25837 |
| cpu_ms | 4.30101 | 4.30699 |
| minstructions | 2.38977 | 2.36831 |
| peak_rss_mib | 7.31763 | 7.32032 |
| work_rss_mib | 10.3684 | 10.3263 |
