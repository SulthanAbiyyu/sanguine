---
schema: sanguine-bench/v1
case: VarianceThreshold
module: feature_selection
features: feature_selection.VarianceThreshold
workload: 20000 rows, 100 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.38e-14
max_rel_error: 2.37e-14
heap_allocs_per_run: 26
heap_bytes_per_run: 11824
---

# VarianceThreshold

20000 rows, 100 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 663 | 0.455042 | 0.405958 | 0.466875 | 0.787733 | 174.086 | 21.6069 | 2.61425 | 22.6094 | 0.734375 |
| sklearn | 57 | 5.26262 | 5.17579 | 5.37083 | 4.52129 | 85.7507 | 109.718 | 17.7104 | 184.078 | 18.0938 |
| sklearn_1t | 57 | 5.26375 | 5.19588 | 5.37958 | 4.43769 | 84.1955 | 110.398 | 18.8276 | 184.406 | 18.3125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 11.5651 | 11.5676 |
| cpu_ms | 5.73962 | 5.63349 |
| minstructions | 5.07792 | 5.10939 |
| peak_rss_mib | 8.14167 | 8.15619 |
| work_rss_mib | 24.6383 | 24.9362 |
