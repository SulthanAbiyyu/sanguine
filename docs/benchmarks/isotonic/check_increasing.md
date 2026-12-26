---
schema: sanguine-bench/v1
case: check_increasing
module: isotonic
features: isotonic.check_increasing
workload: 100000 rows
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 43
heap_bytes_per_run: 10791296
---

# check_increasing

100000 rows

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 96 | 3.15806 | 2.91838 | 3.21312 | 3.11238 | 99.5286 | 54.8121 | 12.5696 | 11.8438 | 3.3125 |
| sklearn | 18 | 17.2768 | 17.1492 | 19.2872 | 12.8226 | 73.7039 | 123.461 | 56.4235 | 147.094 | 7.98438 |
| sklearn_1t | 18 | 17.2098 | 17.0588 | 17.304 | 13.1867 | 76.6595 | 130.114 | 57.6104 | 146.766 | 5.89062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.47071 | 5.44947 |
| cpu_ms | 4.11986 | 4.23686 |
| minstructions | 2.25244 | 2.37382 |
| peak_rss_mib | 12.4195 | 12.3918 |
| work_rss_mib | 2.41038 | 1.7783 |
