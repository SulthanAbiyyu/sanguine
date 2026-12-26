---
schema: sanguine-bench/v1
case: PredictionErrorDisplay
module: metrics
features: metrics.PredictionErrorDisplay
workload: 50000 rows drawn out of 100000; no drawing on either side
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 33
heap_bytes_per_run: 2502968
---

# PredictionErrorDisplay

50000 rows drawn out of 100000; no drawing on either side

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1229 | 0.243125 | 0.236208 | 0.252 | 0.243418 | 99.6732 | 4.21566 | 0.983812 | 11.3438 | 0.390625 |
| sklearn | 872 | 0.342167 | 0.335333 | 0.356959 | 0.253829 | 73.8176 | 5.9044 | 1.14663 | 154.922 | 0.140625 |
| sklearn_1t | 783 | 0.348792 | 0.336583 | 0.51625 | 0.277376 | 72.4598 | 5.87839 | 1.20055 | 156.547 | 1.875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.40737 | 1.43462 |
| cpu_ms | 1.04277 | 1.13951 |
| minstructions | 1.40059 | 1.39442 |
| peak_rss_mib | 13.657 | 13.8003 |
| work_rss_mib | 0.36 | 4.8 |
