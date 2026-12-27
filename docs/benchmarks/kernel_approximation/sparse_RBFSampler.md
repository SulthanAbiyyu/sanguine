---
schema: sanguine-bench/v1
case: sparse_RBFSampler
module: kernel_approximation
features: kernel_approximation.RBFSampler
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 5.46e-14
max_rel_error: 5.46e-14
heap_allocs_per_run: 18
heap_bytes_per_run: 36010816
---

# sparse_RBFSampler

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 26 | 11.5559 | 10.2155 | 12.4047 | 54.9835 | 471.28 | 534.176 | 147.631 | 91.0781 | 46.7656 |
| sklearn | 8 | 41.4249 | 40.5877 | 43.1172 | 43.191 | 103.599 | 486.055 | 142.015 | 213 | 30.4375 |
| sklearn_1t | 7 | 47.1649 | 45.8816 | 48.8427 | 58.5226 | 123.44 | 480.019 | 154.214 | 213.438 | 30.7812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.58473 | 4.08144 |
| cpu_ms | 0.785527 | 1.06437 |
| minstructions | 0.909915 | 0.898615 |
| peak_rss_mib | 2.33865 | 2.34346 |
| work_rss_mib | 0.650852 | 0.658202 |
