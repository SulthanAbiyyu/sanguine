---
schema: sanguine-bench/v1
case: chi2_kernel
module: metrics
features: metrics.pairwise.chi2_kernel
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.39e-17
max_rel_error: 1.39e-17
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# chi2_kernel

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 246 | 1.21408 | 1.19463 | 1.26854 | 11.0527 | 904.49 | 110.223 | 36.0293 | 18.4375 | 15.7812 |
| sklearn | 21 | 14.772 | 14.728 | 15.1864 | 12.3017 | 82.9262 | 346.981 | 52.7214 | 148.719 | 14.8438 |
| sklearn_1t | 20 | 14.8664 | 14.7248 | 18.7218 | 14.6375 | 93.4569 | 346.426 | 58.7892 | 149.234 | 15.2969 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 12.1672 | 12.245 |
| cpu_ms | 1.11301 | 1.32434 |
| minstructions | 3.14799 | 3.14295 |
| peak_rss_mib | 8.0661 | 8.09407 |
| work_rss_mib | 0.940594 | 0.969307 |
