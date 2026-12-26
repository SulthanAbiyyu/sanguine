---
schema: sanguine-bench/v1
case: k_bins_discretizer
module: preprocessing
features: preprocessing.KBinsDiscretizer
workload: 20000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 164
heap_bytes_per_run: 8445344
---

# k_bins_discretizer

20000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 107 | 2.80675 | 2.79071 | 2.84442 | 2.80907 | 99.8902 | 90.4538 | 11.3346 | 11.2656 | 3.60938 |
| sklearn | 55 | 5.43313 | 5.36008 | 5.78913 | 4.52412 | 82.5137 | 30.1826 | 19.5224 | 138.297 | 3.07812 |
| sklearn_1t | 50 | 5.75058 | 5.39738 | 7.72133 | 4.90186 | 81.1124 | 32.7078 | 20.5881 | 139.281 | 3.95312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.93574 | 2.04884 |
| cpu_ms | 1.61054 | 1.74501 |
| minstructions | 0.33368 | 0.361597 |
| peak_rss_mib | 12.276 | 12.3634 |
| work_rss_mib | 0.852814 | 1.09524 |
