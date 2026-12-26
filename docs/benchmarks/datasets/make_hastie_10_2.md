---
schema: sanguine-bench/v1
case: make_hastie_10_2
module: datasets
features: datasets.make_hastie_10_2
workload: 100000 rows
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 20
heap_bytes_per_run: 10902872
---

# make_hastie_10_2

100000 rows

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 53 | 5.67 | 5.63004 | 5.76996 | 5.6843 | 99.9323 | 119.02 | 22.9766 | 16.375 | 10.25 |
| sklearn | 27 | 11.0147 | 10.9655 | 11.9423 | 9.99725 | 89.5158 | 173.429 | 41.8213 | 159.266 | 14.6406 |
| sklearn_1t | 28 | 11.047 | 10.9889 | 11.1988 | 9.21352 | 83.1577 | 174.024 | 40.0607 | 158.594 | 13.8906 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.94264 | 1.94833 |
| cpu_ms | 1.75875 | 1.62087 |
| minstructions | 1.45714 | 1.46214 |
| peak_rss_mib | 9.72615 | 9.68511 |
| work_rss_mib | 1.42835 | 1.35518 |
