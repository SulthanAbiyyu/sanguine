---
schema: sanguine-bench/v1
case: sparse_SpectralEmbedding
module: manifold
features: manifold.SpectralEmbedding
workload: 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 4.19e-14
max_rel_error: 4.19e-14
heap_allocs_per_run: 3005
heap_bytes_per_run: 99796640
---

# sparse_SpectralEmbedding

2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 54.8276 | 53.8361 | 93.9416 | 332.999 | 526.905 | 1426.27 | 1104.08 | 81.9219 | 72.2188 |
| sklearn | 5 | 288.436 | 281.072 | 320.013 | 279.906 | 94.1655 | 2235.8 | 996.391 | 271.672 | 131.453 |
| sklearn_1t | 5 | 285.793 | 282.748 | 292.516 | 275.155 | 95.9275 | 2247.05 | 984.549 | 270.688 | 130.219 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.26078 | 5.21257 |
| cpu_ms | 0.840561 | 0.826293 |
| minstructions | 1.56758 | 1.57548 |
| peak_rss_mib | 3.31623 | 3.30422 |
| work_rss_mib | 1.82021 | 1.80312 |
