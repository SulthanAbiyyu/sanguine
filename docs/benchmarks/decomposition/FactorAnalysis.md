---
schema: sanguine-bench/v1
case: FactorAnalysis
module: decomposition
features: decomposition.FactorAnalysis
workload: 5000 rows, 40 columns, 5 factors, with the likelihood of all rows
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 6.65e-12
max_rel_error: 8.2e-14
heap_allocs_per_run: 1291
heap_bytes_per_run: 2857584
---

# FactorAnalysis

5000 rows, 40 columns, 5 factors, with the likelihood of all rows

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 540 | 0.554 | 0.542417 | 0.57225 | 0.58986 | 106.06 | 12.3886 | 2.17466 | 11.1719 | 3.21875 |
| sklearn | 24 | 13.1125 | 12.2177 | 13.5726 | 20.0568 | 154.004 | 215.528 | 68.3195 | 159.422 | 8.0625 |
| sklearn_1t | 24 | 12.4114 | 12.2502 | 12.9363 | 11.6149 | 92.8892 | 167.272 | 41.2845 | 158.828 | 6.67188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 23.6687 | 22.4033 |
| cpu_ms | 34.0027 | 19.691 |
| minstructions | 17.3973 | 13.5021 |
| peak_rss_mib | 14.2699 | 14.2168 |
| work_rss_mib | 2.50485 | 2.07282 |
