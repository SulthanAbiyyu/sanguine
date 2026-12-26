---
schema: sanguine-bench/v1
case: silhouette_samples
module: metrics
features: metrics.silhouette_samples
workload: 2000 samples, 10 columns, 5 clusters
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.8e-15
max_rel_error: 1.8e-15
heap_allocs_per_run: 84
heap_bytes_per_run: 2669012
---

# silhouette_samples

2000 samples, 10 columns, 5 clusters

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 410 | 0.727271 | 0.684375 | 0.795917 | 6.75477 | 921.388 | 89.7753 | 21.0759 | 3.5625 | 1.4375 |
| sklearn | 19 | 15.7902 | 15.4635 | 16.4035 | 14.2275 | 89.9536 | 176.133 | 58.9833 | 165.625 | 31.6094 |
| sklearn_1t | 19 | 16.4744 | 16.1905 | 16.9165 | 12.312 | 74.6477 | 187.271 | 55.6952 | 164.766 | 30.0312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 21.7116 | 22.6524 |
| cpu_ms | 2.10629 | 1.82271 |
| minstructions | 1.96193 | 2.08599 |
| peak_rss_mib | 46.4912 | 46.25 |
| work_rss_mib | 21.9891 | 20.8913 |
