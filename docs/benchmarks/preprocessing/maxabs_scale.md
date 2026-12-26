---
schema: sanguine-bench/v1
case: maxabs_scale
module: preprocessing
features: preprocessing.maxabs_scale
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 12
heap_bytes_per_run: 3201584
---

# maxabs_scale

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 813 | 0.37 | 0.351208 | 0.379417 | 0.369598 | 100.159 | 11.5756 | 1.49296 | 15.6094 | 6.42188 |
| sklearn | 464 | 0.645458 | 0.63825 | 0.658209 | 0.533727 | 82.4281 | 14.5579 | 2.33519 | 147.828 | 6.09375 |
| sklearn_1t | 459 | 0.647 | 0.639625 | 0.672542 | 0.573404 | 87.7134 | 14.4722 | 2.43591 | 147.953 | 6.39062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.74448 | 1.74865 |
| cpu_ms | 1.44407 | 1.55143 |
| minstructions | 1.25763 | 1.25023 |
| peak_rss_mib | 9.47047 | 9.47848 |
| work_rss_mib | 0.948905 | 0.995134 |
