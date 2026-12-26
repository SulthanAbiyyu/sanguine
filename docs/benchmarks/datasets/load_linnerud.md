---
schema: sanguine-bench/v1
case: load_linnerud
module: datasets
features: datasets.load_linnerud
workload: 20 rows, 3 columns, 3 targets
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 17
heap_bytes_per_run: 3376
---

# load_linnerud

20 rows, 3 columns, 3 targets

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.000583 | 0.0005 | 0.000625 | 0.00050225 | 85.7945 | 0.0151428 | 0.0022 | 6.76562 | 0.5625 |
| sklearn | 3466 | 0.085833 | 0.082791 | 0.089166 | 0.0689236 | 79.82 | 1.30363 | 0.304701 | 149.781 | 0 |
| sklearn_1t | 3265 | 0.089667 | 0.084458 | 0.10375 | 0.0770707 | 84.0799 | 1.29771 | 0.328814 | 149.828 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 147.226 | 153.803 |
| cpu_ms | 137.23 | 153.451 |
| minstructions | 86.0894 | 85.6984 |
| peak_rss_mib | 22.1386 | 22.1455 |
| work_rss_mib | 0 | 0 |
