---
schema: sanguine-bench/v1
case: DetCurveDisplay
module: metrics
features: metrics.DetCurveDisplay
workload: 50000 binary labels and distinct scores; no drawing on either side
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 97
heap_bytes_per_run: 7892568
---

# DetCurveDisplay

50000 binary labels and distinct scores; no drawing on either side

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 350 | 0.852146 | 0.829083 | 0.898833 | 0.855425 | 99.7539 | 18.129 | 3.45625 | 11.9062 | 4.10938 |
| sklearn | 68 | 4.45688 | 4.41525 | 4.52446 | 3.14723 | 70.5437 | 42.0138 | 14.4172 | 156.797 | 1.48438 |
| sklearn_1t | 67 | 4.49096 | 4.41488 | 4.70958 | 3.82266 | 84.636 | 43.3785 | 16.1746 | 157.75 | 2.60938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.23018 | 5.27017 |
| cpu_ms | 3.67915 | 4.46873 |
| minstructions | 2.31749 | 2.39277 |
| peak_rss_mib | 13.1693 | 13.2493 |
| work_rss_mib | 0.361217 | 0.634981 |
