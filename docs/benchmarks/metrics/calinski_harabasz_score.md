---
schema: sanguine-bench/v1
case: calinski_harabasz_score
module: metrics
features: metrics.calinski_harabasz_score
workload: 20000 samples, 10 columns, 5 clusters
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.36e-11
max_rel_error: 2.35e-15
heap_allocs_per_run: 10
heap_bytes_per_run: 164852
---

# calinski_harabasz_score

20000 samples, 10 columns, 5 clusters

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1259 | 0.238625 | 0.227917 | 0.251875 | 0.237335 | 99.5937 | 7.33548 | 0.955587 | 4.14062 | 0.28125 |
| sklearn | 307 | 0.969875 | 0.921834 | 1.05654 | 0.782302 | 80.0061 | 19.3845 | 3.4424 | 136.922 | 0 |
| sklearn_1t | 312 | 0.953354 | 0.912125 | 1.02612 | 0.740342 | 76.9102 | 19.3833 | 3.27396 | 137.5 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.06443 | 3.9952 |
| cpu_ms | 3.29619 | 3.1194 |
| minstructions | 2.64257 | 2.6424 |
| peak_rss_mib | 33.0679 | 33.2075 |
| work_rss_mib | 0 | 0 |
