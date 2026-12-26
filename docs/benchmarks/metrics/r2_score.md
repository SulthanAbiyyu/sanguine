---
schema: sanguine-bench/v1
case: r2_score
module: metrics
features: metrics.r2_score
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# r2_score

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 7312 | 0.040875 | 0.04075 | 0.041 | 0.0409921 | 99.9554 | 1.57576 | 0.16568 | 4.03125 | 0.078125 |
| sklearn | 1255 | 0.238125 | 0.230667 | 0.246417 | 0.18828 | 78.8121 | 4.52184 | 0.814 | 134.547 | 0 |
| sklearn_1t | 1243 | 0.232416 | 0.224584 | 0.249584 | 0.173252 | 71.8555 | 4.53063 | 0.767858 | 135.672 | 0.203125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.82569 | 5.68602 |
| cpu_ms | 4.59309 | 4.22647 |
| minstructions | 2.86963 | 2.87521 |
| peak_rss_mib | 33.376 | 33.655 |
| work_rss_mib | 0 | 2.6 |
