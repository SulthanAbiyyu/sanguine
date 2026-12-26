---
schema: sanguine-bench/v1
case: make_sparse_spd_matrix
module: datasets
features: datasets.make_sparse_spd_matrix
workload: 200 rows
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 8.88e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 408
heap_bytes_per_run: 1772752
---

# make_sparse_spd_matrix

200 rows

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1500 | 0.198542 | 0.194375 | 0.2085 | 0.199584 | 99.7644 | 3.575 | 0.80703 | 7.53125 | 1.39062 |
| sklearn | 518 | 0.574729 | 0.564125 | 0.601041 | 0.451027 | 77.8448 | 8.9938 | 1.9895 | 144.516 | 0 |
| sklearn_1t | 512 | 0.5825 | 0.573875 | 0.599292 | 0.453764 | 77.4634 | 8.98058 | 1.9994 | 144.703 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.89475 | 2.93389 |
| cpu_ms | 2.25983 | 2.27355 |
| minstructions | 2.51575 | 2.51205 |
| peak_rss_mib | 19.1888 | 19.2137 |
| work_rss_mib | 0 | 0 |
