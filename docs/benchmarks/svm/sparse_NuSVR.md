---
schema: sanguine-bench/v1
case: sparse_NuSVR
module: svm
features: svm.NuSVR
workload: 1000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.01
max_abs_error: 1.93e-07
max_rel_error: 1.09e-07
heap_allocs_per_run: 2149
heap_bytes_per_run: 53547160
---

# sparse_NuSVR

1000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 26 | 11.7157 | 10.7689 | 12.3819 | 20.1116 | 173.91 | 237.477 | 54.9857 | 20.6406 | 12.4062 |
| sklearn | 5 | 315.686 | 311.324 | 327.415 | 292.095 | 92.2436 | 2308.99 | 1245.14 | 142.969 | 5.07812 |
| sklearn_1t | 5 | 311.067 | 310.022 | 312.07 | 255.507 | 82.165 | 2341.27 | 1248.71 | 143.078 | 5.3125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 26.9456 | 26.5513 |
| cpu_ms | 14.5237 | 12.7045 |
| minstructions | 9.723 | 9.85896 |
| peak_rss_mib | 6.92657 | 6.93187 |
| work_rss_mib | 0.40932 | 0.428212 |
