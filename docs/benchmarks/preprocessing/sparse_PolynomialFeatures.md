---
schema: sanguine-bench/v1
case: sparse_PolynomialFeatures
module: preprocessing
features: preprocessing.PolynomialFeatures
workload: 20000 rows, 1000 columns, 20 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 41
heap_bytes_per_run: 74186576
---

# sparse_PolynomialFeatures

20000 rows, 1000 columns, 20 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 60 | 4.90781 | 4.78283 | 6.08254 | 5.10369 | 100.201 | 140.736 | 20.1487 | 128.125 | 106.188 |
| sklearn | 36 | 8.26942 | 8.02037 | 9.43954 | 7.7183 | 92.1653 | 152.285 | 31.6096 | 346.062 | 189.641 |
| sklearn_1t | 37 | 8.06 | 7.88471 | 9.61954 | 6.72255 | 81.8837 | 147.372 | 28.8128 | 346.109 | 189.484 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.68495 | 1.64228 |
| cpu_ms | 1.5123 | 1.31719 |
| minstructions | 1.08206 | 1.04715 |
| peak_rss_mib | 2.70098 | 2.70134 |
| work_rss_mib | 1.7859 | 1.78443 |
