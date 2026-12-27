---
schema: sanguine-bench/v1
case: sparse_DummyClassifier
module: dummy
features: dummy.DummyClassifier
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 12
heap_bytes_per_run: 1770012
---

# sparse_DummyClassifier

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 999 | 0.296 | 0.278625 | 0.327125 | 0.29926 | 99.6356 | 4.79697 | 1.18868 | 46.4844 | 2.14062 |
| sklearn | 227 | 1.31529 | 1.30317 | 1.3805 | 1.07791 | 81.4132 | 19.8044 | 4.7202 | 184.953 | 0.84375 |
| sklearn_1t | 228 | 1.31342 | 1.30333 | 1.32717 | 1.09736 | 83.4152 | 19.8644 | 4.78664 | 185.016 | 0.9375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.44355 | 4.43722 |
| cpu_ms | 3.60193 | 3.66691 |
| minstructions | 4.12853 | 4.14103 |
| peak_rss_mib | 3.97882 | 3.98017 |
| work_rss_mib | 0.394161 | 0.437956 |
