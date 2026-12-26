---
schema: sanguine-bench/v1
case: RocCurveDisplay
module: metrics
features: metrics.RocCurveDisplay
workload: 50000 binary labels and distinct scores; no drawing on either side
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-15
max_rel_error: 1.11e-15
heap_allocs_per_run: 85
heap_bytes_per_run: 6754016
---

# RocCurveDisplay

50000 binary labels and distinct scores; no drawing on either side

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 349 | 0.846708 | 0.818083 | 0.940458 | 0.859797 | 99.8378 | 17.7604 | 3.47346 | 10.9219 | 3.1875 |
| sklearn | 64 | 4.66898 | 4.60175 | 4.88317 | 3.63472 | 77.1966 | 40.8501 | 16.2049 | 156.5 | 1.90625 |
| sklearn_1t | 64 | 4.69562 | 4.61346 | 4.89475 | 3.88782 | 82.3958 | 43.686 | 17.1884 | 156.594 | 2.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.51427 | 5.54574 |
| cpu_ms | 4.22742 | 4.52178 |
| minstructions | 2.30006 | 2.45974 |
| peak_rss_mib | 14.329 | 14.3376 |
| work_rss_mib | 0.598039 | 0.647059 |
