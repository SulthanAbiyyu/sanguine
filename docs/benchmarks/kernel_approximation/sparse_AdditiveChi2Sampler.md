---
schema: sanguine-bench/v1
case: sparse_AdditiveChi2Sampler
module: kernel_approximation
features: kernel_approximation.AdditiveChi2Sampler
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 39
heap_bytes_per_run: 76293680
---

# sparse_AdditiveChi2Sampler

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 36 | 7.85952 | 7.12975 | 12.9389 | 32.5286 | 387.869 | 284.852 | 87.9312 | 177.688 | 133.328 |
| sklearn | 16 | 20.0015 | 19.2201 | 20.8838 | 1.79147 | 8.98679 | 229.605 | 69.7192 | 304.578 | 122.078 |
| sklearn_1t | 18 | 17.3975 | 17.2752 | 19.2806 | 0 | 0 | 229.071 | 62.0467 | 304.453 | 121.859 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.54487 | 2.21355 |
| cpu_ms | 0.0550738 | 0 |
| minstructions | 0.806052 | 0.804175 |
| peak_rss_mib | 1.71412 | 1.71342 |
| work_rss_mib | 0.915622 | 0.913981 |
