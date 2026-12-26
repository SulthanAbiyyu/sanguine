---
schema: sanguine-bench/v1
case: cosine_distances
module: metrics
features: metrics.pairwise.cosine_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 43
heap_bytes_per_run: 8352344
---

# cosine_distances

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 792 | 0.379146 | 0.330959 | 0.402875 | 2.51049 | 662.558 | 24.8378 | 7.80132 | 18.4844 | 16.2969 |
| sklearn | 394 | 0.742833 | 0.719917 | 0.836417 | 0.672192 | 88.1954 | 15.6217 | 2.7088 | 157.719 | 22.4688 |
| sklearn_1t | 412 | 0.724812 | 0.713084 | 0.745292 | 0.583228 | 80.0039 | 15.5357 | 2.53317 | 157.609 | 22.4531 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.95923 | 1.9117 |
| cpu_ms | 0.267754 | 0.232317 |
| minstructions | 0.628947 | 0.625487 |
| peak_rss_mib | 8.53254 | 8.52663 |
| work_rss_mib | 1.37872 | 1.37776 |
