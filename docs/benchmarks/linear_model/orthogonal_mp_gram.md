---
schema: sanguine-bench/v1
case: orthogonal_mp_gram
module: linear_model
features: linear_model.orthogonal_mp_gram
workload: 100 columns, 20 used
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 9.77e-15
max_rel_error: 2.28e-15
heap_allocs_per_run: 171
heap_bytes_per_run: 200036
---

# orthogonal_mp_gram

100 columns, 20 used

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.015542 | 0.015083 | 0.015959 | 0.0155733 | 99.5029 | 0.3216 | 0.0629341 | 7.42188 | 0.3125 |
| sklearn | 1060 | 0.264687 | 0.25275 | 0.36975 | 0.230394 | 81.481 | 4.1449 | 0.881978 | 140.141 | 0 |
| sklearn_1t | 1147 | 0.259583 | 0.251083 | 0.272125 | 0.215715 | 82.5812 | 4.13975 | 0.849392 | 140.25 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 17.0305 | 16.702 |
| cpu_ms | 14.7941 | 13.8516 |
| minstructions | 12.8884 | 12.8723 |
| peak_rss_mib | 18.8821 | 18.8968 |
| work_rss_mib | 0 | 0 |
