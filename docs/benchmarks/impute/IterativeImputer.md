---
schema: sanguine-bench/v1
case: IterativeImputer
module: impute
features: impute.IterativeImputer
workload: 10000 rows, 20 columns, a tenth missing
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.69e-14
max_rel_error: 2.63e-14
heap_allocs_per_run: 18566
heap_bytes_per_run: 510953480
---

# IterativeImputer

10000 rows, 20 columns, a tenth missing

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 7 | 49.6448 | 49.5202 | 50.0058 | 49.7942 | 100.128 | 1086.53 | 185.244 | 17.9219 | 8.40625 |
| sklearn | 5 | 272.757 | 272.057 | 296.111 | 369.563 | 133.318 | 4357.85 | 1303.62 | 166.531 | 12.9219 |
| sklearn_1t | 5 | 263.454 | 263.194 | 265.924 | 254.046 | 96.2657 | 3876.05 | 956.011 | 165.578 | 11.9062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.49416 | 5.30678 |
| cpu_ms | 7.4218 | 5.10191 |
| minstructions | 4.01081 | 3.56738 |
| peak_rss_mib | 9.29207 | 9.23888 |
| work_rss_mib | 1.53717 | 1.41636 |
