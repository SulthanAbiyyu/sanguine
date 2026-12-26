---
schema: sanguine-bench/v1
case: dict_learning
module: decomposition
features: decomposition.dict_learning
workload: 300 rows, 20 columns, 5 words, up to 100 rounds
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 1.67e-16
max_rel_error: 1.67e-16
heap_allocs_per_run: 10199
heap_bytes_per_run: 2186808
---

# dict_learning

300 rows, 20 columns, 5 words, up to 100 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 404 | 0.731458 | 0.641125 | 0.827083 | 1.91434 | 257.596 | 26.7752 | 6.46523 | 8.51562 | 1.84375 |
| sklearn | 7 | 49.4126 | 48.6232 | 50.176 | 41.832 | 84.6262 | 853.481 | 179.046 | 150.031 | 0.109375 |
| sklearn_1t | 7 | 49.3433 | 49.1321 | 49.7194 | 42.8331 | 86.7554 | 844.802 | 180.92 | 150.062 | 0.140625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 67.5535 | 67.4588 |
| cpu_ms | 21.852 | 22.3749 |
| minstructions | 31.8759 | 31.5517 |
| peak_rss_mib | 17.6183 | 17.622 |
| work_rss_mib | 0.059322 | 0.0762712 |
