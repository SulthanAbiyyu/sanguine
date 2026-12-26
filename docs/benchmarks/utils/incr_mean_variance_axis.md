---
schema: sanguine-bench/v1
case: incr_mean_variance_axis
module: utils
features: utils.sparsefuncs.incr_mean_variance_axis
workload: 100000 rows with 20 values each, 1000 columns, after as many before
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 9.99e-16
max_rel_error: 9.99e-16
heap_allocs_per_run: 71
heap_bytes_per_run: 327024
---

# incr_mean_variance_axis

100000 rows with 20 values each, 1000 columns, after as many before

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 310 | 0.923208 | 0.899167 | 1.18617 | 5.71819 | 589.887 | 112.513 | 18.1126 | 54.6719 | 0.40625 |
| sklearn | 93 | 3.06363 | 3.04438 | 3.96846 | 1.78505 | 55.2033 | 81.4762 | 8.28306 | 226 | 0 |
| sklearn_1t | 98 | 3.06775 | 3.04783 | 3.10425 | 1.51781 | 49.369 | 82.7967 | 8.17174 | 226.016 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.31846 | 3.32292 |
| cpu_ms | 0.312171 | 0.265435 |
| minstructions | 0.724149 | 0.735885 |
| peak_rss_mib | 4.13375 | 4.13404 |
| work_rss_mib | 0 | 0 |
