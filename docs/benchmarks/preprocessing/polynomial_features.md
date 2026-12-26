---
schema: sanguine-bench/v1
case: polynomial_features
module: preprocessing
features: preprocessing.PolynomialFeatures
workload: 20000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.2e-15
max_rel_error: 1.2e-15
heap_allocs_per_run: 15
heap_bytes_per_run: 45765376
---

# polynomial_features

20000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 74 | 4.05723 | 4.02504 | 4.36429 | 4.14595 | 101.017 | 124.184 | 16.7618 | 95.0625 | 87.4062 |
| sklearn | 33 | 9.07629 | 8.88183 | 9.7295 | 7.23071 | 78.295 | 93.5183 | 31.7488 | 224.062 | 88.0312 |
| sklearn_1t | 33 | 9.04196 | 8.84529 | 9.43358 | 7.19897 | 78.4102 | 94.0036 | 31.8501 | 223.938 | 88.5312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.23707 | 2.2286 |
| cpu_ms | 1.74404 | 1.73639 |
| minstructions | 0.753065 | 0.756973 |
| peak_rss_mib | 2.357 | 2.35569 |
| work_rss_mib | 1.00715 | 1.01287 |
