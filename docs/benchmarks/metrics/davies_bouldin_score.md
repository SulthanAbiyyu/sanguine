---
schema: sanguine-bench/v1
case: davies_bouldin_score
module: metrics
features: metrics.davies_bouldin_score
workload: 20000 samples, 10 columns, 5 clusters
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.22e-16
max_rel_error: 1.14e-16
heap_allocs_per_run: 9
heap_bytes_per_run: 84804
---

# davies_bouldin_score

20000 samples, 10 columns, 5 clusters

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1739 | 0.17025 | 0.169208 | 0.188 | 0.17223 | 99.8072 | 5.7085 | 0.688502 | 4.0625 | 0.21875 |
| sklearn | 238 | 1.25535 | 1.21975 | 1.3245 | 1.02513 | 81.0689 | 22.3535 | 4.39578 | 137.297 | 0.71875 |
| sklearn_1t | 239 | 1.24592 | 1.20521 | 1.3365 | 0.98585 | 78.3986 | 22.271 | 4.26559 | 136.766 | 0.21875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.37359 | 7.31816 |
| cpu_ms | 5.95206 | 5.72402 |
| minstructions | 3.91582 | 3.90138 |
| peak_rss_mib | 33.7962 | 33.6654 |
| work_rss_mib | 3.28571 | 1 |
