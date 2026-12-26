---
schema: sanguine-bench/v1
case: load_diabetes
module: datasets
features: datasets.load_diabetes
workload: 442 rows, 10 columns, scaled
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.5e-16
max_rel_error: 2.5e-16
heap_allocs_per_run: 103
heap_bytes_per_run: 292888
---

# load_diabetes

442 rows, 10 columns, scaled

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.029334 | 0.029083 | 0.030292 | 0.0296536 | 100.121 | 0.700169 | 0.119759 | 7.0625 | 0.890625 |
| sklearn | 626 | 0.471313 | 0.45475 | 0.508125 | 0.464663 | 96.9841 | 8.67722 | 1.9361 | 150.031 | 0 |
| sklearn_1t | 646 | 0.46175 | 0.449166 | 0.482167 | 0.539495 | 116.173 | 8.79724 | 2.1822 | 150.328 | 0.25 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 16.0671 | 15.7411 |
| cpu_ms | 15.6697 | 18.1932 |
| minstructions | 12.393 | 12.5644 |
| peak_rss_mib | 21.2434 | 21.2854 |
| work_rss_mib | 0 | 0.280702 |
