---
schema: sanguine-bench/v1
case: sparse_GaussianRandomProjection
module: random_projection
features: random_projection.GaussianRandomProjection
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 1.78e-15
max_rel_error: 8.88e-16
heap_allocs_per_run: 6
heap_bytes_per_run: 40005616
---

# sparse_GaussianRandomProjection

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 39 | 7.66133 | 7.48358 | 8.46562 | 36.2652 | 466.82 | 418.769 | 116.144 | 91.0156 | 46.7188 |
| sklearn | 14 | 21.8538 | 21.2098 | 22.838 | 18.6237 | 85.4936 | 271.974 | 78.6819 | 212.969 | 30.4688 |
| sklearn_1t | 14 | 21.5435 | 21.0843 | 21.9707 | 17.378 | 80.5982 | 267.298 | 75.1801 | 212.844 | 30.5312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.85248 | 2.81198 |
| cpu_ms | 0.513541 | 0.479192 |
| minstructions | 0.649461 | 0.638295 |
| peak_rss_mib | 2.33991 | 2.33854 |
| work_rss_mib | 0.652174 | 0.653512 |
