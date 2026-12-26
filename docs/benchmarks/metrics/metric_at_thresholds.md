---
schema: sanguine-bench/v1
case: metric_at_thresholds
module: metrics
features: metrics.metric_at_thresholds
workload: Accuracy at 500 thresholds
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 21
heap_bytes_per_run: 36824
---

# metric_at_thresholds

Accuracy at 500 thresholds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2268 | 0.131333 | 0.131 | 0.137459 | 0.132114 | 99.8936 | 4.72025 | 0.532518 | 2.375 | 0.4375 |
| sklearn | 6 | 54.2036 | 53.4892 | 54.8062 | 47.229 | 87.1887 | 963.884 | 200.544 | 133.766 | 0 |
| sklearn_1t | 6 | 52.981 | 52.5477 | 72.4023 | 49.1083 | 87.3129 | 958.471 | 203.65 | 133.812 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 412.719 | 403.409 |
| cpu_ms | 357.486 | 371.711 |
| minstructions | 204.202 | 203.055 |
| peak_rss_mib | 56.3224 | 56.3421 |
| work_rss_mib | 0 | 0 |
