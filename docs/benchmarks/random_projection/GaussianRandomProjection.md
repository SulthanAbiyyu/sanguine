---
schema: sanguine-bench/v1
case: GaussianRandomProjection
module: random_projection
features: random_projection.GaussianRandomProjection
workload: 5000 rows, 2000 columns, down to 200
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4.44e-15
max_rel_error: 2.89e-15
heap_allocs_per_run: 4
heap_bytes_per_run: 11205600
---

# GaussianRandomProjection

5000 rows, 2000 columns, down to 200

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 25 | 12.154 | 12.0712 | 12.9254 | 20.1047 | 163.277 | 162.725 | 70.7753 | 105.141 | 22.5312 |
| sklearn | 20 | 15.3534 | 15.2345 | 15.9938 | 19.6046 | 127.361 | 211.803 | 73.8089 | 248.438 | 21.1562 |
| sklearn_1t | 18 | 17.2157 | 16.8463 | 17.7745 | 14.3327 | 83.1927 | 208.27 | 61.3987 | 246.359 | 19.0781 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.26324 | 1.41647 |
| cpu_ms | 0.975122 | 0.712901 |
| minstructions | 1.30161 | 1.27989 |
| peak_rss_mib | 2.36291 | 2.34314 |
| work_rss_mib | 0.938974 | 0.846741 |
