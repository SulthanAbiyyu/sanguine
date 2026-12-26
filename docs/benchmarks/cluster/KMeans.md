---
schema: sanguine-bench/v1
case: KMeans
module: cluster
features: cluster.KMeans
workload: 100000 rows, 20 columns, 8 clusters
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 9.31e-10
max_rel_error: 4.66e-16
heap_allocs_per_run: 520
heap_bytes_per_run: 51241584
---

# KMeans

100000 rows, 20 columns, 8 clusters

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 36 | 8.50173 | 8.24333 | 8.74333 | 21.161 | 248.808 | 263.864 | 73.9207 | 55.8438 | 34.3438 |
| sklearn | 19 | 15.948 | 15.2317 | 16.9867 | 176.057 | 1103.26 | 1921.45 | 570.472 | 217.703 | 23.0469 |
| sklearn_1t | 15 | 19.8684 | 19.2231 | 26.5919 | 17.3219 | 84.4512 | 276.28 | 68.9858 | 207.375 | 12.6094 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.87586 | 2.33698 |
| cpu_ms | 8.3199 | 0.818579 |
| minstructions | 7.28198 | 1.04705 |
| peak_rss_mib | 3.89843 | 3.71349 |
| work_rss_mib | 0.671065 | 0.367152 |
