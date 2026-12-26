---
schema: sanguine-bench/v1
case: non_negative_factorization
module: decomposition
features: decomposition.non_negative_factorization
workload: 2000 rows, 200 columns, 10 parts, Kullback-Leibler, up to 50 rounds
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 3.18e-12
max_rel_error: 1.2e-15
heap_allocs_per_run: 1099
heap_bytes_per_run: 374465592
---

# non_negative_factorization

2000 rows, 200 columns, 10 parts, Kullback-Leibler, up to 50 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 11 | 27.315 | 27.1868 | 27.6007 | 81.4663 | 298.202 | 861.227 | 272.258 | 18.5469 | 2.75 |
| sklearn | 8 | 41.053 | 40.8913 | 41.3009 | 34.619 | 84.2792 | 778.435 | 142.973 | 171.328 | 12.9062 |
| sklearn_1t | 8 | 40.9791 | 40.6773 | 41.1597 | 31.9633 | 78.0565 | 772.318 | 135.591 | 170.984 | 12.4375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.50295 | 1.50024 |
| cpu_ms | 0.424949 | 0.39235 |
| minstructions | 0.903868 | 0.896765 |
| peak_rss_mib | 9.23757 | 9.21904 |
| work_rss_mib | 4.69318 | 4.52273 |
