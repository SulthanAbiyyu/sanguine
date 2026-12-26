---
schema: sanguine-bench/v1
case: dump_svmlight_file
module: datasets
features: datasets.dump_svmlight_file
workload: 20000 rows, 50 columns, written and read back
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 287
heap_bytes_per_run: 95344022
---

# dump_svmlight_file

20000 rows, 50 columns, written and read back

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 26.0093 | 23.739 | 33.2652 | 63.2475 | 237.949 | 1014.07 | 216.459 | 118.844 | 104.438 |
| sklearn | 5 | 313.118 | 309.671 | 319.299 | 287.113 | 91.5641 | 5571.68 | 1182.15 | 177.578 | 20.625 |
| sklearn_1t | 5 | 303.517 | 300.497 | 333.741 | 285.932 | 92.3826 | 5548.02 | 1183.73 | 177.594 | 20.75 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 12.0387 | 11.6696 |
| cpu_ms | 4.53952 | 4.52084 |
| minstructions | 5.49436 | 5.47103 |
| peak_rss_mib | 1.49422 | 1.49435 |
| work_rss_mib | 0.197487 | 0.198683 |
