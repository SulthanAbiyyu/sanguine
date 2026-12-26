---
schema: sanguine-bench/v1
case: CalibrationDisplay
module: calibration
features: calibration.CalibrationDisplay
workload: 1000000 rows, 20 bins; no drawing on either side
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 16
heap_bytes_per_run: 2672
---

# CalibrationDisplay

1000000 rows, 20 bins; no drawing on either side

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 50 | 6.08133 | 5.95838 | 6.29233 | 6.06071 | 99.4113 | 54.3825 | 24.021 | 36.5938 | 0.0625 |
| sklearn | 11 | 29.3483 | 29.2201 | 29.489 | 21.607 | 73.6007 | 236.006 | 99.3296 | 185.844 | 16.2656 |
| sklearn_1t | 11 | 29.7547 | 29.499 | 30.3615 | 18.6473 | 62.6216 | 233.8 | 90.7257 | 185.75 | 16.0938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.82596 | 4.89279 |
| cpu_ms | 3.5651 | 3.07675 |
| minstructions | 4.33974 | 4.29918 |
| peak_rss_mib | 5.07857 | 5.076 |
| work_rss_mib | 260.25 | 257.5 |
