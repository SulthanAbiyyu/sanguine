---
schema: sanguine-bench/v1
case: ClassifierChain
module: multioutput
features: multioutput.ClassifierChain
workload: 20000 rows, 20 columns, 8 targets, LogisticRegression
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 4584
heap_bytes_per_run: 100227408
---

# ClassifierChain

20000 rows, 20 columns, 8 targets, LogisticRegression

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 24.8641 | 24.2285 | 28.5225 | 24.9855 | 99.3098 | 661.421 | 98.8263 | 48.0938 | 37.2656 |
| sklearn | 5 | 115.838 | 114.564 | 116.565 | 90.9633 | 78.6694 | 1733.04 | 382.248 | 193.812 | 35.7031 |
| sklearn_1t | 5 | 114.701 | 114.317 | 115.256 | 95.5703 | 83.2648 | 1743.08 | 396.174 | 193.719 | 35.5 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.65885 | 4.6131 |
| cpu_ms | 3.64064 | 3.82503 |
| minstructions | 2.62018 | 2.63536 |
| peak_rss_mib | 4.02989 | 4.02794 |
| work_rss_mib | 0.958071 | 0.952621 |
