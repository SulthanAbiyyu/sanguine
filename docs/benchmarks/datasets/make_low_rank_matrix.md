---
schema: sanguine-bench/v1
case: make_low_rank_matrix
module: datasets
features: datasets.make_low_rank_matrix
workload: 1000 rows, 200 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 5.2e-17
max_rel_error: 5.2e-17
heap_allocs_per_run: 478
heap_bytes_per_run: 16308832
---

# make_low_rank_matrix

1000 rows, 200 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 57 | 5.28925 | 5.221 | 5.38663 | 5.29724 | 100.014 | 98.325 | 20.7827 | 13.7188 | 7.57812 |
| sklearn | 44 | 6.53954 | 6.45667 | 7.55962 | 6.10042 | 88.876 | 80.9304 | 23.0818 | 155.547 | 10.7812 |
| sklearn_1t | 47 | 6.44779 | 6.29246 | 6.76667 | 5.47573 | 84.5918 | 75.8939 | 20.9266 | 149.438 | 4.82812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.23638 | 1.21904 |
| cpu_ms | 1.15162 | 1.03369 |
| minstructions | 0.82309 | 0.771868 |
| peak_rss_mib | 11.3383 | 10.8929 |
| work_rss_mib | 1.42268 | 0.637113 |
