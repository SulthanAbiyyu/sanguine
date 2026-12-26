---
schema: sanguine-bench/v1
case: RepeatedKFold
module: model_selection
features: model_selection.RepeatedKFold
workload: 20000 rows, 5 splits, 10 times
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 862
heap_bytes_per_run: 17338424
---

# RepeatedKFold

20000 rows, 5 splits, 10 times

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 115 | 2.61925 | 2.58121 | 2.67937 | 2.62251 | 99.8518 | 56.7174 | 10.5719 | 7.32812 | 1.26562 |
| sklearn | 47 | 6.48958 | 6.43508 | 6.65175 | 5.17977 | 79.5459 | 69.6772 | 22.5546 | 140.531 | 0.03125 |
| sklearn_1t | 47 | 6.489 | 6.41983 | 6.59596 | 5.14671 | 79.2792 | 69.6763 | 22.4423 | 140.484 | 0.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.47765 | 2.47743 |
| cpu_ms | 1.97512 | 1.96251 |
| minstructions | 1.2285 | 1.22848 |
| peak_rss_mib | 19.177 | 19.1706 |
| work_rss_mib | 0.0246914 | 0.0246914 |
