---
schema: sanguine-bench/v1
case: fetch_lfw_people_color
module: datasets
features: datasets.fetch_lfw_people
workload: people with 20 pictures or more, not funneled, 100 by 75, in color
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 8.38e-09
max_rel_error: 1.37e-15
heap_allocs_per_run: 21898
heap_bytes_per_run: 1353843755
---

# fetch_lfw_people_color

people with 20 pictures or more, not funneled, 100 by 75, in color

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 121.568 | 121.444 | 121.725 | 215.976 | 177.639 | 2015.67 | 801.005 | 1070.05 | 1063.61 |
| sklearn | 5 | 305.158 | 304.727 | 305.492 | 300.178 | 98.3738 | 3896.62 | 1223.07 | 917.359 | 518.984 |
| sklearn_1t | 5 | 304.774 | 304.255 | 305.708 | 303.829 | 99.6117 | 3901.35 | 1230.04 | 917.359 | 518.969 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.51019 | 2.50703 |
| cpu_ms | 1.38987 | 1.40677 |
| minstructions | 1.93316 | 1.93551 |
| peak_rss_mib | 0.857308 | 0.857308 |
| work_rss_mib | 0.487946 | 0.487932 |
