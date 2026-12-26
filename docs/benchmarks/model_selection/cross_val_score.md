---
schema: sanguine-bench/v1
case: cross_val_score
module: model_selection
features: model_selection.cross_val_score
workload: 20000 rows, 20 columns, 5 splits, ridge
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 156
heap_bytes_per_run: 18236824
---

# cross_val_score

20000 rows, 20 columns, 5 splits, ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 133 | 2.26737 | 2.25346 | 2.3095 | 2.26936 | 99.8874 | 51.6995 | 8.1064 | 12.8906 | 3.39062 |
| sklearn | 56 | 5.35071 | 5.26371 | 5.69708 | 4.36754 | 81.0987 | 96.5565 | 18.6654 | 148.266 | 5.21875 |
| sklearn_1t | 56 | 5.3965 | 5.29237 | 5.64704 | 4.37386 | 80.8718 | 96.9312 | 18.6088 | 148.234 | 5.10938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.35987 | 2.38006 |
| cpu_ms | 1.92457 | 1.92736 |
| minstructions | 1.86765 | 1.8749 |
| peak_rss_mib | 11.5018 | 11.4994 |
| work_rss_mib | 1.53917 | 1.50691 |
