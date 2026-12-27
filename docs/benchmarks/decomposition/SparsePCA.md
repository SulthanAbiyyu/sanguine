---
schema: sanguine-bench/v1
case: SparsePCA
module: decomposition
features: decomposition.SparsePCA
workload: 500 rows, 100 columns, 5 directions, up to 20 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.42e-15
max_rel_error: 1.42e-15
heap_allocs_per_run: 18777
heap_bytes_per_run: 15994208
---

# SparsePCA

500 rows, 100 columns, 5 directions, up to 20 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 75 | 4.04117 | 3.92971 | 4.13938 | 6.75579 | 167.005 | 127.842 | 24.384 | 11.9531 | 5 |
| sklearn | 5 | 228.785 | 226.507 | 229.749 | 219.832 | 96.1964 | 3964.38 | 895.781 | 139.766 | 2.28125 |
| sklearn_1t | 5 | 226.531 | 225.323 | 229.754 | 218.667 | 96.266 | 3963.86 | 891.061 | 139.438 | 1.8125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 56.6136 | 56.0558 |
| cpu_ms | 32.5398 | 32.3674 |
| minstructions | 31.0101 | 31.0061 |
| peak_rss_mib | 11.6928 | 11.6654 |
| work_rss_mib | 0.45625 | 0.3625 |
