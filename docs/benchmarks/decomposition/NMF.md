---
schema: sanguine-bench/v1
case: NMF
module: decomposition
features: decomposition.NMF
workload: 5000 rows, 200 columns, 10 parts, up to 50 rounds
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.09e-11
max_rel_error: 1.83e-15
heap_allocs_per_run: 1872
heap_bytes_per_run: 97870448
---

# NMF

5000 rows, 200 columns, 10 parts, up to 50 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 16 | 19.7049 | 19.5314 | 20.7949 | 28.6454 | 144.401 | 388.665 | 105.294 | 35.3281 | 6.09375 |
| sklearn | 10 | 28.0483 | 27.5784 | 41.901 | 29.2502 | 95.9098 | 469.133 | 108.641 | 174.438 | 1.98438 |
| sklearn_1t | 12 | 26.772 | 26.4332 | 27.4735 | 45.7272 | 170.289 | 468.251 | 150.994 | 174.844 | 2.82812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.42342 | 1.35865 |
| cpu_ms | 1.02111 | 1.59632 |
| minstructions | 1.20704 | 1.20477 |
| peak_rss_mib | 4.93764 | 4.94914 |
| work_rss_mib | 0.325641 | 0.464103 |
