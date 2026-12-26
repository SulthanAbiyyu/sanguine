---
schema: sanguine-bench/v1
case: safe_sqr
module: utils
features: utils.safe_sqr
workload: 20000 rows, 10 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.78e-15
max_rel_error: 7.54e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 1600008
---

# safe_sqr

20000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 6866 | 0.042833 | 0.04075 | 0.0495 | 0.0436528 | 100.102 | 1.07812 | 0.172572 | 11.4844 | 3.5625 |
| sklearn | 4508 | 0.06575 | 0.05925 | 0.06925 | 0.0520506 | 78.4619 | 1.42186 | 0.227492 | 159.25 | 3.3125 |
| sklearn_1t | 4495 | 0.066 | 0.059958 | 0.069084 | 0.0463588 | 69.6788 | 1.42935 | 0.216944 | 159.156 | 3.15625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.53503 | 1.54087 |
| cpu_ms | 1.19238 | 1.06199 |
| minstructions | 1.31883 | 1.32578 |
| peak_rss_mib | 13.8667 | 13.8585 |
| work_rss_mib | 0.929825 | 0.885965 |
