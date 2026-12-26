---
schema: sanguine-bench/v1
case: check_cv
module: model_selection
features: model_selection.check_cv
workload: 200000 rows, 5 splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 109
heap_bytes_per_run: 13033265
---

# check_cv

200000 rows, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 115 | 2.58492 | 2.16675 | 2.97467 | 2.60552 | 99.6673 | 51.6494 | 10.5185 | 11.5312 | 1.25 |
| sklearn | 24 | 12.4821 | 12.3155 | 12.7729 | 10.4018 | 83.0767 | 156.139 | 45.1242 | 150.75 | 9.3125 |
| sklearn_1t | 24 | 12.5526 | 12.3947 | 13.1223 | 10.3255 | 81.8885 | 153.165 | 44.6192 | 150.797 | 9.17188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.82882 | 4.85611 |
| cpu_ms | 3.99222 | 3.96293 |
| minstructions | 3.02305 | 2.96547 |
| peak_rss_mib | 13.0732 | 13.0772 |
| work_rss_mib | 7.45 | 7.3375 |
