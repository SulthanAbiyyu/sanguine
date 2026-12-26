---
schema: sanguine-bench/v1
case: MiniBatchNMF
module: decomposition
features: decomposition.MiniBatchNMF
workload: 10000 rows, 200 columns, 10 parts, up to 10 rounds
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 3.64e-12
max_rel_error: 1.69e-15
heap_allocs_per_run: 1766
heap_bytes_per_run: 289668064
---

# MiniBatchNMF

10000 rows, 200 columns, 10 parts, up to 10 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 26.3518 | 25.8691 | 26.6409 | 28.4388 | 108.126 | 386.813 | 105.458 | 62.3125 | 9.39062 |
| sklearn | 9 | 36.2632 | 35.8252 | 36.6448 | 35.1301 | 96.8829 | 419.663 | 133.25 | 202.312 | 7.26562 |
| sklearn_1t | 9 | 35.642 | 35.395 | 36.2816 | 28.3665 | 79.509 | 389.277 | 112.174 | 201.484 | 6.51562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.37612 | 1.35254 |
| cpu_ms | 1.23529 | 0.997459 |
| minstructions | 1.08492 | 1.00637 |
| peak_rss_mib | 3.24674 | 3.23345 |
| work_rss_mib | 0.77371 | 0.693844 |
